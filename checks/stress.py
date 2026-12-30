"""Tests of the derivation. Standard library only. Run with python -B stress.py.
Small abstract arrays test the polynomial lemma, not the existence of small
Collatz counterexamples. All computations here use exact integers.
"""
from itertools import product
from math import gcd,comb
from collections import Counter
from functools import cache
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from certificate import m,W,G,group,pack

def primitive(s):
    return s not in (s+s)[1:-1] if isinstance(s,(str,bytes)) else all(
        s[k:]+s[:k]!=s for k in range(1,len(s)) if len(s)%k==0)

def cyclic(s):
    return min(s[k:]+s[:k] for k in range(len(s)))

def pairs():
    # No denominator shortcut on the left: take every rotation numerator
    # directly from the definition, including the empty test and all n shifts.
    total=pr=shifts=0
    for h in range(1,13):
        A=4**h+3**h
        for e in product((-1,1),repeat=h):
            full=e+tuple(-x for x in e)
            s=tuple(t for x in full for t in ((1,0) if x>0 else (0,1)))
            n=len(s)
            D=2**n-3**sum(s)
            z=s+s
            f=[]
            for i in range(n):
                a=0
                for k in range(n):
                    if z[k+i]: a=3*a+(1<<k)
                f.append(a)
            Q=D//gcd(D,f[0])
            T=sum(f)
            tags=[sum(f[i] for i in range(n) if z[i+t]) for t in range(n)]
            R=D//gcd(D,T,*tags)
            F=sum(x*4**j*3**(h-1-j) for j,x in enumerate(e))
            B=sum(x*3**j*4**(h-1-j) for j,x in enumerate(e))
            assert Q==A//gcd(A,F)>1 and R==D//gcd(D,T)==A//gcd(A,F*B)
            assert primitive(full)==primitive(s)
            pr+=primitive(s)
            total+=1
            shifts+=n
    print("literal paired words / primitive / single shifts",total,pr,shifts)

def poly(v,x,mod):
    out=0
    for a in reversed(v):out=(out*x+a)%mod
    return out

def unitmod(width,size):
    t=4**(width*size)+3**(width*size)
    x=-pow(4*pow(3,-1,t),width,t)%t
    return t,x,pow(x,-1,t)

