from collections import Counter

ways = "roygbv"

with open("input.txt") as file:
    program = file.read()


def get_distance(c, curpos):
    return (ways.index(c) - ways.index(curpos)) % len(ways)


def part1():
    total_distance = 0
    curpos = "r"
    for c in program:
        if c == curpos:
            total_distance += len(ways)
        else:
            total_distance += get_distance(c, curpos)

        curpos = c

    print("Part1:", total_distance)


def part2():
    total_distance = 0
    c = Counter(program)
    curpos = "r"
    while c:
        if curpos in c:
            total_distance += len(ways) * c.pop(curpos)
        else:
            mx = max(c.keys(), key=lambda a: get_distance(a, curpos))
            total_distance += get_distance(mx, curpos)
            c.subtract(mx)
            curpos = mx

    print("Part2:", total_distance)


part1()
part2()
