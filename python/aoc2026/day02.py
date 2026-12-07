"""-------------------------------------------------------------
Advent of Code 2026
Day 02 Solution
Steve Copley
-------------------------------------------------------------"""
from utils import get_lines

DAY = 2

PART1_SAMPLE1 = "obbvb"
PART1_SAMPLE2 = "roygbv"
PART1_SAMPLE3 = "vbgyor"
PART1_SAMPLE4 = "vvvvvv"
PART1_EXPECTED1 = 16
PART1_EXPECTED2 = 11
PART1_EXPECTED3 = 30
PART1_EXPECTED4 = 35

PART2_SAMPLE1 = "rybryb"
PART2_SAMPLE2 = "vrvbvg"
PART2_SAMPLE3 = "groovyyoyo"
PART2_SAMPLE4 = "roygbvroygbvroygbv"
PART2_EXPECTED1 = 32
PART2_EXPECTED2 = 33
PART2_EXPECTED3 = 55
PART2_EXPECTED4 = 103

def travel(route):
    print("--------------------")
    print(route)

    PATTERN = "roygbv"
    position = 0

    for step in route:
        print(f"Goto: {step}...")
        while True:
            position += 1
            light = PATTERN[position % len(PATTERN)]

            print(f"  {light}")
            if light == step:
                break
        print("  DING!")
        print(f"  Dist: {position}")

    return position


def part1(route):
    distance = travel(route)
    return distance

def part2(route):
    # longest route will always be to go in reverse order of pattern
    # so all r jumps, then all v jumps, etc.
    LONGEST_ORDER = "rvbgyo"
    new_route = ""

    # build a new route based on freq of order above
    for light in LONGEST_ORDER:
        num_lights = route.count(light)
        new_route += (light * num_lights)

    distance = travel(new_route)
    return distance

if __name__ == "__main__":
    # 1. Test against sample input first
    assert part1(PART1_SAMPLE1) == PART1_EXPECTED1
    assert part1(PART1_SAMPLE2) == PART1_EXPECTED2
    assert part1(PART1_SAMPLE3) == PART1_EXPECTED3
    assert part1(PART1_SAMPLE4) == PART1_EXPECTED4
    assert part2(PART2_SAMPLE1) == PART2_EXPECTED1
    assert part2(PART2_SAMPLE2) == PART2_EXPECTED2
    assert part2(PART2_SAMPLE3) == PART2_EXPECTED3
    assert part2(PART2_SAMPLE4) == PART2_EXPECTED4
    print("Test samples passed!")
    input("Press a key...")

    # 2. Run on actual puzzle input
    data = get_lines(DAY)
    print("Part 1:", part1(data[0]))
    print("Part 2:", part2(data[0]))
