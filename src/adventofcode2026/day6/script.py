import os.path
from collections import defaultdict


def find_center(instructions: list[str]):
    edges: dict[str, set[str]] = defaultdict(set)
    for row in instructions:
        l, r = row.split("-")
        for x in r.split(","):
            edges[l].add(x)
            edges[x].add(l)
    while len(edges) > 1:
        edges = peel_layer(edges)
    return int(next(iter(edges)))


def peel_layer(edges: dict[str, set[str]]):
    to_delete: set[str] = set()
    for n, value in edges.items():
        if len(value) < 4:
            to_delete.add(n)
    for n in to_delete:
        del edges[n]
    for n, value in edges.items():
        edges[n] = value - to_delete
    return edges


def main():
    dirname = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(dirname, "input.txt"), "r") as f:
        lines = [line.strip() for line in f]
        result = find_center(lines)
        print(result)


if __name__ == "__main__":
    main()


def test_find_center():
    assert find_center(["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]) == 6
