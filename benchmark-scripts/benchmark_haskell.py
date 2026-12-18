#!/usr/bin/env python3
"""Time a Haskell Advent of Code solution.

Usage: benchmark_haskell.py YEAR DAY PART [-n RUNS] [--sample [N]] [--json]

The solution is a standalone program (part<N>.hs, or a combined soln.hs) that
reads its input from data.txt in the current folder: readFile "data.txt".
It is compiled with ghc -O2 and the build is cached, so only changed files are
recompiled. The time covers running the whole program, including process
startup (usually around a millisecond), but not compilation.
"""

import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from common import find_input, find_solution, parse_args, prepare_workdir, report, warn_if_combined

CACHE = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "aoc-bench" / "haskell"


def build(solution, year, day, part):
    name = f"aoc-{year}-day{day}-{solution.stem}"
    binary = CACHE / "bin" / name
    binary.parent.mkdir(parents=True, exist_ok=True)
    try:
        proc = subprocess.run(
            ["ghc", "-O2", "-v0", "-outputdir", str(CACHE / "build" / name),
             "-o", str(binary), str(solution)],
            stdout=sys.stderr,
        )
    except FileNotFoundError:
        sys.exit("error: ghc not found on PATH")
    if proc.returncode != 0:
        sys.exit(f"error: failed to build {solution}")
    return binary


def run_once(binary, input_file):
    with tempfile.TemporaryDirectory() as tmp:
        workdir = Path(tmp)
        prepare_workdir(workdir, input_file)
        start = time.perf_counter()
        proc = subprocess.run(
            [str(binary)],
            cwd=workdir,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            text=True,
        )
        elapsed = time.perf_counter() - start
        if proc.returncode != 0:
            sys.exit(f"error: solution failed (exit code {proc.returncode})")
        return elapsed, proc.stdout


def main():
    args = parse_args("Time a Haskell Advent of Code solution.")
    input_file = find_input(args.year, args.day, args.sample)
    solution = find_solution(args.year, "haskell", args.day, args.part, "hs")
    warn_if_combined(solution, args.part)
    binary = build(solution, args.year, args.day, args.part)

    results = [run_once(binary, input_file) for _ in range(args.runs)]
    report(args, f"{args.year} day {args.day} part {args.part} (haskell)",
           [seconds for seconds, _ in results], results[-1][1])


if __name__ == "__main__":
    main()
