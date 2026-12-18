# Example solution for a made-up puzzle. Delete Solutions/2025 when you add your own.
# Only part 1 is here, so this day shows as half done (silver) on the site.
# Puzzle: each line is a word. Part 1: how many words contain a double letter, like "letter"?

with open("data.txt") as f:
    words = [line.strip() for line in f if line.strip()]

print(sum(any(a == b for a, b in zip(w, w[1:])) for w in words))
