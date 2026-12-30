# Integral first-order readings on exponentially many nonintegral Collatz cycles

MoZiling8 · Research preprint · v1.0.0 · 30 December 2026

[Read the paper](paper/gates.pdf) · [PDF download](https://github.com/MoZiling8/collatz-integral-readings/releases/download/v1.0.0/gates.pdf) · [LaTeX](paper/gates.tex) · [Release](https://github.com/MoZiling8/collatz-integral-readings/releases/tag/v1.0.0) · [中文首页](README.zh-CN.md) · [中文证明导读](paper/zh-CN.md)

**The original counterexample is due to [nero-oss](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/31c79584829ceaf49973de05c7dfaeb0206c973e/lean/Conjectures/Cuts/Refute54a7500adf96c4edeef54e32.lean).** Their [accepted FC6 refutation](https://www.goldbach.tech/api/v1/tasks/L-collatz-integer-single-tag) exhibits a nonintegral rational Collatz cycle whose total and every single-shift parity reading are integers. We retain their nine patterns, orthogonality argument and method for proving the least period. We ask how many different cycles the same table can produce.

## Results

- **Exact denominator.** With the table fixed and the auxiliary sign word of odd length $N>1$ coprime to $297675$, the denominator over the prescribed length depends only on $N$ and the number of positive signs. Theorem 5 gives the formula.
- **Exponential count.** Along an explicit sequence of lengths $n$, the construction gives at least $2^{n/(8\,334\,900)-o(n)}$ distinct primitive cycles up to rotation, each with nonintegral states and integral first-order readings. Theorem 1 gives an asymptotic count within the construction.
- **Sharp bound for one subfamily.** For the two-run auxiliary words of Theorem 2, exactly $1\,190\,700$ powers are needed for a fixed-piece description whose bases and connectors have total length $o(n)$. The theorem makes no assertion of a global minimum over other counterexamples.

These results concern positive rational cycles. The ordinary positive-integer Collatz conjecture remains open.

## Reproducibility and credit

~~~sh
python -I -B -S -X utf8 checks/reproduce.py
~~~

[Reproduction instructions](REPRODUCE.md) · [Lean supplement](formal/README.md) · [Source credits and changes](THIRD_PARTY.md) · [Proof guide](docs/review.md) · [BibTeX](references.bib) · [SHA-256 manifest](SHA256SUMS.txt)

MoZiling8 directed the investigation. OpenAI Codex (GPT-6) carried out the extensions, verification programs, literature searches and drafting. This work was primarily AI-generated. Lean checks cover the infinite two-run family and a conditional block-count lemma. No full formalization, independent human verification or peer review is claimed. [Human and AI contributions](docs/provenance.md)
