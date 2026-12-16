import os
from _heapq import heapify, heappop, heappush

INF = 1 << 62


def solve(data):
    """Multi-source Dijkstra over every map in one test file.

    Roads are packed into single ints, (weight << 13) | target, since a
    target node is below 8192. Heap entries pack the same way,
    (distance << 13) | node, so the C heap compares plain ints.
    Importing _heapq directly avoids compiling the heapq Python module
    on every run.
    """
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    push = heappush
    pop = heappop
    pos = 1
    out = []
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        end = pos + 3 * m
        adj = [[] for _ in range(n)]
        for u, v, w in zip(nums[pos:end:3], nums[pos + 1:end:3],
                           nums[pos + 2:end:3]):
            adj[u].append((w << 13) | v)
        pos = end
        dist = [INF] * n
        for h in hubs:
            dist[h] = 0
        heap = hubs[:]
        heapify(heap)
        count = 0
        total = 0
        while heap:
            key = pop(heap)
            u = key & 8191
            d = key >> 13
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            for e in adj[u]:
                v = e & 8191
                nd = d + (e >> 13)
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(f"{in_dir}/{name}", "rb") as f:
        data = f.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(f"{out_dir}/{out_name}", "w") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
