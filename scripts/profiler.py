import argparse
import cProfile
import pstats
import sys
import timeit
import tracemalloc

import pyinstrument

from nuclearmasses.mass_table import MassTable


def profile_pyinstrument(outfile: str = "pyinst.html"):
    print(f"Profiling with pyinstrument - writing {outfile}")

    profiler = pyinstrument.Profiler()
    with profiler:
        MassTable()

    profiler.write_html(path=outfile)


def profile_cprofile(outfile: str = "cprofile.prof"):
    print(f"Profiling with cProfile and pstats - writing {outfile}")

    with cProfile.Profile() as pr:
        MassTable()

    stats = pstats.Stats(pr)
    stats.sort_stats(pstats.SortKey.TIME)
    stats.dump_stats(filename=outfile)


def profile_memory():
    print("Profiling memory usage with tracemalloc")

    tracemalloc.start()
    MassTable()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"Peak memory usage: {peak / (1024**2):.2f} MB")


def run_timer(runs: int = 10):
    t = timeit.repeat("MassTable()", globals=globals(), number=1, repeat=runs)
    print(f"{runs} runs: min={min(t):.6f}s, max={max(t):.6f}s, avg={sum(t) / runs:.6f}s")


def main():
    parser = argparse.ArgumentParser(
        description="Measure and profile the initial parsing of the files.",
    )

    # We could allow them all to be done, but I'm not sure how one effects the others so don't allow it
    actions = parser.add_mutually_exclusive_group(required=True)

    actions.add_argument(
        "-p", "--pyinstrument", action="store_true", help="Profile the initial parse with pyinstrument"
    )

    actions.add_argument("-c", "--cprofile", action="store_true", help="Profile the initial parse with cProfile")

    actions.add_argument("-m", "--memory", action="store_true", help="Profile the initial parse for memory usage")

    actions.add_argument("-t", "--timer", action="store_true", help="Time the initial parse")

    # Optional integer parameter for number of times to run
    RUNS: int = 10
    parser.add_argument(
        "-r", "--runs", type=int, default=RUNS, help="How many runs to average when timing [default: %(default)s]"
    )

    args = parser.parse_args()
    if args.timer is False and args.runs != parser.get_default("runs"):
        print(f"{parser.prog}: warning: --runs/-r is only valid with --timer/-t and will be ignored", file=sys.stderr)

    if args.pyinstrument:
        profile_pyinstrument()
    elif args.cprofile:
        profile_cprofile()
    elif args.memory:
        profile_memory()
    elif args.timer:
        run_timer(runs=args.runs)


if __name__ == "__main__":
    main()
