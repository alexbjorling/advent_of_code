import time

# read
lines = []
with open("input.txt", "r") as fp:
    for line in fp:
        lines.append(line.strip())
code = "".join(lines)

# possible colors
colors = "roygbv"

# a function to recursively check a sequence against a code
def check(code, sequence):
    if len(code) == 0:
        return True
    # we need a mutable list, and crop the sequence at the end of the code
    sequence = list(sequence)[:min(len(sequence), len(code))]
    # examine the sequence step by step, fail if we find anything inconsistent
    for i in range(len(sequence)):
        c, s = code[i], sequence[i]
        if c != "?" and s == "?":
            # determine this sequence wildcard
            sequence[i] = code[i]
        elif c != "?" and s != "?" and (c != s):
            # incompatible
            return False
    return check(code[len(sequence):], sequence)

# check segment lengths
for n in range(1, len(code) + 1):
    if check(code, code[:n]):
        break

assert n == 1959
