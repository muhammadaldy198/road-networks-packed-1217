import os
from heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    pos = 1
    out = []
    push = heappush
    pop = heappop
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        it = iter(nums[pos:end])
        pos = end
        for u, v, w in zip(it, it, it):
            adj[u].append((v << 20) | w)
        dist = [-1] * n
        heap = []
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                push(heap, h)
        count = 0
        total = 0
        while heap:
            packed = pop(heap)
            u = packed & 8191
            d = packed >> 13
            if d != dist[u]:
                continue
            count += 1
            total += d
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                dv = dist[v]
                if dv < 0 or nd < dv:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name.rsplit(".", 1)[0] + ".out", "w") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
