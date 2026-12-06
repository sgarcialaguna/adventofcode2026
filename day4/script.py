import pytest


def shortest_sequence(barcode: str) -> str:
    for i in range(1, len(barcode)):
        div, mod = divmod(len(barcode), i)
        if barcode[:i] * div + barcode[:mod] == barcode:
            return barcode[:i]
    return barcode


def main():
    pass


if __name__ == "__main__":
    main()


@pytest.mark.parametrize("barcode, expected", [("rgbrgbrgbr", "rgb")])
def test_shortest_sequence(barcode: str, expected: str):
    assert shortest_sequence(barcode) == expected
