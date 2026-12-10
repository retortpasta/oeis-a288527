"""Finite transfer proof and independent path enumeration for OEIS A288527."""
from collections import Counter
from itertools import product

EMPTY = ()
DONE = ((-1,),)


def canonical(groups):
    def form(f):
        return tuple(sorted(tuple(sorted(map(f, g))) for g in groups))
    return min(form(lambda i: i), form(lambda i: 2-i))


def successors(state):
    if state == DONE:
        yield DONE
        return
    for up, down, t, m, b in product(range(2), repeat=5):
        coming = {row for group in state for row in group}
        out = {row for row, flag in enumerate((t, m, b)) if flag}
        degrees = [(r in coming)+(r in out)+extra
                   for r, extra in enumerate((up, up+down, down))]
        if max(degrees) > 2:
            continue
        parts = [{r} for r, deg in enumerate(degrees) if deg]
        if not parts:
            yield EMPTY
            continue
        joins = [g for g in state if len(g) == 2]
        if up:
            joins.append((0, 1))
        if down:
            joins.append((1, 2))
        for x, y in joins:
            px = next(p for p in parts if x in p)
            py = next(p for p in parts if y in p)
            if px == py:
                break  # cycle
            parts.remove(py)
            px.update(py)
        else:
            if not out and len(parts) == 1:
                yield DONE
            elif all(p & out for p in parts):
                groups = [p & out for p in parts]
                if sum(len(g) == 1 for g in groups) <= 2:
                    yield canonical(groups)


def matrix():
    states = [EMPTY, DONE]
    rows = []
    for s in states:
        nxt = Counter(successors(s))
        states.extend(sorted(set(nxt).difference(states)))
        rows.append(nxt)
    return states, [[row[s] for s in states] for row in rows]


def brute(n):
    """Count directed simple paths by extending at the tip. Then halve."""
    v = set(product(range(3), range(n)))
    adj = {(i, j): v & {(i-1, j), (i+1, j), (i, j-1), (i, j+1)}
           for i, j in v}
    def visit(x, seen):
        return sum(1 + visit(y, seen | {y}) for y in adj[x] - seen)
    d = sum(visit(x, {x}) for x in v)
    assert d % 2 == 0
    return d//2


def matvec(M, v):
    return [sum(x*y for x, y in zip(row, v)) for row in M]


def multiply(a, b):
    result = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def remainder(p, q):
    r = p[:]
    assert q[-1] == -1
    while len(r) >= len(q):
        t = r[-1]
        for i, c in enumerate(reversed(q)):
            r[-1-i] += t*c
        assert r.pop() == 0
    return r


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Please run without -O")
    states, T = matrix()
    assert len(states) == 10
    for s, row in zip(states, T):
        print(str(s).ljust(20), *row)
    f, g, h = [1, -1], [1, -2, -1], [1, -3, -1]
    Q = [1]
    for d in (f, f, f, g, g, h):
        Q = multiply(Q, d)
    assert Q == [1, -10, 37, -59, 27, 25, -21, -5, 4, 1]
    v = [0]*len(states)
    P = []
    for c in Q:
        v = matvec(T, v)
        v[1] += c
        P.append(v[0])
    assert not any(v)  # formal polynomial solution exact in all ten rows
    assert P.pop() == 0
    assert P == [0, 3, 19, -57, 34, 43, -7, -13, -2]
    assert [remainder(P, d) for d in (f, g, h)] == [
        [20], [156, -372], [650, -2142]]
    ways = [int(s == DONE) for s in states]
    for n in range(6):
        assert ways[0] == brute(n)
        ways = matvec(T, ways)
    print("A288527 verified: polynomial identity, reduced order 9, DFS n=0..5.")
