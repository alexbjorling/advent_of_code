from util import apply

with open("input.txt", "r") as fp:
    buttons = fp.readline().strip().split(" ")

# the places we've been and the front of numbers to go next
visited = set()
front = set((0,))

# loop until we've nowhere more to go
while len(front):
    new_front = set()
    for num in front:
        visited.add(num)
        for b in buttons:
            neighbor = apply(num, b)
            if neighbor < 10000 and neighbor not in visited:
                new_front.add(neighbor)
    front = new_front

assert sum(visited) == 40829482
