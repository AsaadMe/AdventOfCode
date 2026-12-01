from math import prod

inp = {}
with open("input.txt") as file:
    for line in file:
        n = int(line)
        inp[n] = inp.get(n, 0) + 1

print("Part1: ", prod(sorted(inp, key=inp.get, reverse=True)[:3]))
print("Part2: ", prod(sorted(inp, key=inp.get)[:3]))
