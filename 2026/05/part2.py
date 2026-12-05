from util import apply
import sys
sys.setrecursionlimit(10000)  # yes

with open("input.txt", "r") as fp:
    buttons = fp.readline().strip().split(" ")

visited = set()
def search(num):
    # recursively exhaust the possibilities, populating
    # the global set of numbers visited
    visited.add(num)
    for b in buttons:
        neighbor = apply(num, b)
        if neighbor < 10000 and neighbor not in visited:
            search(neighbor)

search(0)
assert sum(visited) == 40829482
