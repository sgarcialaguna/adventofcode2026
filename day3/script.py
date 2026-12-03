import itertools
import os.path

import pytest


def is_square(combination):
    unique_rows = {row for [row, col] in combination}
    unique_cols = {col for [row, col] in combination}
    return (
        len(unique_rows) == 2
        and len(unique_cols) == 2
        and abs(unique_rows.pop() - unique_rows.pop())
        == abs(unique_cols.pop() - unique_cols.pop())
    )


def count_squares(map: str):
    lines = [line.strip() for line in map.splitlines()]
    trees = []
    for row in range(len(lines)):
        for col in range(len(lines[row])):
            if lines[row][col] == "#":
                trees.append((row, col))
    combinations = itertools.combinations(trees, 4)
    squares = [combination for combination in combinations if is_square(combination)]
    return len(squares)


def main():
    dirname = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(dirname, "map.txt"), "r") as f:
        map = f.readlines()
    print(count_squares("\n".join(map)))


if __name__ == "__main__":
    main()


testdata = [
    (
        """#...#
.....
.....
.....
#...#""",
        1,
    ),
    (
        """.#..#
.....
.....
.#..#
.....""",
        1,
    ),
    (
        """.....
.....
.##..
.##..
.....""",
        1,
    ),
    # hmm....
    (
        """#.###
    .##.#
    ##.##
    .#.#.
    .##.#""",
        1,
    ),
    (
        """#..#
.##.
.##.
#..#""",
        2,
    ),
    (
        """#...#
.....
..#.#
.....
#.#.#""",
        2,
    ),
    (
        """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
        2,
    ),
    (
        """.##..
.##.#
.....
#.##.
..##.""",
        2,
    ),
    (
        """#.#.#
.....
#.#.#
.....
#.#.#""",
        5,
    ),
    (
        """#####
#####
#####
#####
#####""",
        30,
    ),
]


@pytest.mark.parametrize("map,expected", testdata)
def test_count_squares(map: str, expected: int):
    assert count_squares(map) == expected
