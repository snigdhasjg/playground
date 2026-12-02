"""Run an Advent of Code 2026 solution.

Set the day in the main(<day>) call at the bottom, then: uv run run.py
"""
import importlib
import logging
import os
import sys
import textwrap
from pathlib import Path

YEAR = 2026
HERE = Path(__file__).parent

LOG = logging.getLogger(__name__)


def get_data(module, day: int):
    if module.DEVELOPMENT_PHASE:
        return None

    aocd_dir = HERE / '.aocd_config'
    aocd_dir.mkdir(exist_ok=True)
    os.environ['AOCD_DIR'] = str(aocd_dir)

    import aocd
    return aocd.get_data(day=day, year=YEAR)


def run_part(module, part: int, raw_input):
    print(f'Part {part}:')
    example = getattr(module, f'part{part}_example')
    solve = getattr(module, f'part{part}')
    print('\tExample: ', solve(textwrap.dedent(example())))
    if raw_input:
        print('\tData: ', solve(raw_input))


def main(day: int):
    sys.path.insert(0, str(HERE))
    module = importlib.import_module(f'day{day}')
    logging.basicConfig(level=module.LOG_LEVEL, format='%(message)s')

    data = get_data(module, day)

    print(f'DAY {day}\n--------------')
    if module.PART_1_ENABLE:
        run_part(module, 1, data)
        print('--------------')
    if module.PART_2_ENABLE:
        run_part(module, 2, data)


if __name__ == '__main__':
    main(2)
