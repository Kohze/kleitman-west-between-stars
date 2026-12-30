"""Direct cyclic cuts and the two placements of the same holes."""
from itertools import combinations
from math import comb
from pathlib import Path
import random,json
if not __debug__:
    raise SystemExit('Enable assertions.')


def pairs(F):
    return sum(len(X-Y)==1 for X,Y in combinations(F,2))


def cyclic(rng):
    tests=blocks=0
    for n in range(3,10):
        for r in range(1,n//2+1):
            words=list(map(frozenset,combinations(range(n),r)))
            for _ in range(12):
                ids=sorted(rng.sample(range(len(words)),rng.randint(1,min(30,len(words)))))
                X=[words[i] for i in ids]
                L=len(X)
                edges=[(i,j) for i in range(L) for j in range(i+1,L) if len(X[i]-X[j])==1]
                for t in range(1,L+1):
                    total=0
                    for start in range(L):
                        total+=sum((i-start)%L<t or (j-start)%L<t for i,j in edges)
                    assert total<=t*len(edges)+(n-r)*L*L
                    tests+=1
                    blocks+=L
    return tests,blocks


def placements(rng):
    tests=ties=0
    for b in range(2,7):
        words=list(map(frozenset,combinations(range(2*b),b)))
        A=[x for x in words if 0 not in x and 1 not in x]
        B=[x for x in words if 0 in x and 1 not in x]
        delta=len(B)-len(A)
        assert delta==comb(2*b-2,b-1)//b
        for s in range(delta+1):
            t=delta-s
            perm=rng.sample(B,len(B))
            X,Y=perm[:s],perm[:t]
            val1=pairs(A+X)
            val2=pairs(perm[t:])
            assert 2*(val1-val2)==(b-1)*(b-2)*(t-s)+2*(pairs(X)-pairs(Y))
            if s==t:
                assert val1==val2
                ties+=1
            tests+=1
    return tests,ties


if __name__=='__main__':
    rng=random.Random(30122026)
    tests,blocks=cyclic(rng)
    positions,ties=placements(rng)
    result=dict(cyclic=tests,blocks=blocks,placements=positions,midpoints=ties)
    print(result)
    (Path(__file__).resolve().parents[1]/'evidence'/'changeover.json').write_text(
        json.dumps(result,indent=2)+'\n',encoding='utf-8')
