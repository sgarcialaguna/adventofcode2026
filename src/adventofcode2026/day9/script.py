import pytest


def reconstruct_board(board: str):

    last_iteration = board[::]
    while True:
        next_iteration = reconstruct_board_iteration(last_iteration)
        if next_iteration == last_iteration:
            last_iteration = next_iteration[::]
            break
        last_iteration = next_iteration[::]

    rows = [list(row.strip()) for row in last_iteration.splitlines()]
    return "\n".join(["".join(row) for row in rows])


def get_left_neighbor(rows: list[str][str], row: int, col: int):
    return rows[row][col - 1] if col > 0 else None


def get_right_neighbor(rows: list[str][str], row: int, col: int):
    return rows[row][col + 1] if col < len(rows[0]) - 1 else None


def get_upper_neighbor(rows: list[str][str], row: int, col: int):
    return rows[row - 1][col] if row > 0 else None


def get_lower_neighbor(rows: list[str][str], row: int, col: int):
    return rows[row + 1][col] if row < len(rows) - 1 else None


def reconstruct_board_iteration(board: str):
    rows = [list(row.strip()) for row in board.splitlines()]
    nrows = len(rows)
    ncols = len(rows[0])
    for row in range(nrows):
        for col in range(ncols):
            # Already solved
            if rows[row][col] != ".":
                continue

            all_candidates = {"L", "F", "J", "7", "-", "|"}
            candidates = {"L", "F", "J", "7", "-", "|"}
            # junctions = {"L", "F", "J", "7"}
            connect_left = {"J", "7", "-", "."}
            connect_right = {"L", "F", "-", "."}
            connect_up = {"L", "J", "|", "."}
            connect_down = {"F", "7", "|", "."}

            left, right, up, down = (
                get_left_neighbor(rows, row, col),
                get_right_neighbor(rows, row, col),
                get_upper_neighbor(rows, row, col),
                get_lower_neighbor(rows, row, col),
            )

            if left not in connect_right:
                # If left does not connect to the right, we can't connect left
                for c in connect_left:
                    candidates.discard(c)
            elif left != ".":
                # If left *does* connect right, we must connect left
                for c in all_candidates - connect_left:
                    candidates.discard(c)

            if right not in connect_left:
                for c in connect_right:
                    candidates.discard(c)
            elif right != ".":
                for c in all_candidates - connect_right:
                    candidates.discard(c)

            if down not in connect_up:
                for c in connect_down:
                    candidates.discard(c)
            elif down != ".":
                for c in all_candidates - connect_down:
                    candidates.discard(c)

            if up not in connect_down:
                for c in connect_up:
                    candidates.discard(c)
            elif up != ".":
                for c in all_candidates - connect_up:
                    candidates.discard(c)

            if len(candidates) == 1:
                rows[row][col] = candidates.pop()

    return "\n".join(["".join(row) for row in rows])


def compute_cost(board: str):
    rows = [list(row.strip()) for row in board.splitlines()]
    lookup = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    cost = 0
    for row in range(len(rows)):
        for col in range(len(rows[0])):
            if rows[row][col] in [".", "#"]:
                continue
            base_cost = lookup[rows[row][col]]
            position_factor = 1000 * col + row + 1
            cost += base_cost * position_factor
    return cost


@pytest.mark.parametrize(
    "input, expected",
    [
        (
            """...#..
......
F...F.
L..7..
......
...#..""",
            """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ""",
        ),
        (
            """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""",
            """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J""",
        ),
    ],
)
def test_reconstruct_board(input: str, expected: str):
    assert (reconstruct_board(input)) == expected


@pytest.mark.parametrize(
    "input, expected",
    [
        (
            """F-7
|#|
L-J""",
            50104,
        ),
        (
            """F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ""",
            290521,
        ),
        (
            """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J""",
            1853455,
        ),
    ],
)
def test_compute_cost(input: str, expected: int):
    assert (compute_cost(input)) == expected


import os.path


def main():
    dirname = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(dirname, "input.txt"), "r") as f:
        lines = [line.strip() for line in f]
        board = reconstruct_board("\n".join(lines))
        print(compute_cost(board))


if __name__ == "__main__":
    main()
