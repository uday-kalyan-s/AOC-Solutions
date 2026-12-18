# Example solution for a made-up puzzle. Delete Solutions/2025 when you add your own.
# Part 2: count how many numbers are bigger than the one before them.

with open("data.txt") as f:
    numbers = [int(line) for line in f if line.strip()]

print(sum(b > a for a, b in zip(numbers, numbers[1:])))
