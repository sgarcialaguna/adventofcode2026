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

            candidates = {"L", "F", "J", "7", "-", "|"}
            junctions = {"L", "F", "J", "7"}
            connect_left = ["J", "7", "-", "."]
            connect_right = ["L", "F", "-", "."]
            connect_up = ["L", "J", "|", "."]
            connect_down = ["F", "7", "|", "."]

            left, right, up, down = (
                get_left_neighbor(rows, row, col),
                get_right_neighbor(rows, row, col),
                get_upper_neighbor(rows, row, col),
                get_lower_neighbor(rows, row, col),
            )

            # Straight line must connect two mirroing junctions
            if (
                left in junctions
                and right in junctions
                and left in connect_right
                and right in connect_left
            ):
                rows[row][col] = "-"
                continue

            if (
                up in junctions
                and down in junctions
                and up in connect_down
                and down in connect_up
            ):
                rows[row][col] = "|"
                continue

            if left not in connect_right:
                for c in connect_left:
                    candidates.discard(c)

            if right not in connect_left:
                for c in connect_right:
                    candidates.discard(c)

            if down not in connect_up:
                for c in connect_down:
                    candidates.discard(c)

            if up not in connect_down:
                for c in connect_up:
                    candidates.discard(c)

            # No T-junctions
            for i in (left, down, right, up):
                if i in junctions:
                    candidates.discard(i)

            if len(candidates) == 1:
                rows[row][col] = candidates.pop()

    return "\n".join(["".join(row) for row in rows])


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
