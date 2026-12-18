import math

with open("input.txt") as inp:
    seed, start, pass_lenght = [l.split(":")[1].strip() for l in inp]
    seed_length = len(seed)
    start1 = int(start)
    start2 = int(start) + 100000000000000
    pass_lenght = int(pass_lenght)

cont = seed
for i in range(start1):
    cont += cont[i : i + i + 1][::-1]

print("Part1:", cont[start1 - 1 : start1 + pass_lenght - 1])


def find_step(pos):
    if pos <= seed_length:
        return 0

    delta = pos - seed_length
    root = math.isqrt(1 + 8 * delta)
    n = (root - 1) // 2
    if n * (n + 1) // 2 < delta:
        n += 1
    return n


def trace_to_seed_ind(pos):

    if pos <= seed_length:
        return pos - 1

    step = find_step(pos)
    start_pos = pos - 1
    prev_step = find_step(start_pos)
    while prev_step == step:
        prev_step = find_step(start_pos - 1)
        start_pos -= 1

    return trace_to_seed_ind(step - (pos - start_pos) + step)


ans2 = ""
for i in range(pass_lenght):
    ans2 += seed[trace_to_seed_ind(start2 + i)]
print("Part2:", ans2)
