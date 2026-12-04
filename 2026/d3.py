trees = set()
trees_size = [0, 0]

with open("input.txt") as file:
    for i, line in enumerate(file):
        line = line.strip()
        for j, c in enumerate(line):
            if c == "#":
                trees.add((i, j))
        trees_size[1] = j + 1
    trees_size[0] = i + 1


def find_squares(trees, trees_size):
    assert trees_size[0] == trees_size[1]
    size = trees_size[0]

    count1 = 0
    count2 = 0

    for n in range(1, size):
        sq = [(0, 0), (0, n), (n, 0), (n, n)]

        for chngi in range(size - n):
            for chngj in range(size - n):
                sq_chng = [(x + chngi, y + chngj) for x, y in sq]
                if set(sq_chng) <= trees:
                    count1 += 1

                rotations = [(0, 1), (1, 0), (-1, 0), (0, -1)]
                for _ in range(n - 1):
                    sq_chng = [(x + dx, y + dy) for (x, y), (dx, dy) in zip(sq_chng, rotations)]
                    if set(sq_chng) <= trees:
                        count2 += 1

    print("Part1:", count1)
    print("Part2:", count1 + count2)


find_squares(trees, trees_size)
