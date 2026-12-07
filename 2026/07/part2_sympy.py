import sympy

# build up a two systems of equations, for x and y
xsys, ysys = [], []
syms = set()
with open("input.txt", "r") as fp:
    for line in fp:
        if "is at" in line:
            k = line.split(" ")[0]
            x, y = line.split("is at")[1].strip().split(",")
            s = sympy.Symbol(k)
            xsys.append(s - int(x))
            ysys.append(s - int(y))
            syms.add(s)
        elif "from" in line:
            # B is +17,-161 from A
            b = sympy.Symbol(line.split(" ")[0])
            a = sympy.Symbol(line.split(" ")[-1].strip())
            dx = int(line.split(",")[0].split(" ")[-1])
            dy = int(line.split(",")[1].split(" ")[0])
            xsys.append(a + dx - b)
            ysys.append(a + dy - b)
            syms.add(a)
            syms.add(b)
        elif "between" in line:
            # D is between E and B
            d = sympy.Symbol(line.split(" ")[0])
            e = sympy.Symbol(line.split("and")[0].strip().split(" ")[-1])
            b = sympy.Symbol(line.split("and")[1].strip())
            xsys.append(e + b - 2*d)
            ysys.append(e + b - 2*d)
            syms.add(d)
            syms.add(e)
            syms.add(b)

x = sympy.solve(xsys, syms, dict=True)
y = sympy.solve(ysys, syms, dict=True)

x = x[0][sympy.Symbol("X")]
y = y[0][sympy.Symbol("X")]

assert (x, y) == (13630, 11827)
