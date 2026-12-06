import itertools
import os.path

import pytest


def get_unique_letters(s: str) -> set[str]:
    return {letter for letter in s if letter != "?"}


def shortest_sequence(barcode: str) -> int:
    unique_letters = get_unique_letters(barcode)
    if len(unique_letters) <= 1:
        return 1
    for i in range(len(unique_letters), len(barcode)):
        for cand in get_all_candidates(barcode[:i], unique_letters):
            if sequence_matches_barcode(cand, barcode):
                print(cand, barcode)
                return i

    print(barcode)
    return len(barcode)


def sequence_matches_barcode(sequence: str, barcode: str):
    for i in range(len(barcode)):
        if barcode[i] != "?" and sequence[i % len(sequence)] != barcode[i]:
            return False
    return True


def get_all_candidates(sequence: str, unique_letters: set[str]) -> list[str]:
    number_of_wildcards = len([l for l in sequence if l == "?"])
    if number_of_wildcards == 0:
        return [sequence]
    candidates = []
    for p in itertools.product(unique_letters, repeat=number_of_wildcards):
        new_candidate = sequence
        for l in p:
            new_candidate = new_candidate.replace("?", l, count=1)
        candidates.append(new_candidate)
    return candidates


def main():
    dirname = os.path.abspath(os.path.dirname(__file__))
    with open(os.path.join(dirname, "barcodes.txt"), "r") as f:
        result = sum([shortest_sequence(line.strip()) for line in f])
        print(result)


if __name__ == "__main__":
    main()


@pytest.mark.parametrize(
    "sequence, unique_letters, expected",
    [
        ("rgb", {"r", "g", "b"}, ["rgb"]),
        ("?r", {"r", "v"}, ["rr", "vr"]),
        ("??gr", {"g", "r"}, ["gg", "rr", "gr", "rg"]),
    ],
)
def test_get_all_candidates(sequence, unique_letters, expected):
    assert get_all_candidates(sequence, unique_letters).sort() == expected.sort()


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
    ],
)
def test_shortest_sequence(barcode: str, expected: int):
    assert shortest_sequence(barcode) == expected
