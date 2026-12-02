import logging
import re

LOG = logging.getLogger(__name__)
LOG_LEVEL = logging.DEBUG
DAY = 10
DEVELOPMENT_PHASE = True
PART_1_ENABLE = True
PART_2_ENABLE = False


def part1_example():
    return """\
        [.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
        [...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
        [.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}"""


MANUAL_PATTERN = r"\[([.#]+)\] ([()\d, ]+) \{([\d,]+)\}"


class Light:
    # Example: . or #
    def __init__(self, desired_state: str):
        self.__desired_state = desired_state == "#"
        self.__current_state = False

    def __repr__(self):
        return "#" if self.__desired_state else "."

    def reset(self):
        self.__current_state = False

    def toggle(self):
        self.__current_state = not self.__current_state

    def is_desired_state(self):
        return self.__desired_state == self.__current_state


class Button:
    # Example: (2,3)
    def __init__(self, button: str, lights: list[Light]):
        self.light_ids: list[int] = list(map(int, button.removeprefix("(").removesuffix(")").split(",")))
        self.lights: list[Light] = []
        for i in range(len(lights)):
            if i in self.light_ids:
                self.lights.append(lights[i])

    def __repr__(self):
        return ','.join(map(str, self.light_ids))

    def press(self):
        [light.toggle() for light in self.lights]


class Manual:
    # Example: [.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
    def __init__(self, manual: str):
        parsed_manual = re.search(MANUAL_PATTERN, manual)
        self.lights: list[Light] = list(map(Light, list(parsed_manual.group(1))))
        self.buttons: list[Button] = list(map(lambda x: Button(x, self.lights), parsed_manual.group(2).split(" ")))
        # self.joltage: list[int] = list(map(int, parsed_manual.group(3).split(",")))

    def __repr__(self):
        return f"{''.join(map(str, self.lights))} | ({') ('.join(map(str, self.buttons))})"




def part1(raw_input: str):
    manuals = list(map(str, map(Manual, raw_input.splitlines())))

    LOG.debug('\n'.join(manuals))


def part2_example():
    return """\
        multi
        line
        input"""


def part2(raw_input: str):
    pass
