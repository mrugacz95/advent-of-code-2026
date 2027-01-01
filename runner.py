import runpy
import sys
from pathlib import Path

from aocd.models import Puzzle

path = Path(sys.argv[1])
part = sys.argv[2]
mode = sys.argv[3]

day = int(path.stem.removeprefix("day"))
puzzle = Puzzle(year=2026, day=day)

solution = runpy.run_path(str(path))
solve = solution[f"part{part}"]

if mode == "example":
    example = puzzle.examples[0]
    expected = example.answer_a if part == "1" else example.answer_b
    actual = solve(example.input_data)

    print(f"Expected: {expected}")
    print(f"Actual:   {actual}")

    if str(actual) != expected:
        print("❌ Incorrect!")
        print(f"Expected: {expected}")
        print(f"Actual:   {actual}")
        sys.exit(1)

    print(f"✅ Correct: {actual}")

elif mode == "submit":
    answer = solve(puzzle.input_data)
    print(f"Submitting: {answer}")

    if part == "1":
        puzzle.answer_a = answer
    elif part == "2":
        puzzle.answer_b = answer