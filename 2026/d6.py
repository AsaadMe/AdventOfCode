from collections import defaultdict, deque

graph = defaultdict(list)

for line in open("input.txt"):
    a, blist = line.strip().split("-")
    b = blist.split(",")
    graph[a].extend(b)
    for v in b:
        graph[v].append(a)


def bfs(g, node):
    q = deque([node])
    visited = {node}
    dists = {node: 0 for node in g if node}
    while q:
        cur_node = q.popleft()
        for nd in g[cur_node]:
            if nd not in visited:
                visited.add(nd)
                dists[nd] = dists[cur_node] + 1
                q.append(nd)

    return dists


def find_corners(g):
    return [node for node in g if len(g[node]) == 2]


bfss = []
for node in find_corners(graph):
    bfss.append(bfs(graph, node))

dists_to_corners = defaultdict(list)
for corner_bfs in bfss:
    for id, dist in corner_bfs.items():
        dists_to_corners[id].append(dist)


print("Part 1:", next(id for id, dists in dists_to_corners.items() if len(set(dists)) == 1))


corners = find_corners(graph)
c0 = corners[0]
d0 = bfs(graph, c0)
N_minus_1 = max(d0.values()) // 2  # Side length - 1

c1 = next(c for c in corners if d0[c] == N_minus_1)
d1 = bfs(graph, c1)

grid_pos = {}
for node in graph:
    r = (d0[node] + d1[node] - N_minus_1) // 2
    c = (d0[node] - d1[node] + N_minus_1) // 2
    grid_pos[node] = (r, c)

transforms = [
    lambda a, b: (a, b),
    lambda a, b: (a, -b),
    lambda a, b: (-a, b),
    lambda a, b: (-a, -b),
    lambda a, b: (b, a),
    lambda a, b: (b, -a),
    lambda a, b: (-b, a),
    lambda a, b: (-b, -a),
]

anchors = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}

for T in transforms:
    u1, v1 = T(*grid_pos["1"])
    dx = anchors["1"][0] - u1
    dy = anchors["1"][1] - v1

    if all((T(*grid_pos[k])[0] + dx, T(*grid_pos[k])[1] + dy) == target for k, target in anchors.items()):
        u_target, v_target = T(*grid_pos["2026"])
        print(f"Part 2: {u_target + dx},{v_target + dy}")
        break
