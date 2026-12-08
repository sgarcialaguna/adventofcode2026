from treelib.tree import Node, Tree


def all_combinations(operations: list[str]):
    result = set()
    tree = Tree()
    tree.create_node(0)
    while True:
        new_numbers_in_row = set()
        for node_id in tree.expand_tree(mode=Tree.WIDTH):
            new_numbers = create_children(tree, tree[node_id], operations, result)
            if not new_numbers:
                continue
            new_numbers_in_row = new_numbers_in_row.union(new_numbers)
        if not new_numbers_in_row:
            break

    return result


def create_children(
    tree: Tree, node: Node, operations: list[str], seen: set[int]
) -> list[Node]:
    new_numbers = []
    if node.tag in seen:
        return []
    seen.add(node.tag)
    for op in operations:
        result = apply_operation(node.tag, op)
        if result in seen or result > 9999:
            continue
        new_numbers.append(result)
        tree.create_node(result, parent=node)

    return new_numbers


def apply_operation(val: int, op: str):
    if len(op) == 1:
        return val * 10 + int(op)
    if op.startswith("*"):
        return val * int(op[1:])
    if op.startswith("/"):
        return val // int(op[1:])
    if "->" in op:
        l, r = op.split("->")
        return int(str(val).replace(str(l), str(r)))
    if op == "oct":
        return int(oct(val)[2:])
    if op == "bksp":
        return val // 10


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
