import os.path

import networkx as nx


def construct_graph(instructions: list[str]):
    G = nx.Graph()
    for row in instructions:
        l, r = row.split("-")
        for x in r.split(","):
            G.add_edge(l, x)
    return G


def main():
    dirname = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(dirname, "input.txt"), "r") as f:
        lines = [line.strip() for line in f]
        G = construct_graph(lines)
        print(nx.center(G))


if __name__ == "__main__":
    main()


def test_find_center():
    assert find_center(["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"]) == 6
