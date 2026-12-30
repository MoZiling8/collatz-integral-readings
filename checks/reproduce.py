"""Run the offline checks against the released source and expected outputs."""
from pathlib import Path
from hashlib import sha256
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
if not __debug__:
    raise RuntimeError("Enable assertions")
lines = (root/"SHA256SUMS.txt").read_text("utf8").splitlines()
for line in lines:
    digest,name = line.split("  ",1)
    path = (root/name).resolve()
    if not path.is_relative_to(root) or sha256(path.read_bytes()).hexdigest()!=digest:
        raise ValueError("File mismatch: "+name)
print("SHA256 entries verified:",len(lines),flush=True)
for name in ("certificate","stress","powers"):
    script = root/"checks"/(name+".py")
    result = subprocess.check_output([sys.executable,"-I","-B","-S","-X","utf8",str(script)],cwd=root)
    if result.decode("utf8").splitlines()!=script.with_suffix(".txt").read_text("utf8").splitlines():
        raise RuntimeError(name+" output did not match")
    print(name,"OK",flush=True)
