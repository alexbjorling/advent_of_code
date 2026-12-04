import itertools
import time

t0 = time.time()

# read
lines = []
with open("input.txt", "r") as fp:
    for line in fp:
        lines.append(line.strip())

# possible colors
colors = "roygbv"

# a function to check a sequence against a code - should be regex
def check(code, sequence):
    repeat = sequence * (len(code) // len(sequence) + 1)
    for i in range(len(code)):
        if (code[i] != "?") and (code[i] != repeat[i]):
            return False
    return True

tot = 0
for code in lines:
    # brute force it - better solution in part 2
    done = False
    for n in range(1, len(code) + 1):
        # all the combinations of length n
        for combo in itertools.product(*(code,)*n):
            if check(code, combo):
                tot += n
                done = True
                break
        if done:
            break
    if not done:
        raise Exception(f"code {code} not matched")

print(time.time() - t0)

assert tot == 8066