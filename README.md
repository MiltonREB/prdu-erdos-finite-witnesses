# PRDU-MO — finite witnesses through n=108, v1.1

Author: Milton Roberto Escobar Brunaud. Revised submission draft, 1 January 2027.
This release supplies explicit balanced partitions for the finite Erdős minimum-overlap
problem. It is not an asymptotic record claim or a general lower-bound formalization.

## Contents

- manuscript.pdf, manuscript.tex, manuscript.md: revised article and editable sources
- data/: frozen 108-row witness dataset (JSONL and CSV)
- verify.py: standalone independent integer verifier, with negative controls
- verification.log: recorded run of the verifier
- lean/colab_original.zip: original complete Colab evidence, unchanged
- lean/PRDU_MO_Lean4_N1_108.ipynb: original Colab notebook (default kernel coverage
  is 14; set KERNEL_N=108 for all dimensions)
- verify_lean_evidence.py: archive integrity, dataset correspondence, generated
  Lean source, log and axiom checks, without executing Lean
- lean_evidence_audit.log: recorded evidence audit
- replay_lean.py: independent replay with the pinned Lean compiler
- metadata.md: deposit metadata and proposed community submission text
- LICENSES.md: author-approved licensing and third-party scope
- CHANGELOG.md: scope and changes since v1.0
- SHA256SUMS: release integrity manifest

## Verify offline (Python 3, standard library)

Run from the extracted package directory:

```sh
sha256sum -c SHA256SUMS
python3 -I -O -B verify.py
python3 -O -B verify_lean_evidence.py
```

Expected: 108 valid words, 44 equalities via the cited finite bound, eight
additional matches to prior OEIS values, and 56 upper bounds only. The second
script checks all 84 inner-manifest entries, the generated sources, archived
coverage and reported axioms. Both checks were executed when preparing v1.1.
This is an audit of archived Lean evidence, not a new execution of Lean.

## Fresh Lean replay (optional, recommended before deposit)

Lean 4.19.0, commit 6caaee842e94, is required. Install that toolchain using elan
if necessary, select it for the extracted package directory, and check its
version. No Mathlib is required.

```sh
elan toolchain install leanprover/lean4:v4.19.0
elan override set leanprover/lean4:v4.19.0
lean --version
python3 -O -B replay_lean.py --out fresh_kernel --mode kernel
(cd fresh_kernel && sha256sum -c SHA256SUMS)
```

The replay destination must not exist. Use `--lean /path/to/lean` if the pinned
executable is not on PATH. Use `--mode both` (in a different new directory) to
repeat the native campaign as well. The replay script records separate logs, the
version, timings and an output manifest. The full archived kernel run used
27 batches; it checked 108 metrics and 108 existence declarations without axioms,
and 44 conditional implications with propext and Quot.sound. The archived
negative-control file is present but its original log is absent; the replay
executes it and captures a new log. This new replay has not yet been executed
with an installed Lean compiler by the editor of v1.1.

## Scope

The numerical lower bound 38063623/100000000 is external, as attributed to
Samar and registered in the Optimization Problems catalogue. The Lean
optimality implications assume this bound in the internal HasWitness model.
The release does not import Samar's Lean library or formally prove the generic
equivalence of the two formulations. The paper supplies the mathematical
interpretation and invokes the published bound separately. No discovery engine
or historical exclusion dossier is included. No claim of priority is made.

The author approved CC BY 4.0 for the article and author-owned data, and MIT
for author-owned verification code (see LICENSES.md). The Zenodo draft has
reserved DOI 10.5281/zenodo.25860572; reservation is not publication.
Preserve the original evidence ZIP when rerunning or updating.
