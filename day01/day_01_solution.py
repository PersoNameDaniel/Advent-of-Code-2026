from collections import Counter
from math import prod
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent

with open(SCRIPT_DIR / 'day_01_sample.txt', 'r') as file:
    sample_input = [line.rstrip('\n') for line in file]

with open(SCRIPT_DIR / 'day_01_input.txt', 'r') as file:
    puzzle_input = [line.rstrip('\n') for line in file]

def solve_part_1 (input):
    counts = Counter(input)

    top3 = [int(num) for num, qty in counts.most_common(3)]

    result = prod(top3)

    return(result)


def solve_part_2 (input):
    counts = Counter(input)

    bottom3 = [int(num) for num, qty in counts.most_common()[-3:]]

    result = prod(bottom3)

    return(result)


print(f"Sample Part 1 solution is {solve_part_1(sample_input)}")
print(f"Final Part 1 solution is {solve_part_1(puzzle_input)}")

print(f"Sample Part 2 solution is {solve_part_2(sample_input)}")
print(f"Final Part 2 solution is {solve_part_2(puzzle_input)}")

