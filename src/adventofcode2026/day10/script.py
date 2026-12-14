import os.path

import networkx as nx
import pytest


def get_right_neighbor(rows: list[list[str]], row: int, col: int):
    return rows[row][col + 1] if col < len(rows[0]) - 1 else None


def get_lower_neighbor(rows: list[list[str]], row: int, col: int):
    return rows[row + 1][col] if row < len(rows) - 1 else None


def compute_distances(input: str):
    rows = [list(row) for row in input.splitlines()]
    G = nx.Graph()
    robots = []
    shelters = []
    for row in range(1, len(rows) - 1):
        for col in range(1, len(rows[row]) - 1):
            if rows[row][col] != "#":
                if get_right_neighbor(rows, row, col) != "#":
                    G.add_edge((row, col), (row, col + 1))
                if get_lower_neighbor(rows, row, col) != "#":
                    G.add_edge((row, col), (row + 1, col))

            if rows[row][col] == "@":
                robots.append((row, col))

            if rows[row][col] == "S":
                shelters.append((row, col))

    # nx.draw_networkx(G)
    # plt.show()

    return sum(
        [
            nx.shortest_path_length(G, robot, shelter)
            for robot, shelter in zip(robots, shelters)
        ],
    )


def main():
    dirname = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(dirname, "input.txt"), "r") as f:
        lines = [line.strip() for line in f]
        boards = [lines[:9], lines[10:17], lines[18:27], lines[28:45], lines[46:]]
        result = 1
        for board in boards:
            result *= compute_distances("\n".join(board))
        print(result)


if __name__ == "__main__":
    main()


@pytest.mark.parametrize(
    "input, expected",
    [
        (
            """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################""",
            28,
        ),
        (
            """#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################""",
            36,
        ),
        (
            """#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################""",
            48,
        ),
    ],
)
def test_compute_distances(input: str, expected: int):
    assert compute_distances(input) == expected
