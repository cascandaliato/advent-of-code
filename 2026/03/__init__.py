import itertools

from pyutils import *


def parse(lines):
    return lines


@expect(
    {
        "test1": 1,
        "test2": 1,
        "test3": 1,
        "test4": 1,
        "test5": 2,
        "test6": 2,
        "test7": 2,
        "test8": 2,
        "test9": 5,
        "test10": 30,
    }
)
def solve1(input):
    seen, res = set(), 0
    for i, line in enumerate(input):
        for j in range(len(line) - 1):
            if line[j] != "#":
                continue
            for k in range(j + 1, len(line)):
                if line[k] != "#":
                    continue
                seen.add(((i, j), (i, k)))
                if ((i - (k - j), j), (i - (k - j), k)) in seen:
                    res += 1
    return res


@expect(
    {
        "test11": 1,
        "test12": 1,
        "test13": 1,
        "test14": 1,
        "test15": 6,
        "test16": 6,
        "test17": 5,
        "test18": 196,
    }
)
def solve2(input):
    trees, squares = set(), set()
    for i, line in enumerate(input):
        for j, c in enumerate(line):
            if c == "#":
                trees.add((i, j))

    for a, b in itertools.combinations(trees, 2):
        dr, dc = b[0] - a[0], b[1] - a[1]  # dy dx
        if (c := (a[0] + dc, a[1] - dr)) in trees and (
            d := (b[0] + dc, b[1] - dr)
        ) in trees:
            squares.add(tuple(sorted([a, b, c, d])))
        if (c := (a[0] - dc, a[1] + dr)) in trees and (
            d := (b[0] - dc, b[1] + dr)
        ) in trees:
            squares.add(tuple(sorted([a, b, c, d])))

    return len(squares)
