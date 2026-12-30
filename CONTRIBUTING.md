# Contributing

Contributions to `nuclearmasses` are welcome!


## Reporting issues

If you have ideas for additional functionality or find bugs please create an [issue](https://github.com/php1ic/nuclearmasses/issues).
If you're unsure whether an idea fits the project, feel free to open an issue anyway to discuss it.


## Development setup

Clone the repository and install the package in an editable environment then get the development dependencies:
```bash
git clone https://github.com/php1ic/nuclearmasses
cd nuclearmasses
# Create a suitable environment if required and activate it
pip install -e .
pip install --group dev
```

## Running the tests

The module use [pytest](https://docs.pytest.org/en/stable/) which is run from the root of the repository with
```bash
pytest
```
Please add tests as appropriate when making changes to the code.


## Static analysis and linting

We use a combination of [ruff](https://docs.astral.sh/ruff/), [ty](https://docs/astral.sh/ty) and [pyproject-fmt](https://pyproject-fmt.readthedocs.io/en/latest/index.html) to keep things tidy and hopefully catch errors and bugs before they happen.
The command below can be used to format all the files and check for issues before committing.
Running on the HEAD of main should make no changes to any files and return no errors or warnings.
```bash
ruff format && pyproject-fmt . && ruff check && ty check -v
```
A checking, read-only, version is run as a CI pipeline on every push and PR so contributions will stall if the above is not adhered to.

## Documentation

Clone the repository and install the package in an editable environment then get the documentation dependencies:
```bash
git clone https://github.com/php1ic/nuclearmasses
cd nuclearmasses
# Create a suitable environment if required and activate it
pip install -e .
pip install --group docs
```

The documentation can be built with:
```bash
sphinx-build -W -b html docs/source docs/build
```
Or, to spawn a server that allows you to see edits in real time, an additional module can be installed.
```bash
pip install sphinx auto-build
sphinx-autobuild docs/source docs/build
```
The `sphinx-autobuild` package is more quality of life for iterating document edits than required for functionality.
For this reason, it has not been added to the `pyproject.toml` file to be automatically installed.


## Profiling

Clone the repository and install the package in an editable environment then get the profiling dependencies:
```bash
git clone https://github.com/php1ic/nuclearmasses
cd nuclearmasses
# Create a suitable environment if required and activate it
pip install -e .
pip install --group profile
```

There is a script within the project `scripts/profiler.py` that can be used to profile the initial parse and creation of the DataFrame.
This script is mainly used for information, interest and to look for ways to optimise.
The timer gives a simple way to qualitatively measure how a change has effected runtime.
```bash
$ python ./scripts/profiler.py -h
usage: profiler.py [-h] (-p | -c | -m | -t) [-r RUNS]

Measure and profile the initial parsing of the files.

options:
  -h, --help          show this help message and exit
  -p, --pyinstrument  Profile the initial parse with pyinstrument
  -c, --cprofile      Profile the initial parse with cProfile
  -m, --memory        Profile the initial parse with tracemalloc
  -t, --timer         Time the initial parse
  -r, --runs RUNS     How many runs to average when timing [default: 10]
```

The `-p` option will use [pyinstrument](https://github.com/joerick/pyinstrument) to profile the parse, creating an html file that can be opened in a browser.
The `-c` option uses [cProfile](https://docs.python.org/3/library/profile.html) to create a profile file after which you will need to use [SnakeViz](https://jiffyclub.github.io/snakeviz/) to view it.
This will also open in a browser.

The `-m` option uses [tracemalloc](https://docs.python.org/3/library/tracemalloc.html) and prints out the peak memory usage
```bash
$ python ./scripts/profiler.py -m
Profiling memory usage with tracemalloc
57be173 | 1Peak memory usage: 30.02 MB
```

The `-t` option uses [timeit](https://docs.python.org/3/library/timeit.html) to time the initial parse and prints the result to screen.
There is an optional `-r` flag that can be used to specify the number of runs, default is 10.
```bash
$ python ./scripts/profiler.py -t
Timing the initial parse with timeit, running 10 times
✓ 10/10  1.06s/it  [00:10<00:00]
57be173 | 10 runs: min=1.009787s, median=1.030257s, max=1.142456s, stdev=0.048705s
```

## Pull requests

Please open a [pull request](https://github.com/php1ic/nuclearmasses/pulls) against the `main` branch.
New functionality should include appropriate passing tests, not introduce any new static analysis or linting warnings, and documentation where applicable.
Please don't worry about having everything complete before opening a pull request. The idea is the most important part.
If tests, linting, static analysis, or documentation are still needed, open the PR anyway and we can work together to get it ready for merging.
