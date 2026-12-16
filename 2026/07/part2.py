import sympy

ats = []
froms = []
betweens = []
variables = set()

def parse_instructions(lines):
    global ats, froms, betweens, variables
    for line in lines:
        parts = line.split(" is ")
        place = parts[0]
        variables.add(place)
        ins_parts = parts[1].split(" ")
        if "at" in ins_parts:
            xy = ins_parts[1].split(",")
            x = int(xy[0])
            y = int(xy[1])
            ats += [(place, x, y)]
        elif "from" in ins_parts:
            relative_to = ins_parts[2]
            xy = ins_parts[0].split(",")
            xoff = int(xy[0])
            yoff = int(xy[1])
            froms += [(place, xoff, yoff, relative_to)]
            variables.add(relative_to)
        elif "between" in ins_parts:
            a = ins_parts[1]
            b = ins_parts[3]
            betweens += [(place, a, b)]
            variables.update([a, b])

def run(find):
    global variables

    with open("input.txt", "r") as inp:
        lines = [line.strip() for line in inp.readlines()]

    parse_instructions(lines)

    variables = list(variables)

    symbols = {
        v: sympy.Symbol(v, integer=True) for v in variables
    }

    eqs_x = []
    eqs_y = []

    for a, x, y in ats:
        eqs_x += [sympy.Eq(symbols[a], x)]
        eqs_y += [sympy.Eq(symbols[a], y)]

    for a, xoff, yoff, b in froms:
        eqs_x += [sympy.Eq(symbols[a], symbols[b] + xoff)]
        eqs_y += [sympy.Eq(symbols[a], symbols[b] + yoff)]

    for a, b, c in betweens:
        eqs_x += [sympy.Eq(2 * symbols[a], (symbols[b] + symbols[c]))]
        eqs_y += [sympy.Eq(2 * symbols[a], (symbols[b] + symbols[c]))]

    sol_x = sympy.linsolve(
        [eq.lhs - eq.rhs for eq in eqs_x],
        [symbols[v] for v in variables]
    )

    sol_y = sympy.linsolve(
        [eq.lhs - eq.rhs for eq in eqs_y],
        [symbols[v] for v in variables]
    )

    sol_x = next(iter(sol_x))
    sol_y = next(iter(sol_y))

    index = variables.index(find)
    return sol_x[index], sol_y[index]


if __name__ == "__main__":
    print(run("X"))
