from itertools import product

with open("input.txt") as file:
    insts = file.read().split()


def run(inp, cmd):
    nxt = ""
    match cmd:
        case "[bksp]":
            nxt = inp[:-1] if len(inp) > 1 else "0"
        case "[oct]":
            nxt = f"{int(inp):o}"
        case s if "*" in s:
            nxt = int(inp) * int(cmd[2:-1])
        case s if "/" in s:
            nxt = int(inp) // int(cmd[2:-1])
        case s if "->" in s:
            nxt = inp.replace(cmd[1], cmd[-2])
        case _:
            nxt = int(inp + cmd[1:-1])

    nxt = str(nxt)
    return nxt if len(nxt) <= 4 else inp


nums = set()
for n in range(1, 4):
    for combs in product(insts, repeat=n):
        nxt = "0"
        for cmd in combs:
            nxt = run(nxt, cmd)
        nums.add(nxt)

print("Part1:", sum(map(int, nums)))

nums = {"0"}
q = {"0"}

while q:
    new_q = set()

    for inp in q:
        for cmd in insts:
            nxt = run(inp, cmd)

            if nxt not in nums:
                nums.add(nxt)
                new_q.add(nxt)

    q = new_q

print("Part2:", sum(map(int, nums)))
