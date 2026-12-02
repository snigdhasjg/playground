import logging

from functools import reduce
from operator import mul

LOG = logging.getLogger(__name__)
LOG_LEVEL = logging.INFO
DEVELOPMENT_PHASE = False
PART_1_ENABLE = True
PART_2_ENABLE = True


def part1_example():
    return """\
        57
        57
        55
        57
        76
        78
        57
        45
        43
        78
        43
        76
        43
        78
        57
        45
        57
        76
        43
        43
        76"""


def part1(raw_input: str):
    numbers = list(map(int, raw_input.splitlines()))

    occurrence = dict()
    for number in numbers:
        occurrence[number] = occurrence.get(number, 0) + 1

    top_3 = sorted(occurrence.items(), key=lambda x: x[1], reverse=True)[:3]
    return reduce(mul, map(lambda x: x[0], top_3))


def part2_example():
    return """\
        57
        57
        55
        57
        76
        78
        57
        45
        43
        78
        43
        76
        43
        78
        57
        45
        57
        76
        43
        43
        76"""


def part2(raw_input: str):
    numbers = list(map(int, raw_input.splitlines()))

    occurrence = dict()
    for number in numbers:
        occurrence[number] = occurrence.get(number, 0) + 1

    top_3 = sorted(occurrence.items(), key=lambda x: x[1], reverse=True)[-3:]
    return reduce(mul, map(lambda x: x[0], top_3))
