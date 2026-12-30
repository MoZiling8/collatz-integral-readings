"""Finite data and independent checks for the paper. Python >=3.10, no imports
from any earlier local verification. Modified representation and new checks. See THIRD_PARTY.md.
The 9 rows encode nero-oss's public FC6
table (commit 31c79584829ceaf49973de05c7dfaeb0206c973e, lines 543--576).
Upper case means variable (+/- W); lower case means the constant (+/- G).
"""
from math import gcd
from itertools import product
from collections import Counter
if not __debug__:
    raise RuntimeError('do not run with -O')
m=6075*49
a=(1325,2401,2349)
b=(19,7,23)
# P and M denote plus and minus; p,m denote constant plus and minus.
cells=('MPMMMmP','MmPPMmm','PmMPPPM',
       'MPMMPmm','MmPPPmM','PmMPMmP',
       'PPPMpmM','PmMmMMP','MMpmPmm')
def parts(row):
    return tuple({'P':1,'M':-1}.get(x,0) for x in row),tuple({'p':1,'m':-1}.get(x,0) for x in row)
W,G=zip(*map(parts,cells))
def group(i):
    return 3*((i%6075>=1325)+(i%6075>=3726))+((i%49>=19)+(i%49>=26))
def masked(j):
    return cells[group(j//7)][j%7].islower()
def pack(rows,fwd):
    # Horner evaluation, with opposite orientations.
    out=[]
    for r in rows:
        v=0
        for j,x in enumerate(r if fwd else r[::-1]):
            v=3*v+x*(4**j)
        out.append(v)
    return out
def main():
    assert len(cells)==9 and all(len(s)==7 and s[0].isupper() for s in cells)
    assert all(abs(g)+abs(w)==1 for c in range(9) for w,g in zip(W[c],G[c]))
    assert sum(a)==6075 and sum(b)==49 and gcd(6075,49)==1
    freq=Counter(group(i) for i in range(m))
    assert [freq[c] for c in range(9)]==[u*v for u in a for v in b]
    f,h,u,v=(pack(z,t) for z in [W,G] for t in [True,False])
    for name,arr in zip(('FW','BW','FG','BG'),(f,h,u,v)):
        print(name,*arr)
    assert all(f[3*i+j]-f[3*i]==f[j]-f[0] for i,j in product(range(3),repeat=2))
    assert all(sum(h[3*i+j]*b[j] for j in range(3))==0 for i in range(3))
    assert all(sum(h[3*i+j]*a[i] for i in range(3))==0 for j in range(3))
    totals=[sum(freq[c]*arr[c] for c in range(9)) for arr in (f,h,u,v)]
    assert totals==[49*x for x in [1534925,0,-26326980,-13397805]]
    print("column totals over m / 49",*[x//49 for x in totals])
    # At the divisor 4^7+3^7, the argument x is 1.
    small=4**7+3**7
    beta=(totals[0]*totals[3]+totals[1]*totals[2])%small
    assert (beta,gcd(small,beta))==(18375,49)
    print("beta mod 18571",beta,"forced factor of the weight modulus",small//gcd(small,beta))
    # Separate full-coordinate sums, rather than only compressed row types.
    row=[0]*6075
    col=[0]*49
    for i in range(m):
        row[i%6075]+=h[group(i)]
        col[i%49]+=h[group(i)]
    assert not any(row+col)
    assert 7*m==3**5*5**2*7**3
    for r,j in [(3,6),(5,4),(7,1)]:
        k=j+(7*m)//r
        assert not masked(j) and masked(k)
        print("mask mismatch",r,j,k)
    mod=2401*2*m
    rem=sum(pow(x,7*m,mod) for x in (4,3))%mod
    assert rem==2401*121567 and gcd(rem//2401,2*m)==gcd(11,2*m)==1
    assert 4**7+3**7==49*379 and m==297675
    print("d0 mod 2m",rem//2401,"minimum number of powers",4*m,"rate denominator",28*m)
    print("finite certificate OK")
if __name__=='__main__':
    main()
