"""Shared helpers for the benchmark_<language>.py runners.

Every runner takes the same arguments:

    benchmark_<language>.py YEAR DAY PART [-n RUNS] [--sample [N]] [--json]

<language> is the folder name under Solutions/<year>/. With --json the runner
prints {"seconds": [...]} (one entry per run) to stdout; that is what
update-results.py reads. The solution's own output always goes to stderr.
"""

import argparse
import json
import shutil
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS = ROOT / "Solutions"
DATA = ROOT / "data"

# Solutions read their input from this file in their working directory.
INPUT_NAME = "data.txt"


def parse_args(description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int, choices=range(1, 26), metavar="day")
    parser.add_argument("part", type=int, choices=(1, 2))
    parser.add_argument("-n", "--runs", type=int, default=1,
                        help="number of timed runs (default: 1)")
    parser.add_argument("--sample", type=int, nargs="?", const=1, metavar="N",
                        help="use sample<N>.txt (default N=1) instead of data.txt")
    parser.add_argument("--json", action="store_true",
                        help='print {"seconds": [...]} instead of a summary')
    args = parser.parse_args()
    if args.runs < 1:
        parser.error("--runs must be at least 1")
    return args


def find_input(year, day, sample):
    path = DATA / str(year) / f"day{day}" / (f"sample{sample}.txt" if sample else "data.txt")
    if not path.is_file():
        sys.exit(f"error: input not found: {path}")
    return path


def find_solution(year, language, day, part, extension):
    """Prefer part<N>.<ext>, falling back to a combined soln.<ext>."""
    folder = SOLUTIONS / str(year) / language / f"day{day}"
    for name in (f"part{part}.{extension}", f"soln.{extension}"):
        if (folder / name).is_file():
            return folder / name
    sys.exit(f"error: no {language} solution for part {part} in {folder}")


def warn_if_combined(script, part):
    if script.stem == "soln":
        print(f"warning: {script.name} is a combined program; the time covers everything "
              f"it runs, which may not be exactly part {part}", file=sys.stderr)


def prepare_workdir(workdir, input_file):
    """Put the input in workdir as data.txt (a sample is copied in under that name too)."""
    # A copy, not a symlink, so a solution cannot modify the original data.
    shutil.copy(input_file, workdir / INPUT_NAME)


def format_time(seconds):
    if seconds >= 1:
        return f"{seconds:.3f} s"
    if seconds >= 1e-3:
        return f"{seconds * 1e3:.3f} ms"
    return f"{seconds * 1e6:.3f} us"


def report(args, label, times, output):
    """Print the solution's output to stderr and the timing to stdout."""
    if output.strip():
        print(f"solution output:\n{output.rstrip()}", file=sys.stderr, flush=True)
    if args.json:
        print(json.dumps({"seconds": times}))
    elif len(times) == 1:
        print(f"{label}: {format_time(times[0])}")
    else:
        print(f"{label}: median {format_time(statistics.median(times))} "
              f"(min {format_time(min(times))}, max {format_time(max(times))}, "
              f"{len(times)} runs)")
