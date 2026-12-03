# https://adventofcode.com/2026/day/1

from collections import Counter
import heapq
from pathlib import Path

file_path = Path(__file__).parent / "inputs/day1_input.txt"

input = [int(line) for line in file_path.read_text(encoding="utf-8").splitlines()]

counts = Counter(input)

# Part 1
top_3_ids = heapq.nlargest(3, counts, key=counts.get)
print(top_3_ids)

res1 = 1
for id in top_3_ids:
    res1 *= id
print(res1)

# Part 2
bottom_3_ids = heapq.nsmallest(3, counts, key=counts.get)
print(bottom_3_ids)

res2 = 1
for id in bottom_3_ids:
    res2 *= id
print(res2)