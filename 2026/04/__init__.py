from pyutils import *


def parse(lines):
    return lines


@expect({"test1": 16})
def solve1(barcodes):
    def verify(barcode, instructions_len):
        instructions = ["?"] * instructions_len
        for i in range(0, len(barcode), instructions_len):
            for j in range(instructions_len):
                if i + j >= len(barcode):
                    return True
                elif barcode[i + j] == "?":
                    continue
                elif instructions[j] == "?":
                    instructions[j] = barcode[i + j]
                elif barcode[i + j] != instructions[j]:
                    return False
        return True

    res = 0
    for barcode in barcodes:
        for instructions_len in range(1, len(barcode) + 1):
            if verify(barcode, instructions_len):
                res += instructions_len
                break
    return res


@expect({"test2": 16})
def solve2(input):
    return solve1(["".join(input)])
