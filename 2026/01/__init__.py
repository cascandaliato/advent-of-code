from collections import Counter

from pyutils import *


def parse(lines):
    return [int(line) for line in lines]


@expect({"test": 186276})
def solve1(ids):
    (a, _), (b, _), (c, _) = Counter(ids).most_common()[:3]
    return a * b * c


@expect({"test": 193050})
def solve2(ids):
    (a, _), (b, _), (c, _) = Counter(ids).most_common()[-3:]
    return a * b * c
