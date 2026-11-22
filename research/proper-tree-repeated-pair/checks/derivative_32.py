"""Exact finite coefficient certificate for the infinite H >= 7 family."""
from collections import defaultdict
from itertools import combinations, product

# Vertices: A0, A1, B0, B1, C, D, F, H. An affine pair means c + d*H.
W = ((2,0),(2,0),(3,0),(3,0),(4,0),(5,0),(6,0),(0,1))
FIXED = ((0,4),(1,4),(0,5),(2,6))
AB = list(product(range(2),range(2,4)))

def components(edges):
    C = [{i} for i in range(8)]
    for a,b in edges:
        x = next(c for c in C if a in c)
        y = next(c for c in C if b in c)
        if x is not y:
            x.update(y)
            C.remove(y)
    return C

E = [(*FIXED,(h,7),*p) for h in range(2,4) for p in combinations(AB,2)]
E = [e for e in E if len(components(e)) == 1]
assert [(e[4][0],e[5:]) for e in E] == [
    (h,p) for h in range(2,4) for p in
    (((0,2),(0,3)),((0,2),(1,3)),((0,3),(1,2)),((1,2),(1,3)))]

def form(p):
    return tuple(sorted(p))

def layer(e,j):
    C = defaultdict(lambda:[0,0])
    for edges in combinations(e,j):
        sets = components(edges)
        w = [(sum(W[i][0] for i in u),sum(W[i][1] for i in u)) for u in sets]
        for i,(c,d) in enumerate(w):
            if (c,d) == (2,0):
                continue # p1=0 eliminates this marked term
            k = form([*w[:i],(c-1,d),*w[i+1:]])
            C[k][0] += c - len(sets[i])
            C[k][1] += d
    return C

def special_values(s,t):
    # Each profile contains exactly one factor with slope 1. If its offset
    # differs from the target's, its only possible matching factor is constant.
    hs, = [c for c,d in s if d]
    ht, = [c for c,d in t if d]
    if hs == ht:
        return set()
    return {c-hs for c,d in t if d==0 and c-hs>=7}

def at(p,h):
    return tuple(sorted(c+d*h for c,d in p))

specs = [
    (2, form(((2,0),(2,0),(3,0),(3,0),(5,0),(9,1))),
     [3,3,3,3,0,0,0,0]),
    (2, form(((3,0),(4,0),(4,0),(6,0),(7,0),(0,1))),
     [0,3,3,6,0,3,3,6]),
    (3, form(((4,0),(4,0),(7,0),(9,0),(0,1))),
     [0,3,0,3,0,3,0,3]),
]
for j,target,generic in specs:
    exceptional = {7}
    for e,expected in zip(E,generic):
        L = layer(e,j)
        assert L[target] == [expected,0]
        for p in L:
            exceptional.update(special_values(p,target))
    for h in sorted(exceptional):
        observed = [sum(c+d*h for p,(c,d) in layer(e,j).items() if at(p,h)==at(target,h)) for e in E]
        assert observed == generic, (h,j,observed)
    print(j,target,'potential collision values',sorted(exceptional),'verified')

assert layer(E[5],2)==layer(E[6],2)
print("All H >= 7: witnesses isolate both trees among the eight candidates.")
