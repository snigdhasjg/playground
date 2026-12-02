import logging

LOG = logging.getLogger(__name__)
LOG_LEVEL = logging.DEBUG
DEVELOPMENT_PHASE = False
PART_1_ENABLE = False
PART_2_ENABLE = True


def part1_example():
    # roygbv
    return """\
        roygbvroygbvroygbv"""


def part1(raw_input: str):
    roygbv = "roygbv"
    waypoints = {key: idx for idx, key in enumerate(list(roygbv))}
    instructions = list(map(lambda x: waypoints[x], list(raw_input)))

    index = 0
    total = 0
    for instruction in instructions:
        diff = (instruction - index) % 6
        diff = diff if diff > 0 else 6
        LOG.debug(f"{roygbv[index]} -> {roygbv[instruction]}: {diff}")
        total += diff
        index = instruction

    return total


def part2_example():
    return part1_example()


def part2(raw_input: str):
    roygbv = "roygbv"
    waypoints = {key: idx for idx, key in enumerate(list(roygbv))}
    instructions = list(map(lambda x: waypoints[x], list(raw_input)))

    rearrange = dict()
    for instruction in instructions:
        rearrange[instruction] = rearrange.get(instruction, 0) + 1
    LOG.debug("rearranged: " + str(list(map(lambda x: (roygbv[x[0]], x[1]), rearrange.items()))))

    index = 0
    total = rearrange.pop(0, 0) * 6
    LOG.debug(f"start: {total}")
    for instruction in map(lambda x: waypoints[x], list("vbgyo")):
        occurrence = rearrange.pop(instruction, None)
        if not occurrence:
            continue
        diff = (instruction - index) % 6
        total += diff + max(occurrence - 1, 0) * 6
        LOG.debug(f"{roygbv[index]} -> {roygbv[instruction]}: {diff} -> {total}")
        index = instruction

    return total
