# Reproducibility

From the repository root, run the following with CPython 3.13 and the standard library. Keep LF line endings, as in the release ZIP. No network or extra packages are needed for these checks.

~~~sh
python -I -B -S -X utf8 checks/reproduce.py
~~~

The driver verifies the listed hashes and compares all three program outputs with the saved text files.

- **certificate** recomputes the evaluations of the nine patterns, row and column sums, period witnesses and finite congruences.
- **stress** checks the paired denominator against all readings of 8,190 small paired words and tests the product identity on small integer tables. It also checks projections of the actual table and rotation counts of short model gates. Broken hypotheses are intentional controls.
- **powers** compares a minimum-cost algorithm with exhaustive enumeration, then relaxes the segmentation constraints on 36 scaled examples. These finite models test the proof ingredients.

For an independent transcription check, supply the [pinned upstream Lean file](https://raw.githubusercontent.com/CGandGameEngineLearner/goldbach-proofs/31c79584829ceaf49973de05c7dfaeb0206c973e/lean/Conjectures/Cuts/Refute54a7500adf96c4edeef54e32.lean) as an argument to the following command.

~~~sh
python -I -B -S -X utf8 checks/compare.py path/to/Refute54a7500adf96c4edeef54e32.lean
~~~

The program verifies the file hash and compares its numerical data with the paper. See [the formal checks](formal/README.md) for the two separate Lean runs. The saved logs describe their scope. The new counting theorem is a written mathematical proof.

## Build the PDF

Copy [gates.tex](paper/gates.tex) to a clean directory as main.tex. With a current TeX Live installation including AMS LaTeX, booktabs, geometry and hyperref, run the following command three times.

~~~sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
~~~

The release used TeX Live 2026. PDF bytes can differ between installations.
