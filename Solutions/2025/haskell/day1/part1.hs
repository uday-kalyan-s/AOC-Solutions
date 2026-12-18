-- Example solution for a made-up puzzle. Delete Solutions/2025 when you add your own.
-- Puzzle: each line of the input is a number. Part 1: add them all up.

main :: IO ()
main = do
  contents <- readFile "data.txt"
  print (sum (map read (lines contents)) :: Int)
