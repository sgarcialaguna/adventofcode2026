import os.path

import pytest


def count_squares(map: str):
    lines = [line.strip() for line in map.splitlines()]
    squares = 0
    for row in range(len(lines)):
        tree_cols = [i for i, val in enumerate(lines[row]) if val == "#"]
        for i, col in enumerate(tree_cols):
            try:
                next_cols = tree_cols[i + 1 :]
                for next_col in next_cols:
                    length = next_col - col
                    if (
                        lines[row + length][col] == "#"
                        and lines[row + length][col + length] == "#"
                    ):
                        squares += 1
            except ValueError, IndexError:
                continue

    return squares


def main():
    dirname = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(dirname, "map.txt"), "r") as f:
        lines = [line.strip() for line in f]
        print(count_squares("\n".join(lines)))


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
