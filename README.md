# AOC-hosting-template
Template to host AOC solutions

## Intended File organization

```
data
  <year>
    day<x>
      sample1.txt
      sample2.txt (optional)
      data.txt

Solutions
  <year>
  <language>
    day1
      part1.py
      part2.py

update-results.py
Results
  <year>
    hashes.csv: hashes for each code file
    <language>-performance.csv: per day performance for each language

Website code
...... SvelteKit template

Output
..... Final code meant to be integrated into github pages
```
