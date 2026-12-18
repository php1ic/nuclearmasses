# Nuclear Masses

<p align="center">
  <img src="https://github.com/php1ic/nuclearmasses/blob/main/assets/logo.svg" alt="nuclearmasses logo" width="300">
</p>

[![PyPI](https://img.shields.io/pypi/v/nuclearmasses)](https://pypi.org/project/nuclearmasses/)
[![Python Version](https://img.shields.io/pypi/pyversions/nuclearmasses)](https://pypi.org/project/nuclearmasses/)

[![Unit Tests](https://github.com/php1ic/nuclearmasses/actions/workflows/tests.yml/badge.svg)](https://github.com/php1ic/nuclearmasses/actions/workflows/tests.yml)
[![codecov](https://codecov.io/gh/php1ic/nuclearmasses/graph/badge.svg?token=RNEI9PI6X8)](https://codecov.io/gh/php1ic/nuclearmasses)
[![Read the Docs](https://img.shields.io/readthedocs/nuclearmasses)](https://nuclearmasses.readthedocs.io/)

[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![ty](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ty/main/assets/badge/v0.json)](https://github.com/astral-sh/ty)


[![DOI](https://zenodo.org/badge/953582888.svg)](https://doi.org/10.5281/zenodo.23124585)

## Introduction

`nuclearmasses` is a Python library for working with evaluated nuclear physics data.
It provides convenient access to Atomic Mass Evaluation ([AME](https://www-nds.iaea.org/amdc/)) and [NUBASE](http://amdc.in2p3.fr/web/nubase_en.html) datasets, parsing their published formats and combining nuclear masses, mass excesses, radioactive decay properties and isotope information into a [pandas DateFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html).

No guarantee is supplied with regards to the accuracy of the data presented.
Estimated values are included, please always refer to the original sources.
All data should, however, be accurate.

Documentation is here - https://nuclearmasses.readthedocs.io/

As a brief example, the combination of AME and NUBASE values from all years is available as a single DateFrame
```python
>>> from nuclearmasses.mass_table import MassTable
>>> df = MassTable().data
```
You can then interrogate, or extract, whatever information you want.
For example, how has the ground-state mass excess and its accuracy changed overtime for 190Re according to the AME
```python
>>> df[(df['A'] == 190) & (df['Symbol'] == 'Re') & (df['State'] == 0)][['TableYear', 'AMEMassExcess', 'AMEMassExcessError']]
       TableYear  AMEMassExcess  AMEMassExcessError
26821       1983     -35536.605             200.029
26822       1993     -35557.789             145.549
26823       1995     -35568.032             212.151
26825       2003     -35566.326             149.248
26827       2012     -35634.992              70.542
26829       2016      -35635.83              70.852
26831       2020     -35583.015                4.87
26833       2026     -35583.095               4.869
```

## Mass tables

The data files released by the papers linked below are used to create the mass tables output by this code.
There was no AME data published in 1997, but the 1995 AME matches the 1997 NUBASE according to section 4, "The tables" on P31 of [these proceedings](https://www.google.co.uk/books/edition/Atomic_Physics_at_Accelerators_Mass_Spec/3AbsCAAAQBAJ?hl=en).
As a result the 1997 NUBASE data is referred to as being from 1995 for simplicity when merging data.

There are published papers for [1971](https://doi.org/10.1007/978-1-4684-7876-1_30) and [1977](https://doi.org/10.1016/0092-640X(77)90004-3), but I can't find the associated data files.
If you are reading this and have a copy, know of someone with a copy, or have any information, please let me know via this issue [#13](https://github.com/php1ic/nuclearmasses/issues/13)

- [AME1983](https://doi.org/10.1016/0375-9474(85)90283-0)
- [AME1993](https://doi.org/10.1016/0375-9474(93)90024-R)
- [AME1995](https://doi.org/10.1016/0375-9474(95)00445-9) + [NUBASE1997](https://doi.org/10.1016/S0375-9474(97)00482-X)
- [AME2003](https://doi.org/10.1016/j.nuclphysa.2003.11.002) + [NUBASE2003](https://doi.org/10.1016/j.nuclphysa.2003.11.001)
- [AME2012](https://doi.org/10.1088/1674-1137/36/12/002) + [NUBASE2012](https://doi.org/10.1088/1674-1137/36/12/001)
- [AME2016](https://doi.org/10.1088/1674-1137/41/3/030002) + [NUBASE2016](https://doi.org/10.1088/1674-1137/41/3/030001)
- [AME2020](https://doi.org/10.1088/1674-1137/abddaf) + [NUBASE2020](https://doi.org/10.1088/1674-1137/abddae)
- [AME2026](https://doi.org/10.1088/1674-1137/aebcec) + [NUBASE2026](https://doi.org/10.1088/1674-1137/aebced)

All data from the single NUBASE data file, the AME mass file and two reaction files are parsed and saved into the table.
Details from the different sources are merged on `A`, `Z`, `State` and published year (`TableYear`) for each isotope, but otherwise, no comparison or validation is done on common values.


## Installation and Setup

The package is available on the [Python Package Index](https://pypi.org/project/nuclearmasses/) so can be installed via pip
```bash
pip install nuclearmasses
```
Or you can clone the latest version from github and install locally.
All work is done on a feature branch so cloning and using `main` should be the same as using the latest installed version from pip.
There may be some additional functionality, but nothing should have been removed.
```bash
git clone https://github.com/php1ic/nuclearmasses
cd nuclearmasses
pip install -e .
```

## Contributing

Details about contributing to the project are in [CONTRIBUTING](https://github.com/php1ic/nuclearmasses/blob/main/CONTRIBUTING.md)


## Known issues

No known issues, please raise an [issue](https://github.com/php1ic/nuclearmasses/issues) or create a [PR](https://github.com/php1ic/nuclearmasses/pulls) if you find one.

