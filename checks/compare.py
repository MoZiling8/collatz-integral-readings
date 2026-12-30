"""Read the hash-pinned public Lean source; check every entry and evaluation
in the TeX manuscript without importing the scripts that generated the table.
The required argument is the path of the original refutation file.
"""
from pathlib import Path
import sys,ast,re
from hashlib import sha256
from math import gcd
if not __debug__:raise RuntimeError("run without -O")
root=Path(__file__).resolve().parents[1]
if len(sys.argv)!=2: raise SystemExit("Supply the upstream refutation file as the sole argument.")
src=Path(sys.argv[1])
raw=src.read_bytes()
assert sha256(raw).hexdigest()=="12e33d4535b8415e4fa9551584fcd9608e8b90dd908e057b067631706d37a950"
l=raw.decode()
W=ast.literal_eval(l[l.index('[[-1,'):l.index(' : List (List ℤ)')])
assert 't = 2 ∧ 3*r+c = 8' in l and 't = 4 ∧ 3*r+c = 6' in l
assert 'if i % 6075 < 1325 then 0 else if i % 6075 < 3726' in l
assert 'if i % 49 < 19 then 0 else if i % 49 < 26' in l
assert 'i % (11*d) < 6*d' in l
t=(root/'paper/gates.tex').read_text(encoding='utf8')
lines=t.split(r'\midrule')[1].split(r'\bottomrule')[0].strip().splitlines()
assert len(lines)==9
T=[]
for i,line in enumerate(lines):
    row=[x.strip().strip('$') for x in line.rstrip('\\').split('&')]
    assert row[0]==str(i) and len(row)==12
    G=[(1 if (i,j) in ((8,2),(6,4)) else -1) if w==0 else 0 for j,w in enumerate(W[i])]
    for j,w in enumerate(W[i]):
        assert row[j+1]==({1:'{+}',-1:'{-}',0:('1' if G[j]>0 else r'\bar1')}[w])
    vals=[sum(s*3**(6-j)*4**j for j,s in enumerate(r)) for r in (W[i],W[i][::-1],G,G[::-1])]
    assert [int(a) for a in row[8:]]==vals
    T.append(vals)
print("Pinned Lean to manuscript: 63 slots and 36 evaluations agree.")
# Evaluate both aggregate coefficients directly over the 297675 positions.
tot=[0]*4
for i in range(297675):
    r=0 if i%6075<1325 else 1 if i%6075<3726 else 2
    c=0 if i%49<19 else 1 if i%49<26 else 2
    for j,a in enumerate(T[3*r+c]): tot[j]+=a
assert [a//49 for a in tot]==[1534925,0,-26326980,-13397805]
assert all(x%49==0 for x in tot)
assert (tot[0]*tot[3]+tot[1]*tot[2])%18571==18375
print("Four aggregate values and the modulus-18571 test agree.")
# Division of the full integer gives a second check of the modular certificate.
B=4**2083725+3**2083725
d0,r=divmod(B,2401)
assert r==0 and d0%(2*297675)==121567 and gcd(2*297675,d0*11)==1
assert 2401**2>B%2401**2>0
print("Exact d0 bit length",d0.bit_length(),"; gcd(2m,11d0)=1")
for a in (0,1,2,5,11,29,10000):
    d=(1+595350*a)*d0
    assert gcd(11*d,595350)==1 and d>595350
    assert 4*297675==1190700 and 28*297675==8334900
    assert 8334901*(d//297675)<70*d
print("Arithmetic checks passed.")
