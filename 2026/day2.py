# https://adventofcode.com/2026/day/2
# circular traversal

from pathlib import Path

file_path = Path(__file__).parent / "inputs/day2_input.txt"

with open(file_path, "r", encoding="utf-8") as input_file:
    input = input_file.read().replace("\n", "")
# print(input)

# red (r), orange (o), yellow (y), green (g), blue (b) violet (v)
colors = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

# Part 1
distance = 0
current = "r" 
for i in range(len(input)):
    target = input[i]

    current_color = colors[current]
    target_color = colors[target]
    # curr = input[i]
    # next = input[i+1]
    # current = colors[curr]
    # target = colors[next]
    # print(current, target)

    if target_color > current_color:
        distance += (target_color - current_color)
    else:
        distance += (target_color + 6 - current_color)

    current = target

print(distance)

# Part 2
# count the occurrence of each color in the input
# starting from red, the order of arrangement should be r, v, b, g, y, o
from collections import Counter

counts = Counter(input)
print(counts)

new_distance = \
    6 * counts["r"] + \
    5 + 6 * (counts["v"] - 1) + \
    5 + 6 * (counts["b"] - 1) + \
    5 + 6 * (counts["g"] - 1) + \
    4 + 6 * (counts["o"] - 1)

# new_distance = 6 * counts["r"] + \
#     sum (1 + 6 * (counts[color] - 1) for color in set(input))

         
print(new_distance)