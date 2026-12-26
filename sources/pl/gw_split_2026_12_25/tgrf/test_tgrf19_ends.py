"""Finite models for complements of balls and cubes in TGRF-19."""
from collections import deque
from itertools import product


def components(vertices, neighbors):
    left = set(vertices)
    result = []
    while left:
        u = left.pop()
        comp = {u}
        todo = deque([u])
        while todo:
            for v in neighbors(todo.popleft()):
                if v in left:
                    left.remove(v)
                    comp.add(v)
                    todo.append(v)
        result.append(comp)
    return result


def lattice_neighbors(x):
    for i in range(len(x)):
        for s in (-1, 1):
            yield x[:i] + (x[i] + s,) + x[i+1:]


def grid_models():
    checks = 0
    for d in range(1, 5):
        for r in range(4 if d < 4 else 2):
            for outer in range(r+1, r+4):
                nodes = [x for x in product(range(-outer, outer+1), repeat=d)
                         if max(map(abs, x)) > r]
                comps = components(nodes, lattice_neighbors)
                assert len(comps) == (2 if d == 1 else 1)
                # The outer boundary in any component is nonempty.
                assert all(any(max(map(abs, x)) == outer for x in c) for c in comps)
                checks += 1
    return checks


def tree_models():
    checks = 0
    # Root has 2m children, all subsequent vertices have 2m-1.
    # At finite depth, each component outside a ball is determined by
    # the prefix of length r+1. Stretch each edge into k edges.
    for m in range(1, 4):
        for depth in (3, 4):
            words = [()]
            for j in range(depth):
                words.extend(w+(i,) for w in list(words) if len(w) == j
                             for i in range(2*m if j == 0 else 2*m-1))
            for k in (1, 2, 4):
                adj = {w: set() for w in words}
                height = {w: k*len(w) for w in words}
                for w in words[1:]:
                    chain = [w[:-1]] + [('i', w, j) for j in range(1, k)] + [w]
                    for j, v in enumerate(chain[1:-1], 1):
                        adj[v] = set()
                        height[v] = k*(len(w)-1)+j
                    for a,b in zip(chain, chain[1:]):
                        adj[a].add(b)
                        adj[b].add(a)
                for r in range(k*depth):
                    comps = components([v for v in adj if height[v] > r], adj.__getitem__)
                    level = r//k+1
                    assert len(comps) == 2*m*(2*m-1)**(level-1)
                    for c in comps:
                        leaves = [v for v in c if v in words and len(v) == depth]
                        assert leaves
                        assert len({v[:level] for v in leaves}) == 1
                    checks += 1
    return checks


if __name__ == '__main__':
    a,b = grid_models(),tree_models()
    print(f'TGRF19: {a} lattice shells, {b} subdivided tree complements — PASS')
