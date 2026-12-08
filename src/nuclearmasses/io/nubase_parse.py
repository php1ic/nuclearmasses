"""
The nubase_parse module defines the ``NUBASEParser`` class. This class contains the logic required to sort and organise
the inputs to :meth:`pandas.read_fwf` dependent on the year of the file. Once parsed, known typos and inconsistencies
are cleaned from the resultant dataframe.
"""

from dataclasses import dataclass
from decimal import Decimal
from functools import cache
import re
import typing

import pandas as pd

from nuclearmasses.io.nubase_file import NUBASEFile, NUBASELayout
from nuclearmasses.utils.dataframe_utils import (
    add_common_columns,
    calculate_relative_error,
    read_fwf,
    strip_char_from_string_columns,
)
from nuclearmasses.utils.type_defs import DataInput
from nuclearmasses.utils.units import UNIT_TO_SECONDS


@dataclass(frozen=True, kw_only=True)
class DecayMeasurement:
    """
    Storage class for decay mode details
    """

    decay_type: str
    operator: str | None
    percentage: Decimal | None
    error: Decimal | None = None
    upper_error: Decimal | None = None
    lower_error: Decimal | None = None
    annotation: str | None = None
    status: str = "reported"
    raw: str | None = None


# Depending on how you are feeling, the next few lines are either beautifully elegant or a chaotic mess.
# Decimal or scientific-notation number, e.g. 100, .5, 10.0e-13.
UNSIGNED_NUM = r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"

# NUM allows a leading sign; ERR_NUM does not, e.g. -0.13 vs. 0.7e-3.
NUM = rf"[+-]?{UNSIGNED_NUM}"
ERR_NUM = UNSIGNED_NUM

# We are attempting to represent all forms of decay string in a single regex,
# capturing the parts we are interested into capture groups to access after the match.
DECAY_PATTERN = re.compile(
    rf"^(?P<decay_type>[A-Za-z0-9][A-Za-z0-9_+()\-]*)"
    rf"(?P<operator>>=|<=|=<|=>|>|<|=|~)"
    rf"(?P<value>{NUM})"
    rf"(?:"
    rf"\s+\+(?P<upper_error>{ERR_NUM})"
    rf"-(?P<lower_error>{ERR_NUM})"
    rf"|\s+(?P<error>{ERR_NUM})"
    rf")?"
    rf"\s*(?P<annotation>\[[^\]]*\])?"
    rf"\?*$"
)

# Translation table for characters we will look for ad remove in half-life related values
# We purposely don't use regex patterns
STRIP_HL_VAL = str.maketrans("", "", "<>?~")
STRIP_HL_ERR = str.maketrans("", "", "<>?~abcdefghijklmnopqrstuvwxyz")


