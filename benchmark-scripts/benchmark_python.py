#!/usr/bin/env python3
"""Time a Python Advent of Code solution.

Usage: benchmark_python.py YEAR DAY PART [-n RUNS] [--sample [N]] [--json]

interpreter startup time is ingored
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from common import find_input, find_solution, parse_args, prepare_workdir, report, warn_if_combined

# Runs inside the child process: argv is [script, result_file].
CHILD = """
import io, json, os, runpy, sys, time
from contextlib import redirect_stdout

script, result_file = sys.argv[1:]
sys.argv = [script]
sys.path[0] = os.path.dirname(script)
output = io.StringIO()

with redirect_stdout(output):
    start = time.perf_counter()
    try:
        runpy.run_path(script, run_name="__main__")
    except SystemExit as e:
        if e.code not in (None, 0):
            raise
    elapsed = time.perf_counter() - start

with open(result_file, "w") as f:
    json.dump({"seconds": elapsed, "output": output.getvalue()}, f)
"""


def run_once(script, input_file):
    with tempfile.TemporaryDirectory() as tmp:
        workdir = Path(tmp) / "work"
        workdir.mkdir()
        prepare_workdir(workdir, input_file)
        result_file = Path(tmp) / "result.json"

        proc = subprocess.run(
            [sys.executable, "-B", "-c", CHILD, str(script), str(result_file)],
            cwd=workdir,
            stdin=subprocess.DEVNULL,
        )
        if proc.returncode != 0 or not result_file.is_file():
            sys.exit(f"error: {script} failed (exit code {proc.returncode})")
        return json.loads(result_file.read_text())


def main():
    args = parse_args("Time a Python Advent of Code solution.")
    input_file = find_input(args.year, args.day, args.sample)
    script = find_solution(args.year, "python", args.day, args.part, "py")
    warn_if_combined(script, args.part)

    results = [run_once(script, input_file) for _ in range(args.runs)]
    report(args, f"{args.year} day {args.day} part {args.part} (python)",
           [r["seconds"] for r in results], results[-1]["output"])


if __name__ == "__main__":
    main()
