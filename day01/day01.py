import unittest
from collections import Counter
from functools import reduce

from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=1)


def part1(data: str) -> int:
    input: list[int] = list(map(int, data.splitlines()))
    counter = Counter(input)
    most_common: list[tuple[int, int]] = sorted(counter.items(), key=lambda x: x[1], reverse=True)
    ids = [item[0] for item in most_common]
    return reduce(lambda acc, x: acc * x, ids[:3])


def part2(data: str) -> int:
    input: list[int] = list(map(int, data.splitlines()))
    counter = Counter(input)
    most_common: list[tuple[int, int]] = sorted(counter.items(), key=lambda x: x[1], reverse=False)
    ids = [item[0] for item in most_common]
    return reduce(lambda acc, x: acc * x, ids[:3])


class Day1(unittest.TestCase):

    def test_part1_example(self) -> None:
        expected = puzzle.examples[0].answer_a
        actual = part1(puzzle.examples[0].input_data)
        self.assertEqual(expected, str(actual))

    def test_part1(self) -> None:
        puzzle.answer_a = part1(puzzle.input_data)

    def test_part2_example(self) -> None:
        expected = puzzle.examples[0].answer_b
        actual = part2(puzzle.examples[0].input_data)
        self.assertEqual(expected, actual)

    def test_part2(self) -> None:
        puzzle.answer_b = part2(puzzle.input_data)


if __name__ == '__main__':
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(Day1)
    unittest.TextTestRunner().run(suite)
