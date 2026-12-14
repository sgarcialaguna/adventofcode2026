import os.path


def run_program(acc: int, program: list[str]):
    acc = acc + 48 if acc < 460 else acc
    for line in program:
        expression = line[6:]
        if "if acc" in expression:
            expression += " else acc"
        acc = eval(expression, locals={"acc": acc})
    return acc


def main():
    dirname = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(dirname, "input.txt"), "r") as f:
        lines = [line.strip() for line in f]
        print(run_program(2026, lines))


if __name__ == "__main__":
    main()


def test_foo():
    program = [
        "acc = acc + 48 if acc < 460",
        "acc = 1538 - acc",
        "acc = 2109 - acc if acc > 1055",
        "acc = acc + 513",
        "acc = 3937 - acc",
        "acc = 4773 - acc if acc > 2385",
        "acc = acc + 1 if acc > 2380",
        "acc = 4765 - acc if acc < 2382",
        "acc = acc + -1 if acc < 2384",
        "acc = 4769 - acc if acc < 2385",
        "acc = acc + -359",
    ]
    seed = 2026

    assert run_program(seed, program) == 3545
