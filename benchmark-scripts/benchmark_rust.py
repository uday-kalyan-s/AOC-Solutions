#!/usr/bin/env python3
"""Time a Rust Advent of Code solution.

Usage: benchmark_rust.py YEAR DAY PART [-n RUNS] [--sample [N]] [--json]

The solution file must define `pub fn part<N>(input: &String)` returning a
printable value. It is built in release mode inside a generated Cargo project.
The time covers only the call to that function, not compilation, process
startup or reading the input file.
"""

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from common import find_input, find_solution, parse_args, report

# External crates solutions may use. Only the ones a solution mentions are added.
CRATES = {"itertools": "0.14"}

CACHE = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "aoc-bench"

MAIN_RS = """#[allow(dead_code, unused)]
#[path = {solution}]
mod soln;

fn main() {{
    let args: Vec<String> = std::env::args().collect();
    let input = std::fs::read_to_string(&args[1]).expect("could not read input");

    let start = std::time::Instant::now();
    let answer = std::hint::black_box(soln::part{part}(std::hint::black_box(&input)));
    let elapsed = start.elapsed();

    std::fs::write(&args[2], elapsed.as_secs_f64().to_string())
        .expect("could not write result");
    println!("{{}}", answer);
}}
"""

CARGO_TOML = """[package]
name = "{name}"
version = "0.1.0"
edition = "2021"

[dependencies]
{dependencies}
[workspace]
"""


def write_if_changed(path, text):
    # Leaving unchanged files alone lets Cargo skip rebuilding.
    if not path.is_file() or path.read_text() != text:
        path.write_text(text)


def build(solution, year, day, part):
    source = solution.read_text()
    if not re.search(rf"\bpub\s+fn\s+part{part}\b", source):
        sys.exit(f"error: {solution} has no `pub fn part{part}`")

    name = f"aoc-{year}-day{day}-part{part}"
    project = CACHE / "rust" / name
    (project / "src").mkdir(parents=True, exist_ok=True)

    dependencies = "".join(
        f'{crate} = "{version}"\n'
        for crate, version in CRATES.items()
        if re.search(rf"\b{crate}::", source)
    )
    write_if_changed(project / "Cargo.toml",
                     CARGO_TOML.format(name=name, dependencies=dependencies))
    write_if_changed(project / "src" / "main.rs",
                     MAIN_RS.format(solution=json.dumps(str(solution)), part=part))

    target = CACHE / "target"
    try:
        proc = subprocess.run(
            ["cargo", "build", "--release", "--quiet",
             "--manifest-path", str(project / "Cargo.toml"),
             "--target-dir", str(target)],
        )
    except FileNotFoundError:
        sys.exit("error: cargo not found on PATH")
    if proc.returncode != 0:
        sys.exit(f"error: failed to build {solution}")
    return target / "release" / name


def run_once(binary, input_file):
    with tempfile.TemporaryDirectory() as tmp:
        result_file = Path(tmp) / "seconds"
        proc = subprocess.run(
            [str(binary), str(input_file), str(result_file)],
            cwd=tmp,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            text=True,
        )
        if proc.returncode != 0 or not result_file.is_file():
            sys.exit(f"error: solution failed (exit code {proc.returncode})")
        return float(result_file.read_text()), proc.stdout


def main():
    args = parse_args("Time a Rust Advent of Code solution.")
    input_file = find_input(args.year, args.day, args.sample)
    solution = find_solution(args.year, "rust", args.day, args.part, "rs")
    binary = build(solution, args.year, args.day, args.part)

    results = [run_once(binary, input_file) for _ in range(args.runs)]
    report(args, f"{args.year} day {args.day} part {args.part} (rust)",
           [seconds for seconds, _ in results], results[-1][1])


if __name__ == "__main__":
    main()
