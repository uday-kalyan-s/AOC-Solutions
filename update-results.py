#!/usr/bin/env python3
"""Time your solutions and save the results for the website.

    python3 update-results.py              # time everything that changed
    python3 update-results.py --year 2025  # just one year
    python3 update-results.py --force      # re-time everything

For every solved part in Solutions/<year>/<language>/day<x>/ this runs
benchmark-scripts/benchmark_<language>.py on data/<year>/day<x>/data.txt and writes:

    Results/<year>/<language>-performance.csv   day,part,seconds (median of the runs)
    Results/<year>/hashes.csv                   language,day,part,hash

A part is only re-timed when a file in its day folder changed (tracked in hashes.csv).
Languages without a runner are skipped; add benchmark-scripts/benchmark_<language>.py
to support one (see benchmark-scripts/common.py for the arguments it must take).
"""

import argparse
import csv
import hashlib
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOLUTIONS = ROOT / "Solutions"
RESULTS = ROOT / "Results"
RUNNERS = ROOT / "benchmark-scripts"


def parse_args():
    parser = argparse.ArgumentParser(description="Time solutions and update Results/.")
    parser.add_argument("--year", type=int, help="only this year")
    parser.add_argument("--language", help="only this language (folder name)")
    parser.add_argument("--day", type=int, help="only this day")
    parser.add_argument("--runs", type=int, default=5, help="timed runs per part (default: 5)")
    parser.add_argument("--force", action="store_true", help="re-time even unchanged solutions")
    return parser.parse_args()


def solved_parts(day_folder):
    names = [f.name for f in day_folder.iterdir() if f.is_file()]
    combined = any(n.startswith("soln.") for n in names)
    return [p for p in (1, 2) if combined or any(n.startswith(f"part{p}.") for n in names)]


def folder_hash(day_folder):
    """Hash of every file in the day folder, so helper files count as changes too."""
    h = hashlib.sha256()
    for f in sorted(day_folder.iterdir()):
        if f.is_file():
            h.update(f.name.encode() + b"\0" + f.read_bytes() + b"\0")
    return h.hexdigest()[:16]


def read_csv(path, key):
    if not path.is_file():
        return {}
    with path.open(newline="") as f:
        return {key(row): row for row in csv.DictReader(f)}


def write_csv(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def time_part(runner, year, day, part, runs):
    """Median seconds, or None (with the runner's error printed) if it failed."""
    proc = subprocess.run(
        [sys.executable, str(runner), str(year), str(day), str(part), "-n", str(runs), "--json"],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        errors = [l for l in proc.stderr.splitlines() if l.startswith("error")]
        print(f"    failed: {errors[-1] if errors else proc.stderr.strip()[-300:]}")
        return None
    return statistics.median(json.loads(proc.stdout.strip().splitlines()[-1])["seconds"])


def format_time(seconds):
    for unit, scale in (("s", 1), ("ms", 1e-3), ("µs", 1e-6)):
        if seconds >= scale:
            return f"{seconds / scale:.2f}{unit}"
    return f"{seconds / 1e-6:.2f}µs"


def update_language(year, lang_folder, args):
    """Returns (timed, skipped, failed) counts."""
    language = lang_folder.name
    runner = RUNNERS / f"benchmark_{language}.py"
    if not runner.is_file():
        print(f"{year} {language}: no runner ({runner.relative_to(ROOT)}), skipping")
        return 0, 0, 0

    perf_path = RESULTS / str(year) / f"{language}-performance.csv"
    hash_path = RESULTS / str(year) / "hashes.csv"
    perf = read_csv(perf_path, lambda r: (int(r["day"]), int(r["part"])))
    hashes = read_csv(hash_path, lambda r: (r["language"], int(r["day"]), int(r["part"])))

    days = {}
    for folder in lang_folder.iterdir():
        m = re.fullmatch(r"day(\d+)", folder.name)
        if folder.is_dir() and m:
            days[int(m.group(1))] = folder

    timed = skipped = failed = 0
    existing = set()
    for day in sorted(days):
        parts = solved_parts(days[day])
        existing.update((day, p) for p in parts)
        if args.day is not None and day != args.day:
            continue
        digest = folder_hash(days[day])
        for part in parts:
            key = (language, day, part)
            if not args.force and (day, part) in perf and hashes.get(key, {}).get("hash") == digest:
                skipped += 1
                continue
            print(f"{year} {language} day {day} part {part}")
            seconds = time_part(runner, year, day, part, args.runs)
            if seconds is None:
                failed += 1  # keep any old time; retried next run since the hash isn't saved
                continue
            print(f"    {format_time(seconds)}")
            perf[(day, part)] = {"day": day, "part": part, "seconds": f"{seconds:.9g}"}
            hashes[key] = {"language": language, "day": day, "part": part, "hash": digest}
            timed += 1

    # Drop rows for solutions that no longer exist.
    perf = {k: v for k, v in perf.items() if k in existing}
    hashes = {k: v for k, v in hashes.items() if k[0] != language or k[1:] in existing}

    if perf or perf_path.exists():
        write_csv(perf_path, ["day", "part", "seconds"], [perf[k] for k in sorted(perf)])
    if hashes or hash_path.exists():
        write_csv(hash_path, ["language", "day", "part", "hash"], [hashes[k] for k in sorted(hashes)])
    return timed, skipped, failed


def main():
    args = parse_args()
    if not SOLUTIONS.is_dir():
        sys.exit(f"error: {SOLUTIONS} not found")

    totals = [0, 0, 0]
    for year_folder in sorted(SOLUTIONS.iterdir()):
        if not (year_folder.is_dir() and year_folder.name.isdigit()):
            continue
        year = int(year_folder.name)
        if args.year is not None and year != args.year:
            continue
        for lang_folder in sorted(year_folder.iterdir()):
            if lang_folder.is_dir() and (args.language is None or lang_folder.name == args.language):
                for i, n in enumerate(update_language(year, lang_folder, args)):
                    totals[i] += n

    timed, skipped, failed = totals
    print(f"\ndone: {timed} timed, {skipped} unchanged, {failed} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
