import io

import pandas as pd
import pandas.testing as pdt

from nuclearmasses.io.ame_reaction_2_parse import AMEReactionTwoParser


def test_1983_rct2():
    line = io.StringIO(
        " 204 Tl  81    7853      17      5702.8     1.7  -13480     120     12613.7     1.8    8608.4     1.8    7180      50"
    )
    parser = AMEReactionTwoParser(line, 1983)
    parser.layout.HEADER = 0
    parser.layout.FOOTER = 0
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [1983],
            "Symbol": ["Tl"],
            "A": [204],
            "Z": [81],
            "N": [123],
            "OneNeutronSeparationEnergy": [7853],
            "OneNeutronSeparationEnergyError": [17],
            "OneProtonSeparationEnergy": [5702.8],
            "OneProtonSeparationEnergyError": [1.7],
            "QFourBeta": [-13480],
            "QFourBetaError": [120],
            "QDeuteronAlpha": [12613.7],
            "QDeuteronAlphaError": [1.8],
            "QProtonAlpha": [8608.4],
            "QProtonAlphaError": [1.8],
            "QNeutronAlpha": [7180],
            "QNeutronAlphaError": [50],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_1993_rct2():
    line = io.StringIO(
        " 204 Tl  81    6655.82    0.29   6365.32    1.26 -12492.85   71.39  13712.87    1.23   8183.14    1.25   7690.59   15.05"
    )
    parser = AMEReactionTwoParser(line, 1993)
    parser.layout.HEADER = 0
    parser.layout.FOOTER = 0
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [1993],
            "Symbol": ["Tl"],
            "A": [204],
            "Z": [81],
            "N": [123],
            "OneNeutronSeparationEnergy": [6655.86],
            "OneNeutronSeparationEnergyError": [0.29],
            "OneProtonSeparationEnergy": [6365.35],
            "OneProtonSeparationEnergyError": [1.26],
            "QFourBeta": [-12492.85],
            "QFourBetaError": [71.39],
            "QDeuteronAlpha": [13712.87],
            "QDeuteronAlphaError": [1.23],
            "QProtonAlpha": [8183.14],
            "QProtonAlphaError": [1.25],
            "QNeutronAlpha": [7690.59],
            "QNeutronAlphaError": [15.05],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_1995_rct2():
    line = io.StringIO(
        " 204 Tl  81    6655.86    0.29   6365.35    1.26 -12494.05   92.85  13713.05    1.23   8183.32    1.24   7702.97    3.35"
    )
    parser = AMEReactionTwoParser(line, 1995)
    parser.layout.HEADER = 0
    parser.layout.FOOTER = 0
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [1995],
            "Symbol": ["Tl"],
            "A": [204],
            "Z": [81],
            "N": [123],
            "OneNeutronSeparationEnergy": [6655.86],
            "OneNeutronSeparationEnergyError": [0.29],
            "OneProtonSeparationEnergy": [6365.35],
            "OneProtonSeparationEnergyError": [1.26],
            "QFourBeta": [-12494.05],
            "QFourBetaError": [92.85],
            "QDeuteronAlpha": [13713.05],
            "QDeuteronAlphaError": [1.23],
            "QProtonAlpha": [8183.32],
            "QProtonAlphaError": [1.24],
            "QNeutronAlpha": [7702.97],
            "QNeutronAlphaError": [3.35],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_2003_rct2():
    line = io.StringIO(
        " 204 Tl  81    6656.10    0.29   6365.82    1.25 -12470.66   24.01  13710.69    1.15   8181.34    1.16   7701.54    3.34"
    )
    parser = AMEReactionTwoParser(line, 2003)
    parser.layout.HEADER = 0
    parser.layout.FOOTER = 0
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [2003],
            "Symbol": ["Tl"],
            "A": [204],
            "Z": [81],
            "N": [123],
            "OneNeutronSeparationEnergy": [6656.10],
            "OneNeutronSeparationEnergyError": [0.29],
            "OneProtonSeparationEnergy": [6365.82],
            "OneProtonSeparationEnergyError": [1.25],
            "QFourBeta": [-12470.66],
            "QFourBetaError": [24.01],
            "QDeuteronAlpha": [13710.69],
            "QDeuteronAlphaError": [1.15],
            "QProtonAlpha": [8181.34],
            "QProtonAlphaError": [1.16],
            "QNeutronAlpha": [7701.54],
            "QNeutronAlphaError": [3.34],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_2012_rct2():
    line = io.StringIO(
        " 204 Tl  81    6656.09    0.29   6365.80    1.25 -12470.19   22.31  13710.68    1.14   8181.16    1.15   7701.67    3.33"
    )
    parser = AMEReactionTwoParser(line, 2012)
    parser.layout.HEADER = 0
    parser.layout.FOOTER = 0
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [2012],
            "Symbol": ["Tl"],
            "A": [204],
            "Z": [81],
            "N": [123],
            "OneNeutronSeparationEnergy": [6656.09],
            "OneNeutronSeparationEnergyError": [0.29],
            "OneProtonSeparationEnergy": [6365.80],
            "OneProtonSeparationEnergyError": [1.25],
            "QFourBeta": [-12470.19],
            "QFourBetaError": [22.31],
            "QDeuteronAlpha": [13710.68],
            "QDeuteronAlphaError": [1.14],
            "QProtonAlpha": [8181.16],
            "QProtonAlphaError": [1.15],
            "QNeutronAlpha": [7701.67],
            "QNeutronAlphaError": [3.33],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_2016_rct2():
    line = io.StringIO(
        " 204 Tl  81    6656.08    0.29   6365.85    1.25 -12470.71   22.32  13709.99    1.06   8180.45    1.07   7700.97    3.31"
    )
    parser = AMEReactionTwoParser(line, 2016)
    parser.layout.HEADER = 0
    parser.layout.FOOTER = 0
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [2016],
            "Symbol": ["Tl"],
            "A": [204],
            "Z": [81],
            "N": [123],
            "OneNeutronSeparationEnergy": [6656.08],
            "OneNeutronSeparationEnergyError": [0.29],
            "OneProtonSeparationEnergy": [6365.85],
            "OneProtonSeparationEnergyError": [1.25],
            "QFourBeta": [-12470.71],
            "QFourBetaError": [22.32],
            "QDeuteronAlpha": [13709.99],
            "QDeuteronAlphaError": [1.06],
            "QProtonAlpha": [8180.45],
            "QProtonAlphaError": [1.07],
            "QNeutronAlpha": [7700.97],
            "QNeutronAlphaError": [3.31],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_2020_rct2():
    line = io.StringIO(
        " 204 Tl  81    6656.0787    0.2907   6365.8379    1.2542 -12470.8182   22.6974  13710.0469    1.0612   8180.5147    1.0721   7701.0380    3.3084"
    )
    parser = AMEReactionTwoParser(line, 2020)
    parser.layout.HEADER = 0
    parser.layout.FOOTER = 0
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [2020],
            "Symbol": ["Tl"],
            "A": [204],
            "Z": [81],
            "N": [123],
            "OneNeutronSeparationEnergy": [6656.0787],
            "OneNeutronSeparationEnergyError": [0.2907],
            "OneProtonSeparationEnergy": [6365.8379],
            "OneProtonSeparationEnergyError": [1.2542],
            "QFourBeta": [-12470.8182],
            "QFourBetaError": [22.6974],
            "QDeuteronAlpha": [13710.0469],
            "QDeuteronAlphaError": [1.0612],
            "QProtonAlpha": [8180.5147],
            "QProtonAlphaError": [1.0721],
            "QNeutronAlpha": [7701.0380],
            "QNeutronAlphaError": [3.3084],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)


