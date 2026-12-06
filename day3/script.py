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


def count_rotated_squares(map: str):
    # Loop over rows and columns
    lines = [line.strip() for line in map.splitlines()]
    all_trees = []
    squares = 0
    for row in range(len(lines)):
        for col in range(len(lines[0])):
            if lines[row][col] == "#":
                all_trees.append((col, row))
    for i, tree in enumerate(all_trees):
        squares += find_rotated_squares(tree, all_trees[i + 1 :])
    return squares


def find_rotated_squares(tree: (int, int), all_trees: list[(int, int)]) -> int:
    count = 0
    if len(all_trees) < 3:
        return count
    for next_tree in all_trees:
        x, y = next_tree[0] - tree[0], next_tree[1] - tree[1]
        if (tree[0] - y, tree[1] + x) in all_trees and (
            next_tree[0] - y,
            next_tree[1] + x,
        ) in all_trees:
            count += 1
    return count


def main():
    dirname = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(dirname, "map.txt"), "r") as f:
        lines = [line.strip() for line in f]
        print(count_squares("\n".join(lines)))
        print(count_rotated_squares("\n".join(lines)))


if __name__ == "__main__":
    main()


# region test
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


# endregion


# region test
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
        """.#...
....#
.....
#....
...#.""",
        1,
    ),
    (
        """..#..
.....
#...#
.....
..#..""",
        1,
    ),
    (
        """....#..
.......
#......
.......
......#
.......
..#....""",
        1,
    ),
    (
        """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",
        6,
    ),
    (
        """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
        6,
    ),
    (
        """#.###
.##.#
##.##
.#.#.
.##.#""",
        5,
    ),
    (
        """#######
#######
#######
#######
#######
#######
#######""",
        196,
    ),
]


@pytest.mark.parametrize("map,expected", testdata)
def test_count_rotated_squares(map: str, expected: int):
    assert count_rotated_squares(map) == expected


# endregion
