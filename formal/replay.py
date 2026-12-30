"""Read two immutable upstream files and build a disposable Lean check.
Attribution and exact URLs in README.md. No download or submission is performed.
Only the two named lemmas are *duplicated* with weaker hypotheses. The originals
remain intact. The question's predicates are extracted verbatim from its target.
"""
from pathlib import Path
from hashlib import sha256
import argparse,subprocess,tempfile,re,sys

here=Path(__file__).resolve().parent
def require(ok,msg):
    if not ok: raise RuntimeError(msg)

def load(p,h):
    raw=p.read_bytes()
    require(sha256(raw).hexdigest()==h,'wrong source hash '+p.name)
    print(p.name,h,flush=True)
    return raw.decode()

def one(s,o,n):
    require(s.count(o)==1,'patch context mismatch '+o[:50])
    return s.replace(o,n,1)

def generate(base):
    a=load(base/'Collatz/IntegerRotation.lean','5f8b0d4d5ad148ea10ce534bf95e30967f8dcdd5207e7d43a396c15922941738')
    b=load(base/'Cuts/Refute54a7500adf96c4edeef54e32.lean','12e33d4535b8415e4fa9551584fcd9608e8b90dd908e057b067631706d37a950')
    imports=[]
    def body(x):
        keep=[]
        for s in x.splitlines():
            if s.startswith("import "):
                if s!="import Conjectures.Collatz.IntegerRotation" and s not in imports:
                    imports.append(s)
            else: keep.append(s)
        return "\n".join(keep)
    orig="\nsection ImportedRotation\n"+body(a)+"\nend ImportedRotation\n"+body(b)+"\n"
    orig="\n".join(imports)+"\n"+orig
    st=b.split('theorem Conjectures.Cuts.Refute54a7500adf96c4edeef54e32 : ¬ (',1)[1].split(') := by\n  intro hall',1)[0]
    require(sha256(st.encode()).hexdigest()=='f057bb41cfe743dfc3ac4c35847807c9a15d887485b06f235baf06d57b8ae910','wrong statement hash')
    decls=st.split('exact ( ',1)[1].split('∀ (n : ℕ) (s : Finset ℕ), Good n s',1)[0]
    def lemma(name):
        s=b.index("theorem "+name+" ")
        return b[s:b.index("\nend FC",s)]
    prod=one(lemma('longProd'),'longProd {R','longProdMultiple {R')
    prod=one(prod,'{d : ℕ} (hd','{d e : ℕ} (he : e ∣ d) (hd')
    prod=one(prod,'= 2401 * (d : R)', '= 2401 * (e : R)')
    prod=one(prod,'have hw := weightBase a b y','have hw := scaleWeight he (weightBase a b y')
    prod=one(prod,'hs hby hyn','hs hby hyn)')
    den=one(lemma('denomCase'),'denomCase {d : ℕ}', 'denomMultiple {d e : ℕ} (hdiv : e ∣ d)')
    den=one(den,'= 2401*d)', '= 2401*e)')
    den=one(den,'longProd hd hc','longProdMultiple hdiv hd hc')
    ext=(here/'Extension.lean.in').read_text(encoding="utf-8")
    ext=one(ext,'-- INSERT_LIFTED_LEMMAS',prod+'\n'+den)
    ext=one(ext,'-- INSERT_FROZEN_DEFINITIONS',decls)
    require(not re.search(r'\b(sorry|admit|axiom|native_decide)\b',ext),'proof shortcut')
    return orig+'\n'+ext

if __name__=="__main__":
    arg=argparse.ArgumentParser()
    arg.add_argument('--lean',default='lean')
    arg.add_argument('--base',type=Path,required=True)
    opt=arg.parse_args()
    src=generate(opt.base)
    print(subprocess.check_output([opt.lean,"--version"]).decode().strip(),flush=True)
    with tempfile.TemporaryDirectory(dir=here) as tmp:
        p=Path(tmp)/'Check.lean'
        p.write_bytes(src.encode())
        r=subprocess.run([opt.lean,'-j1',str(p)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        out=r.stdout.decode('utf-8','replace')
        print(out.replace(str(p),p.name).strip())
        require(r.returncode==0,'Lean failed')
        for k in ['allMultiples','unbounded']:
            require("'AuditFC6."+k+"' depends on axioms: [propext, Classical.choice, Quot.sound]" in out,'unexpected axioms')
        print("Lean check passed for the rectangular family only.")