def test_2026_rct2():
    line = io.StringIO(
        " 204 Tl  81    6656.04    0.29   6365.40    1.29 -12485.10   10.92  13708.75    0.68   8179.40    0.69   7700.11    3.20"
    )
    parser = AMEReactionTwoParser(line, 2026)
    parser.layout.HEADER = 0
    parser.layout.FOOTER = 0
    df = parser.read_file()

    expected = pd.DataFrame(
        {
            "TableYear": [2026],
            "Symbol": ["Tl"],
            "A": [204],
            "Z": [81],
            "N": [123],
            "OneNeutronSeparationEnergy": [6656.04],
            "OneNeutronSeparationEnergyError": [0.29],
            "OneProtonSeparationEnergy": [6365.40],
            "OneProtonSeparationEnergyError": [1.29],
            "QFourBeta": [-12485.10],
            "QFourBetaError": [10.92],
            "QDeuteronAlpha": [13708.75],
            "QDeuteronAlphaError": [0.68],
            "QProtonAlpha": [8179.40],
            "QProtonAlphaError": [0.69],
            "QNeutronAlpha": [7700.11],
            "QNeutronAlphaError": [3.20],
            "DataSource": [0],
        }
    )

    expected = expected.astype(parser._data_types())

    pdt.assert_frame_equal(df, expected, check_like=True)
