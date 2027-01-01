# Deposit metadata (DOI reserved in draft)

**Title:** Finite witnesses for Erdős's minimum-overlap problem through n=108:
exact integer and Lean 4 verification

**Creator:** Milton Roberto Escobar Brunaud

**Version:** 1.1

**Resource type:** Publication / Preprint, with dataset and verification code

**Keywords:** Erdős minimum overlap; additive combinatorics; balanced
partitions; OEIS A393584; Lean 4; exact integer verification; computational mathematics

**Description:** We supply balanced partitions for every n=1..108 and exact
independent integer verification. A complete Lean 4.19.0 kernel campaign
checked 108 numerical certificates and 108 existence declarations without
axioms, together with 44 optimality implications conditional on the previously
established uniform finite lower bound attributed to J. P. Samar. The cited
bound and witness upper bounds agree at 44 dimensions, including 19 beyond the
consulted OEIS prefix through n=33. Eight further witnesses reproduce prior
OEIS values; 56 entries remain upper bounds only. We preserve the original
formal verification evidence and provide an independent archive auditor and
replay script. We do not claim an improved asymptotic constant or historical
priority.

**License:** Author-approved CC BY 4.0 for the article and author-owned data,
and MIT for author-owned verification code. Third-party terms are preserved.
See LICENSES.md. Discovery engine not included.

**Related references:** https://oeis.org/A393584 ; https://www.erdosproblems.com/36 ;
https://teorth.github.io/optimizationproblems/constants/1b.html ;
https://github.com/jsamar/erdos36-lower-bound-lean4

**DOI:** 10.5281/zenodo.25860572 (reserved in a Zenodo draft; not yet registered
or published at the time of packaging).

## Suggested OEIS submission (after DOI and verifier link are available)

I have prepared an explicit finite witness dataset for n=1..108 with
independent integer verification and Lean 4 kernel-checked witness
certificates. The energies agree with the indexed terms through n=33.
Applying Samar's uniform finite lower bound gives equalities also at
n=35,37,38,40,43,45,48,50,51,53,56,58,77,85,90,95,98,103,108.
These are sparse exact terms, not a contiguous extension; we do not claim the
intervening gaps are resolved. The verification package distinguishes the
Lean witness theorems from optimality implications conditional on the external
lower bound. Would a reference to this auxiliary table be appropriate?
[Version-specific DOI and verifier link]

## Suggested comment on Erdős Problem 36 (after DOI exists)

For the finite minimum-overlap problem, I have prepared explicit balanced
partitions for all n=1..108 and independent integer and Lean 4 verification
of their energies. Forty-four witness energies meet the integer ceiling of
Samar's uniform finite lower bound, including M(77)=30, M(98)=38 and
M(108)=42. The formal optimality implications are conditional on that
external lower bound; the paper invokes it mathematically. The remaining
entries are explicitly classified. This is a finite contribution, not an
improvement to the asymptotic constant. [DOI and verifier link]
