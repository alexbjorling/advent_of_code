acc = 2026
with open("input.txt", "r") as fp:
    for line in fp:
        suffix = " else acc" if "if" in line else ""
        exec(line.strip() + suffix)

assert acc == 2202994580
