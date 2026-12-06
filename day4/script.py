import itertools
import math
import os.path

import pytest


def get_unique_letters(s: str) -> set[str]:
    return {letter for letter in s if letter != "?"}


def shortest_sequence(barcode: str) -> int:
    unique_letters = get_unique_letters(barcode)
    if len(unique_letters) <= 1:
        return 1
    for i in range(len(unique_letters), len(barcode)):
        lcm = math.lcm(i, len(barcode))
        repeating_barcode = barcode * (lcm // len(barcode))
        batches = list(itertools.batched(repeating_barcode, i))
        cand = ""
        for j in range(i):
            cand += next((batch[j] for batch in batches if batch[j] != "?"), "?")
        if sequence_matches_barcode(cand, barcode):
            return i

    return len(barcode)


def sequence_matches_barcode(sequence: str, barcode: str):
    for i in range(len(barcode)):
        if barcode[i] != "?" and sequence[i % len(sequence)] != barcode[i]:
            return False
    return True


def main():
    dirname = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(dirname, "barcodes.txt"), "r") as f:
        lines = [line.strip() for line in f]
        result = sum([shortest_sequence(line) for line in lines])
        print(result)

        result = shortest_sequence("".join(line.strip() for line in lines))
        print(result)


if __name__ == "__main__":
    main()


@pytest.mark.parametrize(
    "sequence, barcode",
    [
        ("rgb", "rgbrgbrgbr"),
        ("vr", "?rv"),
        (
            "ovyvo",
            "o??v???y",
        ),
        ("bvbg", "??bg?v??"),
        ("gr", "??gr"),
    ],
)
def test_sequence_matches_barcode(sequence, barcode):
    assert sequence_matches_barcode(sequence, barcode)


@pytest.mark.parametrize(
    "barcode, expected",
    [
        ("rgbrgbrgbr", len("rgb")),
        ("?rv", len("vr")),
        ("o??v???y", len("ovyvo")),
        ("??bg?v??", len("bvbg")),
        ("??b?????", len("b")),
        ("???", len("r")),
        ("??gr", len("gr")),
        (
            """rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r""",
            len("rrovbrgogryybvro"),
        ),
    ],
)
def test_shortest_sequence(barcode: str, expected: int):
    assert shortest_sequence(barcode) == expected
