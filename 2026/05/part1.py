from util import apply
import itertools

with open("input.txt", "r") as fp:
    buttons = fp.readline().strip().split(" ")
buttons.append("[]")  # no press

results = set()
for presses in itertools.product(*(3 * (buttons,))):
    num = 0
    for p in presses:
        num = apply(num, p)
    results.add(num)

assert sum(results) == 19096
