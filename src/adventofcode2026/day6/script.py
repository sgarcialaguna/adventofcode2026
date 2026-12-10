import os.path

import matplotlib.pyplot as plt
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

        pos = nx.spectral_layout(G, center=(0, 0))
        nx.draw_networkx(G, pos, node_size=1)
        for i in range(1, 4):
            shortest_path = nx.shortest_path(G, str(i), "2026")
            nx.draw_networkx_nodes(G, pos, nodelist=shortest_path)
            edgelist = [
                (shortest_path[i], shortest_path[i + 1])
                for i in range(len(shortest_path) - 1)
            ]
            nx.draw_networkx_nodes(G, pos, nodelist=shortest_path)
            nx.draw_networkx_edges(
                G, pos, edgelist=edgelist, width=8, edge_color="tab:red"
            )
        plt.show()


if __name__ == "__main__":
    main()


def test_find_center():
    G = construct_graph(["7-8", "6-9,8", "1-4,6", "5-7,6,2", "9-2,4", "3-1", "8-3"])
    assert nx.center(G) == ["6"]
