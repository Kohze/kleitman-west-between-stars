from math import log,log1p,comb
from itertools import combinations
def h(q):
    return -q*log(q)-(1-q)*log(1-q) if 0<q<1 else 0
def F(x):
    return (1+x)*log1p(x)-x*log(x) if x else 0
def enumerate_ideals(n,r):
    X=list(combinations(range(n),r))
    N=len(X)
    ix={x:i for i,x in enumerate(X)}
    masks=[1]
    pred=[]
    for i,x in enumerate(X):
        a=set(x)
        p=sum(1<<ix[tuple(sorted(a-{s}|{t}))] for s in x for t in range(s) if t not in a)
        pred.append(p)
        if i:masks.extend([z+(1<<i) for z in masks if z&p==p])
    bits=[sum(1<<i for i,x in enumerate(X) if j in x) for j in range(n)]
    def edges(z):
        return sum((p&z).bit_count() for i,p in enumerate(pred) if z>>i&1)
    return X,masks,bits,edges
def audit(n,r):
    b=n-r
    X,masks,bits,edges=enumerate_ideals(n,r)
    N=len(X)
    selected=range(n)
    branches=[(bits[i]&~bits[j],r-1,b-1,r*b) for i in selected for j in selected if i!=j] if r==b else [(w,u,v,n) for c in bits for w,u,v in [(c,r-1,b),(~c,r,b-1)]]
    calc={}
    def slack(z,rr,bb):
        key=z,rr,bb
        if key in calc:return calc[key]
        m=z.bit_count()
        H=sum(h((z&c).bit_count()/m) for c in bits)
        v=2*edges(z)/(m*rr*bb)
        S=H-bb*F(rr*v/bb)
        Gamma=F(rr/bb)-F(rr*v/bb)
        K=log(comb(rr+bb,rr)/m)
        assert S>=-2e-12 and bb*Gamma-K>=-2e-12
        calc[key]=v,S,Gamma,K
        return calc[key]
    low=float("inf")
    parent=child=interior=cuts=0
    best=[0]*(N+1)
    for z in masks:
        m=z.bit_count()
        v,S,G,K=slack(z,r,b)
        best[m]=max(best[m],edges(z))
        parent+=1
        J=GS=V=Sp=0
        for c,R,B,f in branches:
            zz=z&c
            if not zz:continue
            u,s,g,k=slack(zz,R,B)
            p=zz.bit_count()/(m*f)
            J+=p*(K-k)
            GS+=p*g
            Sp+=p*s
            V+=p*u
            child+=1
        assert abs(v-V)<1e-11
        if r==b:
            assert 2*J<=G+GS-S/b-Sp/(b-1)+1e-10
        else:
            assert abs(J-(b*G-S)/n)<1e-10
        if min((z&~bits[0]).bit_count(),(z&bits[-1]).bit_count())*8>=m and v<1:
            low=min(low,S/(r*(1-v)))
            interior+=1
        for L in range(1,n//2+1):
            hist=[0]*(L+1)
            mask=0
            rows=[0]*(L+1)
            for i,x in enumerate(X):
                if z>>i&1:
                    a=L-sum(t<L for t in x)
                    rows[a]|=1<<i
                    hist[a]+=1
            for j in range(1,L+1):
                mask|=rows[j-1]
                cross=edges(z)-edges(mask)-edges(z^mask)
                assert 0<=cross<=n*j*hist[j]
                cuts+=1
    print(n,r,parent,child,interior,round(low,7),cuts,flush=True)
    return parent,child,interior,cuts
rows=[audit(n,r) for n in range(4,9) for r in range(2,n//2+1)]
print(list(map(sum,zip(*rows))))

from math import comb, log, log2, sqrt
from fractions import Fraction
def tak_num(i,N):
    x=i
    s=0
    while N>=2:
        x%=N
        s+=min(x,N-x)
        N//=2
    return s
N=1024
T=[tak_num(i,N) for i in range(N+1)]
assert max(T)*3<=2*N
cases=tight=0
for i in range(1,N):
    for j in range(1,N-i+1):
        gap=T[i]+T[j]-T[i+j]-2*min(i,j)
        assert gap>=0
        cases+=1
        tight+=gap==0
print("dyadic",cases,tight)
count=0
for b in range(2,33):
    for k in range(1,b+1):
        prod=Fraction(1)
        for l in range(0,b-k+1):
            R,B=k+l,b-l
            if l:prod*=Fraction(b-l+1,k+l)
            assert prod*comb(k+b,b)==comb(R+B,R)
            assert R*B==k*b+l*(b-R)
            x=log(float(prod))
            assert l*(b-R)/b-1e-12<=x<=l*(b-R)/(k+1)+1e-12
            count+=1
print("transport",count)
def tak(x):
    s=0
    for i in range(54):
        s+=abs(x-round(x))*2**(-i)
        x=2*x%1
    return s
def f(t):
    x=2**(-(t%1))
    return tak(x)/x-t%1
print("middle",f(.5),.5*(1-log(2)),f(.5)-.5*(1-log(2)))
def finite(b):
    g=round(sqrt(2*b*log(2)))
    k=b-g
    l=g//2
    R,B=k-1+l,b-l
    # compare the mixed face with M_b(k-1/2)
    ln= sum(log(1+(b-R)/(k-1+i)) for i in range(1,l+1))
    gap=sum(log(1+.5/(k-1+i)) for i in range(1,b+1))
    t=l*(b-R)/b
    return b,g,l,ln-gap,.5-t
for b in (100,1000,10000,100000,1000000):
    print("mixed",finite(b))

from fractions import Fraction as Q
def log_bounds(u):
    # 1 <= u <= 2, expand log(u)=2 atanh(z)
    assert 1<=u<=2
    z=(u-1)/(u+1)
    z2=z*z
    t=z
    a=Q(0)
    for j in range(24):
        a+=2*t/(2*j+1)
        t*=z2
    return a,a+2*t/(49*(1-z2))
def td(x):
    s=Q(0)
    u=Q(1)
    while x%1:
        s+=u*abs(x-round(x))
        x*=2
        u/=2
    return s
lo,hi=Q(1,2),Q(1)
pos=neg=0
for i in range(48):
    x=(lo+hi)/2
    a,b=log_bounds(2*x)
    t=td(x)
    if t>x*(1-a):
        lo=x
        pos+=1
    elif t<x*(1-b):
        hi=x
        neg+=1
    else: raise AssertionError('unresolved sign')
print(lo,hi,pos,neg)
a,b=log_bounds(2*lo)[0],log_bounds(2*hi)[1]
print(float(a),float(b))
assert Q('0.5579781743460')<a<b<Q('0.5579781743461')
assert Q('0.8735682607470')<lo<hi<Q('0.8735682607472')
