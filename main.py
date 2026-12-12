"""Minimum spanning tree total weight, optimised for speed.

Reads the only file in /input and writes the answer to /output.
Dense graphs use Prim's algorithm on an adjacency matrix; sparser
graphs use Kruskal over edges packed into single integers.
"""

import os

_TRANS = bytes.maketrans(b" \n", b",,")


class _Ctx:
    pass


def _parse(data):
    """Parse every integer in the input into a flat list.

    The input is plain decimal integers separated by single spaces and
    newlines, so rewriting the separators as commas yields a JSON array
    of numbers, which CPython's C scanner parses faster than int()
    applied token by token. Falls back to map(int, ...) if the C
    scanner is unavailable.
    """
    body = data[:-1] if data.endswith(b"\n") else data
    try:
        from _json import make_scanner
    except ImportError:
        return list(map(int, data.split()))
    ctx = _Ctx()
    ctx.object_hook = None
    ctx.object_pairs_hook = None
    ctx.parse_int = int
    ctx.parse_float = float
    ctx.parse_constant = None
    ctx.strict = True
    ctx.memo = {}
    scan = make_scanner(ctx)
    return scan((b"[" + body.translate(_TRANS) + b"]").decode(), 0)[0]


def _prim(it, n):
    inf = 1 << 62
    mat = [[inf] * n for _ in range(n)]
    for w, u, v in zip(it[4::3], it[2::3], it[3::3]):
        row = mat[u]
        if w < row[v]:
            row[v] = w
            mat[v][u] = w
    dist = mat[0][:]
    dist[0] = inf
    used = bytearray(n)
    used[0] = 1
    total = 0
    for _ in range(n - 1):
        best = min(dist)
        if best >= inf:
            return -1
        bj = dist.index(best)
        total += best
        used[bj] = 1
        row = mat[bj]
        dist = [inf if uj else (d if d < r else r)
                for d, r, uj in zip(dist, row, used)]
    return total


def _kruskal(it, n):
    s = n.bit_length()
    s2 = s + s
    mask = (1 << s) - 1
    edges = [(w << s2) | (u << s) | v
             for w, u, v in zip(it[4::3], it[2::3], it[3::3])]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> s) & mask
        v = e & mask
        if parent[u] == parent[v]:
            # Same parent (covers loops): already in one component,
            # so this edge can never join the tree.
            continue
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
            total += e >> s2
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    nl = data.find(b"\n")
    head = data[:nl].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        it = _parse(data)
        if n * n < m * 4:
            answer = _prim(it, n)
        else:
            answer = _kruskal(it, n)
    out = name.rsplit(".", 1)[0] + ".out"
    with open("/output/" + out, "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
