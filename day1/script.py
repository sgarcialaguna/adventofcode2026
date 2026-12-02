import operator
import os.path
from collections import Counter
from functools import reduce

dirname = os.path.abspath(os.path.dirname(__file__))


def main():
    ids: list[int] = []
    with open(os.path.join(dirname, "ids.txt"), "r", encoding="utf8") as f:
        ids = [int(id.strip()) for id in f]
    counter = Counter(ids)

    most_common = [num for (num, count) in counter.most_common(3)]
    print(f"Most common: {reduce(operator.mul, most_common, 1)}")

    least_common = [num for (num, count) in counter.most_common()[:-4:-1]]
    print(f"Least common: {reduce(operator.mul, least_common, 1)}")


if __name__ == "__main__":
    main()
