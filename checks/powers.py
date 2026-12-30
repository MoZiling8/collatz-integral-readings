"""Independent tests for the block-count claim, including rotations, odd
periods and nonempty connectors. Smaller instances test the combinatorics
alone. They need not be Collatz witnesses. Run with python -B powers.py.
"""
from itertools import product
from random import Random
from functools import cache

def model(m,spans,width,seed):
    # Periodic background of period 2m groups; at least one common marker.
    rng=Random(seed)
    n=sum(spans)
    g=[i%2 for i,l in enumerate(spans) for _ in range(l)]
    cells=[]
    for _ in range(2*m):
        c=rng.randrange(2)
        cells.append([bytes([c^b]+[rng.randrange(2) for _ in range(width-1)]) for b in range(2)])
    return b''.join(cells[j%(2*m)][g[j%n]] for j in range(2*m*n))

def exact(w,K):
    # For each circular start and length, find the cheapest single U^b E.
    # Then minimize additive cost over *all* cuts by min-plus DP.
    n=len(w)
    x=w*3
    one=[]
    for i in range(n):
        row=list(range(n+1))
        for p in range(1,n+1):
            lim=p
            while lim<n and x[i+lim]==x[i+lim-p]:
                lim+=1
            for t in range(2*p,n+1):
                row[t]=min(row[t],p+t-(min(lim,t)//p)*p)
        one.append(row)
    best=[n+1]*K
    for start in range(n):
        dp=one[start].copy()
        best[0]=min(best[0],dp[n])
        for ell in range(2,K+1):
            y=[n+1]*(n+1)
            for i in range(ell-1,n):
                v=dp[i]
                costs=one[(start+i)%n]
                for j in range(i+1,n+1):
                    if y[j]>v+costs[j-i]:y[j]=v+costs[j-i]
            dp=y
            best[ell-1]=min(best[ell-1],dp[n])
    return best

@cache
def brute(w,k):
    n=len(w)
    if k==0:return 0 if not w else 999
    v=999
    for p in range(1,n-k+2):
        for b in range(1,n//p+1):
            if w[:b*p]!=w[:p]*b:break
            for end in range(b*p,n-k+2):
                v=min(v,p+end-b*p+brute(w[end:],k-1))
    return v

def relaxed(w,cap,k):
    # All starts simultaneously. Each factor may have *any* period at most cap
    # and need not end at a multiple of it. Allow an extra cap free bits after
    # EACH factor. Endpoints achievable by one relaxed step have monotone max:
    # deleting the leftmost bit preserves periodicity (a shorter word can use
    # its own length). Greedy therefore bounds every exact segmentation.
    n=len(w)
    far=[0]*n
    z=w*3
    for p in range(1,cap+1):
        lcp=0
        for i in range(2*n-1,-1,-1):
            if z[i]==z[i+p]:lcp+=1
            else:lcp=0
            if i<n:far[i]=max(far[i],min(n,lcp+p)+cap)
    assert all(far[i]<=1+far[(i+1)%n] for i in range(n))
    def reach(start):
        pos=start
        for _ in range(k):
            pos+=far[pos%n]
        return pos-start
    return max(map(reach,range(n)))

if __name__=="__main__":
    check=0
    for n in range(1,9):
        for v in product(range(2),repeat=n):
            w=bytes(v)
            K=min(4,n)
            assert exact(w,K)==[min(brute(w[i:]+w[:i],k) for i in range(n))
                                  for k in range(1,K+1)]
            check+=1
    print("DP vs independent exhaustive recurrence",check)
    for u in [1,2,3,4,5,6,7,8]:
        w=model(1,[6*u,5*u],1,3)
        val=exact(w,4)
        print("two gate intervals, m=1, width=1, u",u,"costs",val)
        assert all(3*a>5*u for a in val[:3])
    cases=rotations=0
    for m in [1,2,3]:
        for r in [2,4,6]:
            for width in [1,2,3,14]:
                need=2*m*r
                u=m*(need+1)
                spans=[5*u+(i*7+width)%u for i in range(r)]
                cap=width*min(spans)//(2*m*width+1)
                w=model(m,spans,width,100*m+10*r+width)
                assert relaxed(w,cap,need-1)<len(w),(m,r,width)
                cases+=1
                rotations+=len(w)
    print("relaxed cases / circular starts",cases,rotations)
    # Two ways to break the statement if its hypotheses are weakened.
    # No marker: both backgrounds identical. One power suffices.
    assert exact(b'01'*11,1)==[2]
    # A vanishingly short interval per gate can instead be a connector.
    for u in [3,5,8]:
        w=model(1,[6*u,1],1,3)
        assert exact(w,2)[1]<=6
    print("negative controls: no marker; short gate span. Passed.")
