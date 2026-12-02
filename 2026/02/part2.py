pattern = "roygbv" * 2

with open("input.txt", "r") as fp:
    program = fp.readline().strip()
program = list(program)

new_program = []
current = "r"
dist_tot = 0
while len(program):
    for dist in range(6, 0, -1):
        target_ind = pattern.index(current) + dist
        target_char = pattern[target_ind]
        if target_char in program:
            current = target_char
            new_program.append(program.pop(program.index(target_char)))
            dist_tot += dist
            break

assert dist_tot == 5515
