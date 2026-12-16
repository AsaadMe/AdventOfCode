nodes = {}
lines = {}
with open("input.txt") as file:
    for line in file:
        node, l = line.split(" ", 1)
        lines[node] = l.strip()


def get_xy(node):
    if node not in nodes:
        match lines[node].split():
            case ["is", "at", xy]:
                nodes[node] = tuple(map(int, xy.split(",")))
            case ["is", delta, "from", p2]:
                p2 = get_xy(p2)
                dx, dy = map(int, delta.split(","))
                nodes[node] = (dx + p2[0], dy + p2[1])
            case ["is", "between", p2, "and", p3]:
                p2, p3 = get_xy(p2), get_xy(p3)

                x = (p2[0] + p3[0]) // 2
                y = (p2[1] + p3[1]) // 2
                nodes[node] = (x, y)

    return nodes[node]


print("Part1:", get_xy("SHOVEL"))
# print("Part2:", get_xy("X"))
