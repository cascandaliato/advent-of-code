import collections

from pyutils import *

pattern = "roygbv"


def parse(lines):
    return lines[0]


@expect({"test": 16})
def solve1(program):
    idx = {c: i for i, c in enumerate(pattern)}
    pos_cur, res = "r", 0
    for pos_next in program:
        res += ((idx[pos_next] - idx[pos_cur]) % len(idx)) or len(idx)
        pos_cur = pos_next
    return res


@expect({"test2": 32, "test3": 33, "test4": 55, "test5": 103})
def solve2(program):
    distances = {
        c: sorted(
            [
                (((j - i) % len(pattern)) or len(pattern), o)
                for (j, o) in enumerate(pattern)
            ],
            reverse=True,
        )
        for i, c in enumerate(pattern)
    }
    count = collections.Counter(program)
    pos_cur, res = "r", 0
    for _ in range(len(program)):
        for d, pos_next in distances[pos_cur]:
            if count[pos_next]:
                res += d
                count[pos_next] -= 1
                pos_cur = pos_next
                break
    return res
