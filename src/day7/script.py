import os.path
import re

from z3 import RealVector, Solver


def add_constraint(s: Solver, vectors: dict[str, RealVector], statement: str):
    at = r"(\w+) is at (\d+),(\d+)"
    match = re.match(at, statement)
    if match:
        name, x, y = match.groups()
        vec = RealVector(name, 2)
        s.add(vec[0] == int(x), vec[1] == int(y))
        vectors[name] = vec
        return

    dist = r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)"
    match = re.match(dist, statement)
    if match:
        left, x, y, right = match.groups()
        for v in (left, right):
            if v not in vectors:
                vectors[v] = RealVector(v, 2)
        left_vec, right_vec = vectors[left], vectors[right]
        s.add(
            right_vec[0] + int(x) == left_vec[0],
            right_vec[1] + int(y) == left_vec[1],
        )
        return

    between = r"(\w+) is between (\w+) and (\w+)"
    match = re.match(between, statement)
    if match:
        a, b, c = match.groups()
        for v in (a, b, c):
            if v not in vectors:
                vectors[v] = RealVector(v, 2)
        a_vec, b_vec, c_vec = vectors[a], vectors[b], vectors[c]
        s.add(a_vec[0] == b_vec[0] + ((c_vec[0] - b_vec[0]) / 2))
        s.add(a_vec[1] == b_vec[1] + ((c_vec[1] - b_vec[1]) / 2))
        return

    raise Exception("OH NOES")


def search_shovel(statements: list[str]):
    vectors: dict[str, RealVector] = {}
    s = Solver()
    for statement in statements:
        add_constraint(s, vectors, statement)

    return next(s.solutions(vectors["SHOVEL"]))


def search_x(statements: list[str]):
    vectors: dict[str, RealVector] = {}
    s = Solver()
    for statement in statements:
        add_constraint(s, vectors, statement)

    return next(s.solutions(vectors["X"]))


def main():
    dirname = os.path.abspath(os.path.dirname(__file__))
    with open(
        os.path.join(
            dirname,
            "input.txt",
        ),
        "r",
    ) as f:
        statements = [l.strip() for l in f]
        print(search_shovel(statements))
        print(search_x(statements))


def test_search_shovel():
    assert search_shovel(
        [
            "A is at 10606,13707",
            "B is +17,-161 from A",
            "C is -91,+60 from D",
            "E is at 10379,13888",
            "G is +0,-0 from H",
            "SHOVEL is between F and C",
            "F is at 9960,13817",
            "D is between E and B",
        ]
    ) == [10185, 13797]


if __name__ == "__main__":
    main()
