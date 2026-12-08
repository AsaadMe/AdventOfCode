def get_min_inst(s: list[str]):
    for n in range(1, len(s) + 1):
        buckets = [list(s[i::n]) for i in range(n)]
        if all(len({c for c in bucket if c != "?"}) <= 1 for bucket in buckets):
            return n


ans1 = 0
with open("input.txt") as file:
    inp = file.read()
    for line in inp.splitlines():
        line = line.strip()
        ans1 += get_min_inst(list(line))

    ans2 = get_min_inst(list(inp.replace("\n", "")))

print("Part1:", ans1)
print("Part2:", ans2)
