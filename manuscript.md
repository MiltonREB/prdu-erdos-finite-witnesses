---
title: "Finite witnesses for Erdős's minimum-overlap problem through $n=108$: exact integer and Lean 4 verification"
author: "Milton Roberto Escobar Brunaud"
date: "1 January 2027 — revised submission draft (v1.1)"
geometry: margin=1in
fontsize: 11pt
---

# Abstract

We supply explicit balanced partitions of $\{1,\ldots,2n\}$ for every $1\le n\le108$, together with independent integer verification and a reproducible Lean 4 development. All 108 numerical witness certificates and all 108 existence theorems were checked in Lean 4.19.0 using kernel reduction, with no axioms reported for these 216 declarations. Combining the witness upper bounds with J. P. Samar's previously established uniform finite lower bound $M(n)/n\ge38063623/10^8$ yields 44 exact finite values; 44 corresponding Lean theorems establish optimality conditional on that external bound. Nineteen equalities lie beyond the consulted OEIS A393584 prefix through $n=33$, including $M(77)=30$, $M(98)=38$ and $M(108)=42$. Eight further witnesses match values in that OEIS prefix, and 56 entries retain upper-bound-only status here. We provide reproducible finite constructions without claiming historical priority or an improved asymptotic constant.

# 1. Definitions

For disjoint sets $A,B$ partitioning $\{1,\ldots,2n\}$ with $|A|=|B|=n$, define
$$ h(k)=\#\{(a,b)\in A\times B:a-b=k\},\qquad E(A,B)=\max_{k\in\mathbb Z}h(k). $$
The minimum of $E$ over balanced partitions is $M(n)$ (Erdős [1], White [2], OEIS [3]). A word of length $2n$ encodes membership: plus for $A$, minus for $B$. In particular $h(0)=0$, $\sum_k h(k)=n^2$, and $h(k)=0$ for $|k|\ge2n$. Positive and negative lags are counted separately.

For an integer threshold $T$, let $P_T=\sum_k\max(h(k)-T,0)^2$. For a balanced word, $P_T=0$ if and only if $E\le T$. The penalty is a diagnostic, not a lower-bound proof.

# 2. Mathematical certification of finite values

Let $b=38063623/100000000$. The uniform finite inequality attributed to Samar in [4,5] gives $M(n)\ge\lceil bn\rceil$ for every positive integer $n$. A balanced word of energy $e$ gives $M(n)\le e$. Consequently, if $e=\lceil bn\rceil$,
$$ M(n)=e. $$
All ceilings are computed by integer arithmetic as the quotient of $38063623n+99999999$ by $100000000$, rounded down. We deliberately use the cited, sufficient rational bound rather than a higher numerical candidate. The external bound is not redemonstrated by this release.

# 3. Lean 4 witness verification

The development uses Lean 4.19.0 (commit `6caaee842e94`) without Mathlib. In `Core.lean`, a list of booleans encodes the word (`true` for plus). For each nonnegative lag $d$, `lagPair` zips the word with its suffix starting at $d$ and counts opposite-sign pairs in the two orders. For $d>0$, these are exactly the counts at lags $-d$ and $d$: each zipped position determines the pair of indices $i,i+d$, and each such pair occurs once. At zero lag, opposite signs cannot occur at the same index. The profile includes one zero lag and both signs of all nonzero lags below the word length. This gives the mathematical interpretation of the executable definitions; a separate generic Lean equivalence theorem to an external set-theoretic formulation is not included.

For each dimension, the theorem `metricsNnnn` identifies the computed length, positive and negative counts, histogram mass, energy, penalty, peak count and zero-lag count. The associated theorem `witnessNnnn` establishes the existence of a word with the required metrics. The Lean proposition `HasWitness n e` is
the existence of a boolean word and natural numbers $t,p,k$ whose computed metrics are $(2n,n,n,n^2,e,p,k,0)$. The threshold $t$ does not affect the energy.

The formal predicate `UniformLowerBound` is an explicit hypothesis asserting that every `HasWitness n e` satisfies $38063623n\le100000000e$. The 44 declarations named `optimalNnnn_conditional` turn this hypothesis and the respective witness into `Optimal n e`, expressed as existence of the witness and a lower bound of $e$ for all competing witnesses. They use linear integer arithmetic via `omega`. These are conditional implications, not a new formal proof of the external hypothesis. The external Samar library is not imported; the mathematical argument in Section 2 invokes its published result separately.

