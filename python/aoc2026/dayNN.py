"""-------------------------------------------------------------
Advent of Code 2026
Day NN Solution
Steve Copley
-------------------------------------------------------------"""
from utils import get_lines

DAY = 0

PART1_EXPECTED = None
PART2_EXPECTED = None

def parse(data):
    return None

def part1(data):
    return None

def part2(data):
    return None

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
