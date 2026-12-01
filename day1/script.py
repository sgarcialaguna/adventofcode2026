from functools import reduce
import operator
from collections import Counter

ids: list[int] = []
with open("ids.txt", "r", encoding="utf8") as f:
    ids = [int(id.strip()) for id in f.readlines()]
counter = Counter(ids)
most_common = [num for (num, count) in counter.most_common(3)]
print(reduce(operator.mul, most_common, 1))
