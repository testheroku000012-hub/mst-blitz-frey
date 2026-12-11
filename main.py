import os

def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    head, _, _ = data.partition(b"\n")
    hn = head.split()
    n = int(hn[0])
    m = int(hn[1]) if len(hn) > 1 else 0
    ans = -1
    if n == 1:
        ans = 0
    elif m >= n - 1:
        nums = list(map(int, data.split()))
        edges = [(w << 32) | (u << 16) | v
                 for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3]) if u != v]
        del nums, data
        if m > 8 * n:
            from heapq import heapify, heappop
            heapify(edges)
            get = lambda: heappop(edges)
        else:
            edges.sort()
            it = iter(edges)
            get = lambda: next(it)
        parent = list(range(n))
        size = [1] * n
        need = n - 1
        total = 0
        taken = 0
        while taken < need:
            try:
                e = get()
            except Exception:
                break
            u = (e >> 16) & 65535
            v = e & 65535
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += e >> 32
                taken += 1
        if taken == need:
            ans = total
    out = "/output/" + (name[:-3] + ".out" if name.endswith(".in") else name + ".out")
    with open(out, "w") as f:
        f.write(str(ans))

main()
