import os, sys
from heapq import heappush, heappop

# Exact multi-query shortest paths on a directed graph with non-negative
# integer weights (0..10^12, zero allowed). One Dijkstra (binary heap) per
# distinct query source, stopped the moment every target of that source is
# settled; answers are grouped per (source, target) so repeated queries are
# free. Distances stay exact Python ints (they can exceed 2^53).
# Unreachable -> -1; s == t -> 0.
INF = 1 << 62


def solve(data):
    d = list(map(int, data.split()))
    n, m, q = d[0], d[1], d[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        adj[d[i]].append((d[i + 1], d[i + 2]))
        i += 3
    ans = ['-1'] * q
    by_src = {}
    for k in range(q):
        s = d[i]
        t = d[i + 1]
        i += 2
        if s == t:
            ans[k] = '0'
        else:
            g = by_src.get(s)
            if g is None:
                by_src[s] = g = {}
            lst = g.get(t)
            if lst is None:
                g[t] = [k]
            else:
                lst.append(k)
    if by_src:
        dist = [INF] * n
        push = heappush
        pop = heappop
        for s, g in by_src.items():
            targets = set(g)
            rem = len(targets)
            touched = [s]
            dist[s] = 0
            h = [(0, s)]
            got = {}
            while h:
                du, u = pop(h)
                if du != dist[u]:
                    continue
                if u in targets:
                    got[u] = du
                    rem -= 1
                    if not rem:
                        break
                for v, w in adj[u]:
                    nd = du + w
                    if nd < dist[v]:
                        if dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        push(h, (nd, v))
            for u in touched:
                dist[u] = INF
            for t, ks in g.items():
                v = got.get(t)
                if v is not None:
                    sv = str(v)
                    for k in ks:
                        ans[k] = sv
    return ans


def main():
    d = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    v = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    try:
        names = [x for x in os.listdir(d) if x.endswith('.in')]
    except OSError:
        names = []
    if names:
        n = sorted(names)[0]
        o = solve(open(os.path.join(d, n), 'rb').read())
        os.makedirs(v, exist_ok=True)
        open(os.path.join(v, n[:-3] + '.out'), 'w').write('\n'.join(o) + '\n')
    else:
        sys.stdout.write('\n'.join(solve(sys.stdin.buffer.read())) + '\n')


if __name__ == '__main__':
    main()