| Lean 4 certification, kernel mode | Count | Reported axioms |
|:--|--:|:--|
| Exact metrics | 108 | None |
| Witness existence | 108 | None |
| Optimality implications | 44 | propext, Quot.sound |
| Total checked declarations | 260 | As above |

A preliminary native evaluation campaign also passed all 108 witnesses. Its declarations depended on `Lean.ofReduceBool`, whereas the final witness and metrics declarations used `decide +kernel` and did not. The full kernel campaign in Colab completed 27 batches of four dimensions in 363.37 seconds (sum of recorded batch times); the native campaign completed nine batches in 24.87 seconds. These are recorded run times, not a performance benchmark against other methods.

The accompanying release retains the original Colab ZIP, all Lean sources, logs and hash manifests. Our separate audit verified every manifest entry (84), the exact correspondence between all boolean words and the frozen dataset, the batch coverage, and the theorem and axiom records in the logs. This audit is not an independent rerun of Lean; the replay script enables such a rerun.

\newpage

# 4. Results

| Evidence category | Count |
|:--|--:|
| Equality with the cited uniform finite bound | 44 |
| Other witness matching OEIS's reported $n\le33$ value | 8 |
| Upper bound only (no global exclusion asserted here) | 56 |
| Total | 108 |

All $n\le33$ energies agree with the indexed OEIS prefix [3]. The following 19 equalities have indices above that consulted prefix. This is a sparse table, not a contiguous extension.

| $n$ | $M(n)$ | $n$ | $M(n)$ | $n$ | $M(n)$ |
|--:|--:|--:|--:|--:|--:|
|35|14|37|15|38|15|
|40|16|43|17|45|18|
|48|19|50|20|51|20|
|53|21|56|22|58|23|
|77|30|85|33|90|35|
|95|37|98|38|103|40|
|108|42|||||

For example, $98b=37.30235054$. The supplied 196-symbol word has energy 38, so the external inequality and the verified witness yield $M(98)=38$. Remaining ranges include $26\le M(68)\le27$, $30\le M(78)\le31$, $31\le M(80)\le32$, $34\le M(88)\le35$ and $40\le M(105)\le41$. No impossibility of the lower endpoints is inferred from failed searches.

# 5. Reproducibility and limitations

The independent Python verifier enumerates 425,754 ordered pairs over all 108 words, recalculates the full signed profiles, and cross-checks JSONL against CSV. Two negative controls reject a corrupted word and a false energy. A separate evidence auditor checks the archived Lean source and log correspondence; a supplied replay script runs the original Lean batches and records fresh logs under the pinned toolchain. The archived Lean negative-control source is present, but its original execution output was not retained; the replay script runs and captures it explicitly.

The dataset derives from the consolidated PRDU-MO Serie01 archive (31 December 2026). It includes reconstructed valid substitutes for historical records; this does not establish the first discovery date of every word. Historical exclusion logs and local landscape restrictions are not counted as independently certified global minima here. In particular $n=36$ remains an upper-bound-only entry. The OEIS values are prior data, not new results. We make no claim that the 19 sparse equalities are absent from other publicly available or unpublished computations, or that our work improves the asymptotic constant or solves Erdős Problem 36.

AI assistance was used for code generation, drafting and evidence organization; the supplied source files and recorded checks are made available for independent review. The discovery/search engine is not required for reproducing these witness checks and is not included.

\newpage

# References

1. T. F. Bloom, *Erdős Problems*, Problem 36. <https://www.erdosproblems.com/36>.
2. E. P. White, *Erdős' minimum overlap problem*, arXiv:2201.05704 (2022). <https://arxiv.org/abs/2201.05704>.
3. OEIS Foundation Inc., A393584, minimum overlap of balanced partitions. <https://oeis.org/A393584>. Indexed prefix through 33 consulted on 1 January 2027.
4. J. P. Samar, *A Certified Lower Bound of 0.38063623 for Erdős's Minimum Overlap Problem*, 7 December 2026, Lean 4.36.0 / Mathlib formalization commit 6cd3294. <https://github.com/jsamar/erdos36-lower-bound-lean4>. Palomar entry PALOMAR-2026-12-07-000006 v1 (as registered in [5]).
5. *Optimization Problems*, constant 1b, entry Sam2026i, finite bound and formalization status. <https://teorth.github.io/optimizationproblems/constants/1b.html>. Consulted 1 January 2027.
6. Lean 4, version 4.19.0, commit 6caaee842e94. <https://github.com/leanprover/lean4>.
