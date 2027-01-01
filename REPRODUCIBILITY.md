# GitHub companion repository

This repository mirrors the author-approved Zenodo submission package v1.1.
The original package files and its SHA256SUMS are preserved, with the addition
of this note, citation metadata and a CI workflow. The DOI
10.5281/zenodo.25860572 was reserved at packaging time; check Zenodo for
registration/publication status.

## Reproducibility

Run the commands in README.md for offline verification. The GitHub Actions
workflow separately checks the archived evidence and replays all 108 Lean
kernel witness and metric declarations, 44 conditional implications and the
negative controls using Lean 4.19.0 (commit 6caaee842e94).

A successful archived-evidence check is not a new Lean execution. The
conditional implications do not import or establish the external Samar
lower bound; the paper invokes that bound mathematically.

## Licensing

See LICENSES.md for scope: CC BY 4.0 for author-owned article/data and MIT
for author-owned verification code. CITATION.cff describes the dataset.
The private discovery engine is not part of this repository.
