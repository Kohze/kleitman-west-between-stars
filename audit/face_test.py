"""Test both disjoint-face constructions, including zero-only prescriptions."""
from itertools import combinations
from math import comb
from collections import Counter
import json
from pathlib import Path
assert __debug__
counts=Counter()
for r in range(1,8):
    for b in range(r,9):
        n=b+r
        for R in range(1,r+1):
            for B in range(1,b+1):
                a=r-R
                z=b-B
                # One free coordinate is singled out immediately after fixed bits.
                fixed=set(range(a))
                free=range(a+z,n)
                N=comb(R+B,R)
                if a+z==0:
                    assert N==comb(n,r)
                    counts['whole_slice']+=1
                for bit in (1,0):
                    if (bit==1 and not a) or (bit==0 and not z):continue
                    target=0 if bit else a
                    other=(fixed-{target})|{a+z} if bit else fixed|{target}
                    rr,bb=(R,B-1) if bit else (R-1,B)
                    cnt=0
                    for y in combinations(range(a+z+1,n),rr):
                        x=other|set(y)
                        assert len(x)==r and int(target in x)!=bit and int(a+z in x)==bit
                        assert len(x&set(range(a+z+1,n)))==rr
                        cnt+=1
                    assert cnt==comb(rr+bb,rr)
                    assert cnt*(R+B)==N*(B if bit else R)
                    assert R*B-rr*bb==(R if bit else B)
                    counts['one_flip' if bit else 'zero_flip']+=1
                    if a==0:counts['zero_only']+=1
                    counts['checked_words']+=cnt
print(counts)
Path(__file__).with_name('face-test.json').write_text(json.dumps(counts,indent=2)+'\n')