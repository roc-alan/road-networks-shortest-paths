"""32 Road Networks: fastest Python shortest paths.

Input: T maps. Each map is 'N M S', a line of S hub indices, then M
directed roads 'u v w' with non-negative weights. For each map print
the number of nodes reachable from the nearest hub and the sum of
their shortest distances.

Multi-source Dijkstra per map over a flat adjacency list built from
the integer stream; parsing uses map(int, split), the fastest
portable option, and distances live in a plain list with a large
sentinel so the inner loop stays branch-light. Zero-weight roads
and duplicate hubs are handled naturally by the relaxation check.
"""

import sys
from heapq import heappop, heappush
from os import environ, listdir, makedirs

INF = 1 << 62


def solve_batch(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        while pos < end:
            u, v, w = nums[pos], nums[pos + 1], nums[pos + 2]
            adj[u].append((v, w))
            pos += 3
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heap.append((0, h))
        heap.sort()
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        reachable = 0
        total = 0
        for d in dist:
            if d != INF:
                reachable += 1
                total += d
        out.append(f"{reachable} {total}")
    return "\n".join(out) + "\n"


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [name for name in listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        makedirs(out_dir, exist_ok=True)
        for name in sorted(names):
            with open(in_dir + "/" + name, "rb") as f:
                data = f.read()
            with open(out_dir + "/" + name[:-3] + ".out", "w") as f:
                f.write(solve_batch(data))
    else:
        sys.stdout.write(solve_batch(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
