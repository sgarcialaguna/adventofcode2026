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
    try:
        return rows[row][col - 1]
    except IndexError:
        return None


def get_right_neighbor(rows: list[str][str], row: int, col: int):
    try:
        return rows[row][col + 1]
    except IndexError:
        return None


def get_upper_neighbor(rows: list[str][str], row: int, col: int):
    try:
        return rows[row - 1][col]
    except IndexError:
        return None


def get_lower_neighbor(rows: list[str][str], row: int, col: int):
    try:
        return rows[row + 1][col]
    except IndexError:
        return None


def reconstruct_board_iteration(board: str):
    rows = [list(row.strip()) for row in board.splitlines()]
    nrows = len(rows)
    ncols = len(rows[0])
    for row in range(nrows):
        for col in range(ncols):
            # Already solved
            if rows[row][col] != ".":
                continue

            # '-' goes between F/L and 7/J
            if (
                col > 0
                and col < ncols - 1
                and rows[row][col - 1] in ["F", "L"]
                and rows[row][col + 1] in ["7", "J"]
            ):
                rows[row][col] = "-"
                continue

            # '|' goes between F/7 and L/J
            if (
                row > 0
                and row < nrows - 1
                and rows[row - 1][col] in ["F", "7"]
                and rows[row + 1][col] in ["L", "J"]
            ):
                rows[row][col] = "-"
                continue

            # Corners are easy
            if row == 0 and col == 0:
                rows[row][col] = "F"
                continue
            if row == 0 and col == ncols - 1:
                rows[row][col] = "7"
                continue
            if row == nrows - 1 and col == 0:
                rows[row][col] = "L"
                continue
            if row == nrows - 1 and col == ncols - 1:
                rows[row][col] = "J"
                continue

            candidates = {"-", "|", "F", "7", "L", "J"}

            # No T-junctions
            junctions = ["L", "F", "J", "7"]
            if col > 0 and rows[row][col - 1] in junctions:
                candidates.discard(rows[row][col - 1])

            if col < ncols - 1 and rows[row][col + 1] in junctions:
                candidates.discard(rows[row][col + 1])

            if row > 0 and rows[row - 1][col] in junctions:
                candidates.discard(rows[row - 1][col])

            if row < nrows - 1 and rows[row + 1][col] in junctions:
                candidates.discard(rows[row + 1][col])

            # - and | can't connect within a row
            if col > 0 and rows[row][col - 1] == "-":
                candidates.discard("|")

            if col < ncols - 1 and rows[row][col + 1] == "-":
                candidates.discard("|")

            # - and | can't connect within a column
            if row > 0 and rows[row - 1][col] == "|":
                candidates.discard("-")

            if row < ncols - 1 and rows[row + 1][col] == "|":
                candidates.discard("-")

            # First row, cannot connect up
            # Spot above is damaged, cannot connect up
            # No T-junction
            if row == 0 or rows[row - 1][col] in ["#", "-", "L", "J"]:
                candidates.discard("|")
                candidates.discard("L")
                candidates.discard("J")

            # Last row, cannot connect down
            # Spot below is damaged, cannot connect down
            # No T-junction
            if row == nrows - 1 or rows[row + 1][col] in ["#", "-", "F", "7"]:
                candidates.discard("|")
                candidates.discard("F")
                candidates.discard("7")

            # First col, cannot connect left
            # Spot left is damaged,  cannot connect left
            # No T-junction
            if col == 0 or rows[row][col - 1] in ["#", "|", "J", "7"]:
                candidates.discard("-")
                candidates.discard("J")
                candidates.discard("7")

            # Last col, cannot connect right
            # Spot right is damaged, cannot connect right
            # No T-junction
            if col == ncols - 1 or rows[row][col + 1] in ["#", "|", "F", "L"]:
                candidates.discard("-")
                candidates.discard("F")
                candidates.discard("L")

            if len(candidates) == 1:
                rows[row][col] = candidates.pop()

    return "\n".join(["".join(row) for row in rows])


def test_reconstruct_board():
    #     assert (
    #         (reconstruct_board("""...#..
    # ......
    # F...F.
    # L..7..
    # ......
    # ...#.."""))
    #         == """F-7#F7
    # L.....
    # F..JF.
    # L..7..
    # F.....
    # L-J#LJ"""
    #     )
    assert (
        reconstruct_board("""..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........""")
        == """F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J"""
    )
