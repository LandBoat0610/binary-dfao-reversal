#!/usr/bin/env python3
"""Exhaustive small orbit maxima; not needed for the proof."""
from itertools import product, combinations_with_replacement
from math import factorial, lcm

def partitions(n,k):
    # All integer partitions of n into k positive parts in nondecreasing order.
    def rec(left, r, low):
        if r == 0:
            if left == 0: yield ()
            return
        for s in range(low,left//r+1):
            for tail in rec(left-s,r-1,s): yield (s,)+tail
    yield from rec(n,k,1)

def landau(k):
    return max(lcm(*p) for r in range(1,k+1) for p in partitions(k,r))

def experiment(n,k):
    maps=list(product(range(n),repeat=n))
    colors=list(product(range(k),repeat=n))
    ids={c:i for i,c in enumerate(colors)}
    actions=[[ids[tuple(c[j] for j in t)] for c in colors] for t in maps]
    bound=k**n-factorial(k)+landau(k)
    maximum=0; count=0
    for sizes in partitions(n,k):
        tau=tuple(i for i,s in enumerate(sizes) for _ in range(s))
        start=ids[tau]
        for a,b in combinations_with_replacement(actions,2):
            # Reachability in the reversed output-map automaton.
            seen={start}; stack=[start]
            while stack:
                x=stack.pop()
                for y in (a[x],b[x]):
                    if y not in seen: seen.add(y); stack.append(y)
            assert len(seen)<=bound
            maximum=max(maximum,len(seen)); count+=1
    return count,maximum,bound

if __name__=='__main__':
    for n,k in ((3,3),(4,3),(4,4)):
        count, maximum,bound=experiment(n,k)
        print(f'n={n}, k={k}, cases={count}, maximum={maximum}, bound={bound}',flush=True)
