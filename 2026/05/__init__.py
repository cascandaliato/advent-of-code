from pyutils import *


def parse(lines):
    return lines[0].split(" ")


def calc(op, n):
    if "bksp" in op:
        return n // 10
    elif "*" in op:
        return n * int(op[2:-1])
    elif "/" in op:
        return n // int(op[2:-1])
    elif "->" in op:
        a, b = op.split("->")
        return int(str(n).replace(a[1:], b[:-1]))
    elif "oct" in op:
        return int(oct(n)[2:])
    else:
        return n * 10 + int(op[1:-1])


@expect({"test": 4268})
def solve1(ops):
    seen = {0}
    for _ in range(3):
        next_ = set()
        for n in seen:
            for op in ops:
                next_.add(calc(op, n))
        seen.update(next_)
    return sum(seen)


@expect({"test": 35332647})
def solve2(ops):
    seen = {0}
    while True:
        next_ = set()
        for n in seen:
            for op in ops:
                if (m := calc(op, n)) <= 9999:
                    next_.add(m)
        if next_.issubset(seen):
            break
        seen.update(next_)
    return sum(seen)
