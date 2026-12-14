from numpy import inf
from collections import Counter

# The program is a series of steps. Each step contains a
# new expression for acc, together with the inclusive range
# of input acc values over which it applies. We use inclusive
# ranges because then inf >= inf is true.
# (-inf, 100, acc - 4) means acc = acc - 4 if acc <= 100.
steps = []
with open("input.txt", "r") as fp:
    for line in fp:
        s = line[6:].split(" if ")
        expr = s[0].strip()
        # make a lambda function that does expr(acc)
        if expr.startswith("acc"):
            fun = lambda x, expr=expr: x + eval(expr.split("acc")[1])
        elif expr.strip().endswith("- acc"):
            fun = lambda x, expr=expr: eval(expr.split("- acc")[0]) - x
        else:
            raise Exception("should not be here")
        lower, upper = -inf, inf
        if len(s) > 1:
            if "<" in s[1]:
                upper = int(s[1].split("<")[1]) - 1  # inclusive
            elif ">" in s[1]:
                lower = int(s[1].split(">")[1]) + 1  # inclusive
            else:
                raise Exception("should not be here")
        steps.append((lower, upper, fun))

# helper to sort tuples
def sort(tup):
    return tuple(sorted(tup))

# Start with the range (-inf, inf) and then go along
# the program, splitting it into output ranges for every step.
# there will be many duplicates so store the segments in a counter dict.
intervals = Counter({(-inf, inf): 1})
for step in steps:
    new_intervals = Counter()
    lower, upper, fun = step
    for interval, copies in intervals.items():
        # there are four cases for how the input interval can overlap
        # the interval over which the step applies
        if interval[0] >= lower and interval[1] <= upper:
            # the interval is contained, apply to both ends
            s = sort((fun(interval[0]), fun(interval[1])))
            new_intervals.update({s: copies})
        elif interval[0] < lower and interval[1] >= lower:
            # the upper end of the interval overlaps
            s1 = sort((interval[0], lower - 1))
            s2 = sort((fun(lower), fun(interval[1])))
            new_intervals.update({s1: copies})
            new_intervals.update({s2: copies})
        elif interval[0] <= upper and interval[1] > upper:
            # the lower end of the interval overlaps
            s1 = sort((upper + 1, interval[1]))
            s2 = sort((fun(interval[0]), fun(upper)))
            new_intervals.update({s1: copies})
            new_intervals.update({s2: copies})
        else:
            # nothing overlaps, pass through
            s = sort((interval[0], interval[1]))
            new_intervals.update({s: copies})
    # sort the new intervals
    intervals = new_intervals

tot = 0
for i, n in intervals.items():
    if i[0] <= 2026 and i[1] >= 2026:
        tot += n

assert tot == 192020677947256