def evaluate(width,fg,bg,fw,bw,gate):
    # Coefficients of both long polynomials are formed entry by entry.
    r,N=len(fg),len(gate)
    L,x,y=unitmod(width,r*N)
    a=[fg[i%r]+fw[i%r]*gate[i%N] for i in range(r*N)]
    b=[bg[i%r]+bw[i%r]*gate[i%N] for i in range(r*N)]
    u=poly(a,x,L)*poly(b,y,L)%L
    l,x0,y0=unitmod(width,r)
    assert L%l==0
    alpha=poly(fg,x0,l)*poly(bg,y0,l)
    beta=poly(fg,x0,l)*poly(bw,y0,l)+poly(fw,x0,l)*poly(bg,y0,l)
    v=(N*alpha+sum(gate)*beta)%l
    lift=(L//l)*pow(3,-width*r*(N-1),L)
    return (u==lift*v%L and L//gcd(L,u)==l//gcd(l,v)),L//gcd(L,u)

def short():
    ok=viol_badgrid=viol_badzero=full=0
    examples={}
    # For r=15 one vector is row+column and the other a tensor of two
    # zero-sum vectors. The small prime examples have a constant factor.
    for r in [3,5,15]:
        fg=[2*i*i+1 for i in range(r)]
        bg=[1-3*i for i in range(r)]
        if r==15:
            fw=[(i%3)**2 - (i%5) for i in range(r)]
            bw=[(i%3-1)*(i%5-2) for i in range(r)]
        else:
            fw=[2]*r
            bw=[2*i-r+1 for i in range(r)]
        assert all(not sum(fw[(i+s)%r]*bw[i] for i in range(r)) for s in range(r))
        for width in [1,3,7]:
            for N in [1,3,5,7,9]:
                by_count={}
                for gate in product([-1,1],repeat=N):
                    good,T=evaluate(width,fg,bg,fw,bw,gate)
                    if gcd(r,N)==1:
                        assert good
                        assert by_count.setdefault(sum(gate),T)==T
                        ok+=1
                        full+=T==1
                        fails=not evaluate(width,fg,bg,fw,[bw[0]+1]+bw[1:],gate)[0]
                        if fails:
                            examples.setdefault("nonorthogonal",(r,width,gate))
                            viol_badzero+=1
                    elif not good:
                        viol_badgrid+=1
                        examples.setdefault("noncoprime",(r,width,gate))
    assert viol_badzero and viol_badgrid
    print("short arrays / reduced denominator one",ok,full)
    print("broken coprimality / orthogonality, failures",viol_badgrid,viol_badzero)
    print(examples)

def large_residues():
    # Independent finite projections of the actual nine cells. Never expand
    # the full witness. Select small gate lengths, not necessarily multiples
    # of d0. Sample divisors of 4^(7mN)+3^(7mN) with x not always 1.
    cases=0
    data=[pack(table,order) for table in (G,W) for order in (True,False)]
    gindex=bytes(map(group,range(m)))
    assert 7*m==2083725
    for N in [11,13]:
        gate=[1 if (i*i+3*i+5)%N<N//2 else -1 for i in range(N)]
        for j in [3,7,15,49,3*N]:
            mod,x,y=unitmod(7,j)
            assert pow(x,m*N,mod)==1
            # Compute the long evaluations as sums over table slots grouped
            # by both the gate phase and the order of x.
            stride=j*N
            count=Counter((c,i%stride) for i,c in enumerate(gindex))
            xx=[pow(x,t,mod) for t in range(j)]
            yy=[pow(y,t,mod) for t in range(j)]
            fg,bg,fw,bw=data
            sf=sb=F=H=U=V=0
            for (c,t),n in count.items():
                F+=n*fg[c]*xx[t%j]; H+=n*bg[c]*yy[t%j]
                U+=n*fw[c]*xx[t%j]; V+=n*bw[c]*yy[t%j]
                for k in range(N):
                    pos=t+k*m
                    sign=gate[pos%N]
                    sf+=n*(fg[c]+sign*fw[c])*xx[pos%j]
                    sb+=n*(bg[c]+sign*bw[c])*yy[pos%j]
            lift=sum(pow(x,m*k,mod) for k in range(N))
            assert (sf*sb-lift*(N*F*H+sum(gate)*(F*V+U*H)))%mod==0
            cases+=1
    print("actual table / reduced-modulus projections",cases)

def enc(gate,template):
    N=len(gate)
    r=len(template)
    w=[]
    for i in range(2*r*N):
        for a in template[i%r]:
            sign=(-1)**i*(gate[i%N] if a==0 else a)
            w.extend((1,0) if sign==1 else (0,1))
    return bytes(w)

@cache
def classes(N,k):
    # Recursion by least period, independent of direct enumeration.
    return (comb(N,k)-sum(d*classes(d,k*d//N) for d in range(1,N)
                       if N%d==0 and k*d%N==0))//N

def necklaces():
    ct=distinct=negative=0
    # A width-three mock table. Its zero/constant mask has exact period 9.
    grid=((0,0,-1),(0,1,0),(0,0,0))
    for N in [5,7,11,13]:
        found={}
        byk=Counter()
        for gate in product([-1,1],repeat=N):
            w=enc(gate,grid)
            assert primitive(w)==primitive(gate)
            if not primitive(gate):
                negative+=1
                continue
            key=cyclic(w)
            gt=cyclic(gate)
            if key not in found:
                byk[gate.count(1)]+=1
            assert found.setdefault(key,gt)==gt
            ct+=1
        assert all(byk[k]==classes(N,k) for k in range(N+1))
        assert len(found)==len(set(found.values()))
        distinct+=len(found)
    assert not primitive(enc((1,-1,1),grid))
    # Without any fixed slot the repeated table can disappear completely.
    assert not primitive(enc((1,-1,1,-1,1),((0,),)*3))
    print("gate words / rotations / imprimitive controls",ct,distinct,negative)
    cuts=filters=0
    for N in [3,5,7,9,11,13,15]:
        byk=Counter()
        for a in product([0,1],repeat=N):
            if primitive(a):byk[sum(a)]+=1
            cuts+=1
        for k in range(N+1):
            assert byk[k]==classes(N,k)*N
        # Mobius inversion via subtraction over prime divisors of gcd(N,k).
        for D in [1,3,5,7,9]:
            def aperiodic(k):
                h=gcd(N,k)
                x=comb(N,k)
                for p in (3,5,7,11,13):
                    if h%p==0: x-=comb(N//p,k//p)
                if h%15==0: x+=comb(N//15,k//15)
                return x
            assert sum(byk[k] for k in byk if k%D==0)==sum(
                aperiodic(k) for k in range(0,N+1,D))
            filters+=1
    print("direct gate enumeration including odd composite lengths",cuts)
    print("weight-filter counts",filters)
if __name__=='__main__':
    pairs()
    short()
    large_residues()
    necklaces()
