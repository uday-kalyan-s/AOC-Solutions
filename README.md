# AOC hosting template

A small template for Advent of Code solutions \
meant to be deployable to github pages

## What goes where

```
Solutions/<year>/<language>/day<x>/   part1.py, part2.py (or one soln.rs for both parts)
description.html                      the few lines on your front page
data/<year>/day<x>/data.txt           your puzzle inputs (never committed)
Results/                              timings, written by update-results.py
site/                                 the website itself
benchmark-scripts/                    one timing script per language
```

Any language works. The site picks up whatever folders you have. make sure to fix the benchmark scripts

## Make it yours

1. Click **Use this template** on GitHub (or just copy the folders over).
2. Delete the example in `Solutions/2025` and add your own solutions.
3. Write a few lines about yourself in `description.html`.

To preview it locally: `cd site && pnpm install && pnpm dev`.

## Keep your inputs private

Advent of Code asks people not to share their puzzle inputs, so `data/` is git-ignored. The deploy
also refuses to run if an input ever gets committed.

## Timings

```
python3 update-results.py
```

This runs your solutions on your inputs and saves the times in `Results/`. It only re-runs what
changed. Python, Rust and Haskell work out of the box; for another language, add a
`benchmark-scripts/benchmark_<language>.py`. (For now the site still shows placeholder times.)

## Put it online

Push to GitHub, then go to **Settings → Pages** and set the source to **GitHub Actions**.
Every push to `main` rebuilds the site. and deploys it

## Future scope
[ ] - Add automations for fetching data for testing too
[ ] - Light theme