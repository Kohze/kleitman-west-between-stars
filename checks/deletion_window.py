"""Exact integer comparisons for the deletion obstruction. No finite nesting assumed."""
from math import comb, lgamma
from pathlib import Path
import json


def step(a,g,d,k=None):
    b=4*a*a
    j=b-a
    i=j-g
    size=i+j-d
    J=max(j-d,(size+1)//2)
    I=size-J
    assert I<=i and J<=j and I<=J and b-J==a+min(d,(g+d)//2)
    k=b//2 if k is None else k
    # Floating point only locates a candidate bracket. Check both ends as integers.
    def logsize(u,v):
        return lgamma(u+v+1)-lgamma(u+1)-lgamma(v+1)
    target=logsize(b,k)
    lo,hi=k,J
    while hi>lo+1:
        mid=(lo+hi)//2
        if logsize(J,mid)<target:
            lo=mid
        else:
            hi=mid
    t=comb(b+k,b)
    assert comb(J+lo,J)<t<=comb(J+hi,J)
    N=comb(i+j,i)
    U=comb(I+J,I)
    s=U-t
    assert t<U<N and b*t<U
    gap=b*k-J*hi-2*(i*j-I*J)
    assert gap>0
    return dict(b=b,i=i,j=j,I=I,J=J,k=k,next_rank=hi,d=d,
                twice_gain_per_vertex_lower_bound=gap,
                log_ratio_floor=(N//(1+s)).bit_length()-1)


if __name__=="__main__":
    rows=[step(a,g,3*a//50) for a in (50,100,150,200) for g in (0,a)]
    print(rows)
    dest=Path(__file__).resolve().parents[1]/'evidence'/'deletion_window.json'
    dest.write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