class NUBASEParser:
    """
    Parse the NUBASE file, doing the necessary preparations and clean up of data.

    There are some quirks to the format used in the file. It's based on fixed-width format, but deviates in various
    places so additional work is required once the file is parsed.

    Parameters
    ----------
    filename : DataInput
        The file-like object to parse.
    year : int
        The published year of the data file.

    Attributes
    ----------
    filename : DataInput
        The file-like object to parse.
    year : int
        The published year of the data file.
    layout : NUBASELayout
        A storage class containing details of parameters and their location in the line.
    column_limits : list[tuple[int|None, int|None]]
        The start and end positions of all parameters as a list of tuples that can be passed to :meth:`pandas.read_fwf`.
    """

    def __init__(self, filename: DataInput, year: int):
        self.filename: DataInput = filename
        self.year: int = year

        self.layout: NUBASELayout = NUBASEFile(year=year).layout
        self.column_limits: list[tuple[int | None, int | None]] = [
            (getattr(self.layout, start), getattr(self.layout, end)) for _, start, end in self.layout.positions
        ]

        if year > 2003:
            self.column_limits.insert(-1, (self.layout.START_DiscoveryYear, self.layout.END_DiscoveryYear))

    def _column_names(self) -> list[str]:
        """
        Set the column name depending on the year.

        Returns
        -------
        list[str]
            An ordered list of the columns that exist in the file.
        """
        col_names = self.layout.columns

        if self.year > 2003:
            col_names.insert(-1, "DiscoveryYear")

        return col_names

    def _data_types(self) -> dict[str, str]:
        """
        Set the column data types depending on the year.

        Returns
        -------
        dict[str, str]
            A dictionary of the columns that exist and their data type
        """
        data_types = {
            "Symbol": "string",
            "A": "Int16",
            "Z": "Int16",
            "N": "Int16",
            "Experimental": "boolean",
            "NUBASEMassExcess": "Float64",
            "NUBASEMassExcessError": "Float64",
            "NUBASERelativeError": "Float64",
            "HalfLifeValue": "Float64",
            "HalfLifeUnit": "string",
            "HalfLifeError": "Float64",
            "HalfLifeSeconds": "Float64",
            "HalfLifeSecondsError": "Float64",
            "Spin": "string",
            "DiscoveryYear": "Int16",
            "DecayModesRaw": "string",
            "DecayModes": "object",
            "DataSource": "Int16",
            "State": "Int16",
            "IsomerEnergy": "Float64",
            "IsomerEnergyError": "Float64",
        }

        # The discovery year was added after 2003, and I assume it will be there in the future, so we will set up
        # as if it is always present and delete for the first two tables.
        if self.year <= 2003:
            data_types.pop("DiscoveryYear")

        return data_types

    def _na_values(self) -> dict:
        """
        Set the columns that have empty fields so should be set to NaN during the initial parse.

        Returns
        -------
        dict[str, list[str]]
            A dictionary of the columns that will have values that should be interpreted as NaN.
        """
        na_values = {
            "State": [""],
            "NUBASEMassExcess": [""],
            "NUBASEMassExcessError": [""],
            "HalfLifeValue": [""],
            "HalfLifeUnit": [""],
            "HalfLifeError": [""],
            "DecayModesRaw": [""],
            "Spin": [""],
            "IsomerEnergy": ["", "non-exi", "non-exis", "non-exist"],
            "IsomerEnergyError": [""],
        }

        if self.year == 1995:
            na_values["Spin"] = [""]
        else:
            na_values["HalfLifeValue"] = ["", "p-unst", "p-unst#"]
            na_values["DiscoveryYear"] = [""]

        return na_values

    def _apply_yearly_patch(self, raw_df: pd.DataFrame) -> pd.DataFrame:
        """
        Correct known issues in the data, e.g. typos

        There are typos in specific fields for various years as well as some column misalignments.
        This function should be called immediately after the initial parse to apply the necessary corrections, allowing
        the proceeding functions to be generic and not need to test for formatting issues.

        Parameters
        ----------
        raw_df : pd.DataFrame
            The raw dataframe, immediately after the file parse.

        Returns
        -------
        pd.DataFrame
            The updated dataframe with corrections made.
        """
        # We apply the same algorithm to half-life values every year so unconditionally set the type
        raw_df["HalfLifeValue"] = raw_df["HalfLifeValue"].astype("string")
        raw_df["HalfLifeUnit"] = raw_df["HalfLifeUnit"].astype("string")
        raw_df["HalfLifeError"] = raw_df["HalfLifeError"].astype("string")

        patch_registry = {
            1995: self._patch_1995,
            2003: self._patch_2003,
            2012: self._patch_2012,
            2016: self._patch_2016,
            2020: self._patch_2020,
            # There is a function ready to go if anything is found
            # 2026: self._patch_2026,
        }

        if self.year in patch_registry:
            raw_df = patch_registry[self.year](raw_df)

        return raw_df

    @staticmethod
    def _patch_1995(raw_df: pd.DataFrame) -> pd.DataFrame:
        """
        Modify the data from 1995 to correct for typos and make consistent

        231Pa has a typo in the decay mode

        Parameters
        ----------
        raw_df : pd.DataFrame
            The raw dataframe, immediately after the file parse.

        Returns
        -------
        pd.DataFrame
            The updated dataframe with corrections made.
        """
        # Values is: "23F=10.0e-13 +5.0--0.7", assume single '-' for asymmetric errors to match other instances
        # (see discussion elsewhere as to why this relates to the 1995 table)
        Pa231 = (raw_df["A"] == 231) & (raw_df["Z"] == 91) & (raw_df["State"] == 0)
        raw_df.loc[Pa231, "DecayModesRaw"] = raw_df.loc[Pa231, "DecayModesRaw"].str.replace("--", "-", regex=False)

        return raw_df

    @staticmethod
    def _patch_2003(raw_df: pd.DataFrame) -> pd.DataFrame:
        """
        Modify the data from 2003 to correct for typos and make consistent

        150nHo has an estimate '~', we will use as an exact value
        154nLu has a lower limit '>', we will use as an exact value

        Parameters
        ----------
        raw_df : pd.DataFrame
            The raw dataframe, immediately after the file parse.

        Returns
        -------
        pd.DataFrame
            The updated dataframe with corrections made.
        """
        # TODO: Investigate if we can avoid this cast
        # If we don't cast, tests fail on trying to assign a string to a Float64.
        # Running outside of pytest does not have this issue.
        # If we assign as a float, the code crashes everywhere on trying to assign float to string.
        # As the column contains "~" and ">" I would expect the type to already be string or object for this year.
        raw_df["IsomerEnergy"] = raw_df["IsomerEnergy"].astype("string")

        # Energy is ~8000, we can't yet parse that so use 8000
        Ho150n = (raw_df["A"] == 150) & (raw_df["Z"] == 67) & (raw_df["State"] == 2)
        raw_df.loc[Ho150n, "IsomerEnergy"] = "8000"

        # Energy is >2562, we can't yet parse that so use 2562
        Lu154n = (raw_df["A"] == 154) & (raw_df["Z"] == 71) & (raw_df["State"] == 2)
        raw_df.loc[Lu154n, "IsomerEnergy"] = "2562"

        return raw_df

    @staticmethod
    def _patch_2012(raw_df: pd.DataFrame) -> pd.DataFrame:
        """
        Modify the data from 2012 to correct for typos and make consistent

        142Gd has decay modes comma separated instead of semicolon
        198Au has a typo in the decay mode

        Parameters
        ----------
        raw_df : pd.DataFrame
            The raw dataframe, immediately after the file parse.

        Returns
        -------
        pd.DataFrame
            The updated dataframe with corrections made.
        """
        # Decay string is ',' separated rather than ';'
        Gd142 = (raw_df["A"] == 142) & (raw_df["Z"] == 64) & (raw_df["State"] == 0)
        raw_df.loc[Gd142, "DecayModesRaw"] = raw_df.loc[Gd142, "DecayModesRaw"].str.replace(",", ";", regex=False)

        # Decay mode is recorded as '-=100', other years have it as "B-=100"
        Au198 = (raw_df["A"] == 198) & (raw_df["Z"] == 79) & (raw_df["State"] == 0)
        raw_df.loc[Au198, "DecayModesRaw"] = "B-=100"

        return raw_df

    @staticmethod
    def _patch_2016(raw_df: pd.DataFrame) -> pd.DataFrame:
        """
        Modify the data from 2016 to correct for typos and make consistent

        68mNi  has a typo in its decay mode
         92Br  has misaligned half-life columns
        142Gd  has decay modes comma separated instead of semicolon
        161mTa has a unique format for one decay mode

        Parameters
        ----------
        raw_df : pd.DataFrame
            The raw dataframe, immediately after the file parse.

        Returns
        -------
        pd.DataFrame
            The updated dataframe with corrections made.
        """
        # Decay mode is "4.IT=100". Assume issue with print to will drop the "4."
        Ni68m = (raw_df["A"] == 68) & (raw_df["Z"] == 28) & (raw_df["State"] == 1)
        raw_df.loc[Ni68m, "DecayModesRaw"] = "IT=100"

        # The half-life related columns are misaligned
        Br92 = (raw_df.A == 92) & (raw_df.Z == 35) & (raw_df["State"] == 0)
        raw_df.loc[Br92, ["HalfLifeValue", "HalfLifeUnit", "HalfLifeError"]] = ("0.314", "s", "0.016")

        # Decay string is ',' separated rather than ';'
        Gd142 = (raw_df["A"] == 142) & (raw_df["Z"] == 64) & (raw_df["State"] == 0)
        raw_df.loc[Gd142, "DecayModesRaw"] = raw_df.loc[Gd142, "DecayModesRaw"].str.replace(",", ";", regex=False)

        # The alpha decay mode is A=7(3), change to match how other uncertainties are displayed
        Ta161m = (raw_df["A"] == 161) & (raw_df["Z"] == 73) & (raw_df["State"] == 1)
        raw_df.loc[Ta161m, "DecayModesRaw"] = "B+ ?;A=7 3"

        return raw_df

    @staticmethod
    def _patch_2020(raw_df: pd.DataFrame) -> pd.DataFrame:
        """
        Modify the data from 2020 to correct for typos and make consistent

        188nBi has one decay mode as "=~"
        217mAc has asymmetric errors in non-standard format
        239pCm has typo in decay modes string

        Parameters
        ----------
        raw_df : pd.DataFrame
            The raw dataframe, immediately after the file parse.

        Returns
        -------
        pd.DataFrame
            The updated dataframe with corrections made.
        """
        # The use of "=~" is unique, we will change to "="
        Bi188n = (raw_df["A"] == 188) & (raw_df["Z"] == 83) & (raw_df["State"] == 2)
        raw_df.loc[Bi188n, "DecayModesRaw"] = "A=100;B+ ?;B+SF=0.0046 9"

        # Asymmetric uncertainties usually appear as +x-y rather than space separated so we will use that format
        Ac217m = (raw_df["A"] == 217) & (raw_df["Z"] == 89) & (raw_df["State"] == 1)
        raw_df.loc[Ac217m, "DecayModesRaw"] = "IT=95.49 +18-10"

        # Assume trailing "?" is missing
        Cm239p = (raw_df["A"] == 239) & (raw_df["Z"] == 96) & (raw_df["State"] == 3)
        raw_df.loc[Cm239p, "DecayModesRaw"] = "IT ?;B+ ?"

        return raw_df

    # @staticmethod
    # def _patch_2026(raw_df: pd.DataFrame) -> pd.DataFrame:
    #     """
    #     Modify the data from 2026 to correct for typos and make consistent
    #
    #     None, but will create a function that can be used if one is found
    #
    #     Parameters
    #     ----------
    #     raw_df : pd.DataFrame
    #         The raw dataframe, immediately after the file parse.
    #
    #     Returns
    #     -------
    #     pd.DataFrame
    #         The updated dataframe with corrections made.
    #     """

    @staticmethod
    @cache
    def parse_single_decay_string(text: str) -> DecayMeasurement | None:
        """
        Parse a single decay mode into a DecayMeasurement storage class

        There is a large amount of detail given in a single string. To avoid the loss of any of this information, we
        use a custom storage class that has each piece of information extracted into attributes. The raw string is also
        saved in case there was an issue with the parse.

        Parameters
        ----------
        text : str
            The string containing the decay properties.

        Returns
        -------
        DecayMeasurement
            An instance of the DecayMeasurement storage class with all the necessary data.
        """
        if not text:
            return None

        if text.endswith("?"):
            if text.endswith("=?"):
                return DecayMeasurement(
                    decay_type=text[:-2],
                    operator="=",
                    percentage=None,
                    status="Observed but not yet quantified",
                    raw=text,
                )
            if "=" not in text:
                return DecayMeasurement(
                    decay_type=text[:-1],
                    operator=None,
                    percentage=None,
                    status="Energetically Allowed",
                    raw=text,
                )
        elif text == "...":
            return DecayMeasurement(
                decay_type="Continued",
                operator="=",
                percentage=None,
                status="unknown",
                raw=text,
            )

        match = DECAY_PATTERN.fullmatch(text)

        if not match:
            print(f"Unrecognised decay string: {text!r}")
            return DecayMeasurement(
                decay_type="Unparsed",
                operator="=",
                percentage=None,
                status="unknown",
                raw=text,
            )

        (decay_type, operator, val_str, upper_err_str, lower_err_str, err_str, annotation) = match.groups()

        value = Decimal(val_str)
        # Cast to silence ty checker
        exponent = int(value.as_tuple().exponent)

        # Scale uncertainties using the final displayed digit of the value.
        # The "b" in scaleb usually means binary and x.scaleb(y) == x * 2**y. However, as this python implementation is
        # within the decimal library, it is a power of 10, not 2, so works for what we want it to do.
        error = Decimal(err_str).scaleb(exponent) if err_str is not None else None
        upper_error = Decimal(upper_err_str).scaleb(exponent) if upper_err_str is not None else None
        lower_error = Decimal(lower_err_str).scaleb(exponent) if lower_err_str is not None else None

        # Strip square brackets
        if annotation is not None:
            annotation = annotation[1:-1]

        return DecayMeasurement(
            decay_type=decay_type,
            operator=operator,
            percentage=value,
            error=error,
            upper_error=upper_error,
            lower_error=lower_error,
            annotation=annotation,
            raw=text,
        )

    @staticmethod
    @cache
    def _parse_decay_cell(raw_cell: str) -> list[DecayMeasurement | None]:
        """
        Parse the raw string with all decay modes

        Parameters
        ----------
        raw_cell : str
            The raw decay mode string

        Returns
        -------
        list[DecayMeasurement | None]
            The raw decay string split on semi-colons and with various character sets replaced with symbols
        """
        cleaned = raw_cell.replace(" GE ", ">=").replace(" LE ", "<=").replace(" ?", "?")
        return [NUBASEParser.parse_single_decay_string(item.strip()) for item in cleaned.split(";")]

    @staticmethod
    def parse_decay_modes(raw_df: pd.DataFrame) -> pd.DataFrame:
        """
        Parse the raw string with all decay modes

        Parameters
        ----------
        raw_df : pandas.DataFrame
            The dataframe to use to convert raw decay strings into DecayMeasurements.

        Returns
        -------
        pandas.DataFrame
            The updated dataframe with new columns containing decay data.
        """
        parsed_results: list[typing.Any] = [
            NUBASEParser._parse_decay_cell(val) if type(val) is str else pd.NA
            for val in raw_df["DecayModesRaw"].to_numpy()
        ]
        raw_df["DecayModes"] = parsed_results
        return raw_df

    @staticmethod
    def parse_half_life(raw_df: pd.DataFrame) -> pd.DataFrame:
        """
        Create additional half-life columns with values in seconds

        The half-life is stored as a human-readable value, e.g. 2ms, 4Gyr, 5mins. This is fine to read but not to do
        any type of sorting or algorithm. Convert to the SI unit of seconds, but don't overwrite original columns.

        We do carry out some cleaning of the original columns by removing symbols and letters where we know they are
        numerical values.

        Parameters
        ----------
        raw_df : pandas.DataFrame
            The dataframe to use to convert raw half-life records into values in seconds.

        Returns
        -------
        pandas.DataFrame
            The updated dataframe with new columns containing half-life values in seconds.
        """
        # Get the underlying numpy array as it's faster to work with compared to the pandas series
        raw_hl_vals = raw_df["HalfLifeValue"].to_numpy()
        # Create a mask for the stable isotopes
        stable = [val == "stbl" for val in raw_hl_vals]

        # Create a list of half-life values, stripping out known characters we are ignoring and using 99.99 for stable
        cleaned_vals = [
            "99.99" if val == "stbl" else (val.translate(STRIP_HL_VAL) if type(val) is str else val)
            for val in raw_hl_vals
        ]
        # Create a list of error values, stripping out know characters we are ignoring
        cleaned_errs = [
            val.translate(STRIP_HL_ERR) if type(val) is str else val for val in raw_df["HalfLifeError"].to_numpy()
        ]

        # Overwrite existing columns with the new sanitised lists
        raw_df["HalfLifeValue"] = pd.to_numeric(
            pd.Series(cleaned_vals, index=raw_df.index), errors="coerce", dtype_backend="numpy_nullable"
        )
        raw_df["HalfLifeError"] = pd.to_numeric(
            pd.Series(cleaned_errs, index=raw_df.index), errors="coerce", dtype_backend="numpy_nullable"
        )

        raw_df.loc[stable, "HalfLifeUnit"] = "Zyr"
        raw_df.loc[stable, "HalfLifeError"] = 0.0

        # Use the 3 half-life columns to create 2 new columns with units of seconds
        # Pre-compute unit -> second conversion
        unit_map = raw_df["HalfLifeUnit"].map(UNIT_TO_SECONDS).astype("Float64")

        raw_df["HalfLifeSeconds"] = raw_df["HalfLifeValue"] * unit_map
        raw_df["HalfLifeSecondsError"] = raw_df["HalfLifeError"] * unit_map

        return raw_df

    @staticmethod
    def parse_state(raw_df: pd.DataFrame) -> pd.DataFrame:
        """
        Interpret the state of the isotope

        May no longer need this function. Will confirm and delete in due course.

        Parameters
        ----------
        raw_df : pandas.DataFrame
            The raw dataframe with all states of isotopes in.

        Returns
        -------
        pandas.DataFrame
            The updated dataframe containing only ground state data
        """
        return raw_df

    def read_file(self) -> pd.DataFrame:
        """
        Read the file-like object ``self.filename`` into a dataframe

        The ``NUBASEFile`` and other functions in this class have hopefully sanitized the column names, data types and
        locations of the date so we can now make the generic call to parse the file.

        Returns
        -------
        pandas.DataFrame
            A dataframe containing the parsed and organised contents of the NUBASE data file
        """
        df = read_fwf(
            self.filename,
            colspecs=self.column_limits,
            names=self._column_names(),
            na_values=self._na_values(),
            keep_default_na=False,
            on_bad_lines="warn",
            skiprows=self.layout.HEADER,
            skipfooter=self.layout.FOOTER,
        )

        df = self._apply_yearly_patch(df)

        # We use the NUBASE data to define whether or not an isotope is experimentally measured,
        df["Experimental"] = ~df["NUBASEMassExcess"].astype("string").str.contains("#", na=False)
        # Once we have used the '#' to determine if it's experimental or not, we can remove all instances of it
        df = strip_char_from_string_columns(df, "#")

        df = self.parse_half_life(df)
        df = calculate_relative_error(df, "NUBASE")
        df = self.parse_decay_modes(df)
        df = add_common_columns(df, the_year=self.year)

        return df.astype(self._data_types())
