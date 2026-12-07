from decimal import Decimal
import io

import pandas as pd
import pandas.testing as pdt

from nuclearmasses.io.nubase_parse import DecayMeasurement, NUBASEParser


def test_1995_nubase():
    line = io.StringIO(
        "168 0670   168Ho  -60085       29                              2.99   m 0.07   3+            94           B-=100"
    )
    parser = NUBASEParser(line, 1995)
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [1995],
            "Experimental": [True],
            "Symbol": ["Ho"],
            "A": [168],
            "Z": [67],
            "N": [101],
            "NUBASEMassExcess": [-60085],
            "NUBASEMassExcessError": [29],
            "NUBASERelativeError": [29 / 60085],
            "State": [0],
            "IsomerEnergy": [pd.NA],
            "IsomerEnergyError": [pd.NA],
            "HalfLifeValue": [2.99],
            "HalfLifeUnit": ["m"],
            "HalfLifeError": [0.07],
            "HalfLifeSeconds": [179.4],
            "HalfLifeSecondsError": [4.2],
            "Spin": ["3+"],
            "DecayModesRaw": ["B-=100"],
            "DecayModes": [[DecayMeasurement(decay_type="B-", operator="=", percentage=Decimal(100), raw="B-=100")]],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_2003_nubase():
    line = io.StringIO(
        "168 0670   168Ho  -60070       30                              2.99   m 0.07   3+            94           B-=100"
    )
    parser = NUBASEParser(line, 2003)
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [2003],
            "Experimental": [True],
            "Symbol": ["Ho"],
            "A": [168],
            "Z": [67],
            "N": [101],
            "NUBASEMassExcess": [-60070],
            "NUBASEMassExcessError": [30],
            "NUBASERelativeError": [30 / 60070],
            "State": [0],
            "IsomerEnergy": [pd.NA],
            "IsomerEnergyError": [pd.NA],
            "HalfLifeValue": [2.99],
            "HalfLifeUnit": ["m"],
            "HalfLifeError": [0.07],
            "HalfLifeSeconds": [179.4],
            "HalfLifeSecondsError": [4.2],
            "Spin": ["3+"],
            "DecayModesRaw": ["B-=100"],
            "DecayModes": [[DecayMeasurement(decay_type="B-", operator="=", percentage=Decimal(100), raw="B-=100")]],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_2012_nubase():
    line = io.StringIO(
        "168 0670   168Ho  -60060       30                              2.99   m 0.07   3+            10          1960 B-=100"
    )
    parser = NUBASEParser(line, 2012)
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [2012],
            "Experimental": [True],
            "Symbol": ["Ho"],
            "A": [168],
            "Z": [67],
            "N": [101],
            "NUBASEMassExcess": [-60060],
            "NUBASEMassExcessError": [30],
            "NUBASERelativeError": [30 / 60060],
            "State": [0],
            "IsomerEnergy": [pd.NA],
            "IsomerEnergyError": [pd.NA],
            "HalfLifeValue": [2.99],
            "HalfLifeUnit": ["m"],
            "HalfLifeError": [0.07],
            "HalfLifeSeconds": [179.4],
            "HalfLifeSecondsError": [4.2],
            "Spin": ["3+"],
            "DiscoveryYear": [1960],
            "DecayModesRaw": ["B-=100"],
            "DecayModes": [[DecayMeasurement(decay_type="B-", operator="=", percentage=Decimal(100), raw="B-=100")]],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_2016_nubase():
    line = io.StringIO(
        "168 0670   168Ho  -60060       30                              2.99   m 0.07   3+            10          1960 B-=100"
    )
    parser = NUBASEParser(line, 2016)
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [2016],
            "Experimental": [True],
            "Symbol": ["Ho"],
            "A": [168],
            "Z": [67],
            "N": [101],
            "NUBASEMassExcess": [-60060],
            "NUBASEMassExcessError": [30],
            "NUBASERelativeError": [30 / 60060],
            "State": [0],
            "IsomerEnergy": [pd.NA],
            "IsomerEnergyError": [pd.NA],
            "HalfLifeValue": [2.99],
            "HalfLifeUnit": ["m"],
            "HalfLifeError": [0.07],
            "HalfLifeSeconds": [179.4],
            "HalfLifeSecondsError": [4.2],
            "Spin": ["3+"],
            "DiscoveryYear": [1960],
            "DecayModesRaw": ["B-=100"],
            "DecayModes": [[DecayMeasurement(decay_type="B-", operator="=", percentage=Decimal(100), raw="B-=100")]],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_2020_nubase():
    line = io.StringIO(
        "168 0670   168Ho  -60060         30                                     2.99   m 0.07   3+            10          1960 B-=100"
    )
    parser = NUBASEParser(line, 2020)
    parser.layout.HEADER = 0
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [2020],
            "Experimental": [True],
            "Symbol": ["Ho"],
            "A": [168],
            "Z": [67],
            "N": [101],
            "State": [0],
            "IsomerEnergy": [pd.NA],
            "IsomerEnergyError": [pd.NA],
            "NUBASEMassExcess": [-60060],
            "NUBASEMassExcessError": [30],
            "NUBASERelativeError": [30 / 60060],
            "HalfLifeValue": [2.99],
            "HalfLifeUnit": ["m"],
            "HalfLifeError": [0.07],
            "HalfLifeSeconds": [179.4],
            "HalfLifeSecondsError": [4.2],
            "Spin": ["3+"],
            "DiscoveryYear": [1960],
            "DecayModesRaw": ["B-=100"],
            "DecayModes": [[DecayMeasurement(decay_type="B-", operator="=", percentage=Decimal(100), raw="B-=100")]],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_2026_nubase():
    line = io.StringIO(
        "168 0670   168Ho  -60013.0        2.4                                   2.99   m 0.07   3+            10               B-=100"
    )
    parser = NUBASEParser(line, 2026)
    parser.layout.HEADER = 0
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [2026],
            "Experimental": [True],
            "Symbol": ["Ho"],
            "A": [168],
            "Z": [67],
            "N": [101],
            "State": [0],
            "IsomerEnergy": [pd.NA],
            "IsomerEnergyError": [pd.NA],
            "NUBASEMassExcess": [-60013.0],
            "NUBASEMassExcessError": [2.4],
            "NUBASERelativeError": [2.4 / 60013.0],
            "HalfLifeValue": [2.99],
            "HalfLifeUnit": ["m"],
            "HalfLifeError": [0.07],
            "HalfLifeSeconds": [179.4],
            "HalfLifeSecondsError": [4.2],
            "Spin": ["3+"],
            "DiscoveryYear": [pd.NA],
            "DecayModesRaw": ["B-=100"],
            "DecayModes": [[DecayMeasurement(decay_type="B-", operator="=", percentage=Decimal(100), raw="B-=100")]],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_bad_decay_string():
    line = io.StringIO(
        "168 0670   168Ho  -60060         30                                     2.99   m 0.07   3+            10          1960 B-=100"
    )
    parser = NUBASEParser(line, 2020)
    parser.layout.HEADER = 0

    bad_string = "Random"

    output = parser.parse_single_decay_string(bad_string)

    expected = DecayMeasurement(
        decay_type="Unparsed",
        operator="=",
        percentage=None,
        status="unknown",
        raw=bad_string,
    )

    assert output == expected
