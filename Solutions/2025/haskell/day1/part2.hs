-- Example solution for a made-up puzzle. Delete Solutions/2025 when you add your own.
-- Part 2: count how many numbers are bigger than the one before them.

main :: IO ()
main = do
  contents <- readFile "data.txt"
  let numbers = map read (lines contents) :: [Int]
  print (length (filter id (zipWith (<) numbers (drop 1 numbers))))
