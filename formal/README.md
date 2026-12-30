# Formal checks for the research preprint

The starting construction and the Lean proof of the original counterexample are by **nero-oss**. The rotation identities, credited to yubosun123 in the [FC6 guide](https://github.com/Esythium/goldbach-proofs/blob/81383d9309ac41c5b3953143aacb23966b77c02f/research/proposals/collatz-round4/guides/integer-single-tag.md), are an upstream dependency. The full upstream files are separate inputs. This package includes a modified proof fragment and a replay script under the upstream Apache 2.0 terms.

## Inputs for the rectangular family

Use the following files from GitHub revision 31c79584829ceaf49973de05c7dfaeb0206c973e of CGandGameEngineLearner/goldbach-proofs. Place them in a separate directory with the indicated relative names. The replay verifies their bytes before building. Use the raw files without newline conversion.

- [Collatz/IntegerRotation.lean](https://raw.githubusercontent.com/CGandGameEngineLearner/goldbach-proofs/31c79584829ceaf49973de05c7dfaeb0206c973e/lean/Conjectures/Collatz/IntegerRotation.lean) with SHA-256 `5f8b0d4d5ad148ea10ce534bf95e30967f8dcdd5207e7d43a396c15922941738`
- [Cuts/Refute54a7500adf96c4edeef54e32.lean](https://raw.githubusercontent.com/CGandGameEngineLearner/goldbach-proofs/31c79584829ceaf49973de05c7dfaeb0206c973e/lean/Conjectures/Cuts/Refute54a7500adf96c4edeef54e32.lean) with SHA-256 `12e33d4535b8415e4fa9551584fcd9608e8b90dd908e057b067631706d37a950`

The formal statement has SHA-256 `f057bb41cfe743dfc3ac4c35847807c9a15d887485b06f235baf06d57b8ae910`. The project ran the checks with Lean 4.36.0 and the matching Mathlib, on a single Lean worker. Put the Mathlib and dependency build directories on LEAN_PATH. From the formal directory run

```
python -B replay.py --base /path/to/Conjectures --lean /path/to/lean
lean -j1 Markers.lean
```

The first command runs offline and needs both source files. See [source credits and changes](../THIRD_PARTY.md). It builds a temporary source file containing the checked upstream inputs, a specialization of two upstream lemmas under fresh names, and [Extension.lean.in](Extension.lean.in). It leaves the upstream files unchanged. The only weakened arithmetic assumption is that the gate width is a multiple of the short exact width. The new scaleWeight lemma supplies the extra step. The generated Miss proposition uses the original definitions, including primitivity and the empty tag. See [Lean.log](Lean.log) for the axiom output. The allMultiples theorem handles all admissible positive multiples and unbounded constructs examples exceeding any prescribed length bound.

## Block bound

[Markers.lean](Markers.lean) is standalone with Mathlib. It first iterates a one-step period, proves that no two marked positions can occupy one piece, and applies injectivity to count pieces. Its rectangle theorem uses the numeric spacing and mismatch hypotheses from the paper. See [Markers.log](Markers.log).

The Lean checks do not prove the actual placement and mismatch of the markers, the upper bound on the number of pieces, the exact denominator for unrestricted gate orders or the asymptotic count. The manuscript provides mathematical proofs of those statements.
