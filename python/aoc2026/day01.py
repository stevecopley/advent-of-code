"""-------------------------------------------------------------
Advent of Code 2026
Day 01 Solution
Steve Copley
-------------------------------------------------------------"""
from utils import get_lines

DAY = 1

PART1_EXPECTED = 186276
PART2_EXPECTED = 193050

def parse(data, desc = True):
    # tally the frequency of values in a dict
    counts = {}
    for line in data:
        id = int(line)
        if id in counts:
            counts[id] += 1
        else:
            counts[id] = 1

    # print(counts)
    # get the key/value pairs
    items = counts.items()
    # sort by value (index 1), high to low, returning list of tuples: (key, value)
    sorted_items = sorted(items, key=lambda item: item[1], reverse=desc)
    # print(sorted_items)

    return sorted_items


def part1(data):
    # get frequencies in desc order
    sorted_items = parse(data, desc = True)
    # product of the first (highest) three
    answer = sorted_items[0][0] * sorted_items[1][0] * sorted_items[2][0]
    return answer

def part2(data):
    # get frequencies in asc order
    sorted_items = parse(data, desc = False)
    # product of the first (lowest) three
    answer = sorted_items[0][0] * sorted_items[1][0] * sorted_items[2][0]
    return answer

if __name__ == "__main__":
    # 1. Test against sample input first
    sample_data = get_lines(DAY, sample=True)
    assert part1(sample_data) == PART1_EXPECTED
    assert part2(sample_data) == PART2_EXPECTED
    print("Test samples passed!")
    input("Press a key...")

    # 2. Run on actual puzzle input
    data = get_lines(DAY)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
