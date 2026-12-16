
def parse_instructions(lines):
    with open("graph.dot", "w") as f:
        f.write("graph {\n")
        f.write("    rankdir=LR;\n")
        f.write("    X [color=red];\n")
        f.write("    SHOVEL [color=blue];\n")
        for line in lines:
            parts = line.split(" is ")
            place = parts[0]
            ins_parts = parts[1].split(" ")
            if "at" in ins_parts:
                f.write(f"    {place} [shape=diamond];\n")
            elif "from" in ins_parts:
                relative_to = ins_parts[2]
                f.write(f"    {place} -- {relative_to} [color=orange];\n")
            elif "between" in ins_parts:
                a = ins_parts[1]
                b = ins_parts[3]
                f.write(f"    {place} -- {a} [color=green];\n")
                f.write(f"    {place} -- {b} [color=green];\n")
                f.write(f"    {a} -- {b} [color=green];\n")
                f.write(f"    {place} [shape=square];\n")
        f.write("}")

def run():

    with open("input.txt", "r") as inp:
        lines = [line.strip() for line in inp.readlines()]

    parse_instructions(lines)

if __name__ == "__main__":
    run()