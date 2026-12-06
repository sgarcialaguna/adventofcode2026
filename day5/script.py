import itertools


def all_combinations(operations: list[str]):
    result = set()
    for i in range(4):
        for j in itertools.product(operations, repeat=i):
            result.add(apply_operations(j))
    return result


def apply_operations(operations: list[str]):
    result = 0

    for op in operations:
        if len(op) == 1:
            result = result * 10 + int(op)
        elif op.startswith("*"):
            result = result * int(op[1:])
        elif op.startswith("/"):
            result = result // int(op[1:])
        elif "->" in op:
            l, r = op.split("->")
            result = int(str(result).replace(str(l), str(r)))
        elif op == "oct":
            result = int(oct(result)[2:])
        elif op == "bksp":
            result = result // 10

    return result


def main():
    print(
        sum(
            all_combinations(
                ["/2", "0->1", "1->9", "bksp", "*5", "2", "9", "*8", "oct"]
            )
        )
    )


if __name__ == "__main__":
    main()


def test_microwave():
    assert all_combinations(["9", "*9", "/2", "1->9", "oct", "bksp"]) == {
        0,
        1,
        2,
        4,
        5,
        8,
        9,
        11,
        13,
        36,
        40,
        49,
        81,
        89,
        99,
        119,
        121,
        143,
        729,
        819,
        891,
        999,
    }
