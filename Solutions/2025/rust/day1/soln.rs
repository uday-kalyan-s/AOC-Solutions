// Example solution for a made-up puzzle. Delete Solutions/2025 when you add your own.
// The Rust runner calls `pub fn part1` / `pub fn part2` with the whole input as a String.
// Puzzle: each line of the input is a number.

fn numbers(input: &String) -> Vec<i64> {
    input.lines().filter_map(|l| l.trim().parse().ok()).collect()
}

/// Part 1: add them all up.
pub fn part1(input: &String) -> i64 {
    numbers(input).iter().sum()
}

/// Part 2: count how many numbers are bigger than the one before them.
pub fn part2(input: &String) -> usize {
    numbers(input).windows(2).filter(|w| w[1] > w[0]).count()
}
