import unittest

from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=1)


def part1(data: str) -> int:
    return -1


def part2(data: str) -> int:
    return -1


class Day0(unittest.TestCase):

    def test_part1_example(self) -> None:
        expected = puzzle.examples[0].answer_a
        actual = part1(puzzle.examples[0].input_data)
        self.assertEqual(expected, actual)

    def test_part1(self) -> None:
        puzzle.answer_a = part1(puzzle.input_data)

    def test_part2_example(self) -> None:
        expected = puzzle.examples[0].answer_b
        actual = part2(puzzle.examples[0].input_data)
        self.assertEqual(expected, actual)

    def test_part2(self) -> None:
        puzzle.answer_b = part2(puzzle.input_data)


if __name__ == '__main__':
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(Day0)
    unittest.TextTestRunner().run(suite)
