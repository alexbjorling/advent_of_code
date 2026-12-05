import re

def apply(num: int, p: str):
    # Today I learned about the walrus operator, which
    # assigns and checks in one
    if m := re.match(r"\[(\d)\]", p):
        # append
        num = int(str(num) + m.groups()[0])
    elif m := re.match(r"\[\*(\d)\]", p):
        # multiply
        num = num * int(m.groups()[0])
    elif m := re.match(r"\[\/(\d)\]", p):
        # divide
        num = num // int(m.groups()[0])
    elif m := re.match(r"\[(\d)->(\d)\]", p):
        # replace
        c1, c2 = m.groups()
        num = int(str(num).replace(c1, c2))
    elif p == "[oct]":
        # octal
        num = int(oct(num)[2:])
    elif p == "[bksp]":
        # backspace
        c = str(num)[:-1]
        num = int(c) if len(c) else 0
    return num
