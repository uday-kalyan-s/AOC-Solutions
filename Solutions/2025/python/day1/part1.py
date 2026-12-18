# Example solution for a made-up puzzle. Delete Solutions/2025 when you add your own.
# Puzzle: each line of the input is a number. Part 1: add them all up.

with open("data.txt") as f:
    numbers = [int(line) for line in f if line.strip()]

print(sum(numbers))
