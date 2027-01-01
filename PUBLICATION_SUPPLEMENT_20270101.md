# Publication A — literature comparison supplement (2027-01-01)

Milton Roberto Escobar Brunaud

The published v1.1 preprint and reproducibility archive are available at [DOI 10.5281/zenodo.25860572](https://doi.org/10.5281/zenodo.25860572). The original release files and manifest are preserved unchanged. The public GitHub [replay](https://github.com/MiltonREB/prdu-erdos-finite-witnesses/actions/runs/53133223236) passed both the exact-integer/archived-evidence job and the full Lean 4.19.0 kernel-replay job (27 batches, including the negative-control file).

## Current comparison with OEIS A393584

The live [OEIS A393584 entry](https://oeis.org/A393584), inspected on 2027-01-01, lists an initial consecutive prefix through n=33 as well as sparse values in dated comments. In particular:

* Chimdindu Denalex Orakwue (2026-11-21): 35,37,38,43,48,53,61, with 40,45,56,66 identified as blow-up corollaries.
* Serigne Saliou Lo (2026-12-20): 41,46,51,58,69,71,74,79, with 50,82,92 identified as blow-up corollaries. See [his Lean verification repository](https://github.com/saliou33/erdos36-exact-values) and [DOI 10.5281/zenodo.25450514](https://doi.org/10.5281/zenodo.25450514).

Thus 12 of the 19 sparse equalities in the v1.1 table (n=35,37,38,40,43,45,48,50,51,53,56,58) were already reported in those comments, including their stated corollaries. The preprint does not claim novelty for the 19. The following seven remaining equalities are not listed in the consulted record and are not recovered from its reported values by successive applications of the two displayed upper-bound rules a(kn) ≤ k a(n) and a(n+1) ≤ a(n)+1 alone.

| n | Verified witness energy | Ceiling of White's 0.379005 n | Ceiling of Samar's 0.38063623 n | Upper bound from the two OEIS rules and prior listed values |
|---:|---:|---:|---:|---:|
| 77 | 30 | 30 | 30 | 31 |
| 85 | 33 | 33 | 33 | 34 |
| 90 | 35 | 35 | 35 | 36 |
| 95 | 37 | 37 | 37 | 39 |
| 98 | 38 | 38 | 38 | 40 |
| 103 | 40 | 40 | 40 | 41 |
| 108 | 42 | 41 | 42 | 44 |

The uniform finite lower bound from White's asymptotic bound follows using the blow-up inequality (as explained in the OEIS comments). White's bound suffices for the first six; the stronger Samar bound suffices for n=108. Therefore these seven are exact values, subject to the cited established bounds. We do not claim that the seven are unknown to all other researchers or not derivable by other arguments.

The [CSV](supplement/oeis_sparse_20270101.csv) records the seven exact values and each frozen witness's SHA-256. Verify the comparison and witness energies using `python3 -O supplement/compare_oeis.py` from the repository root. Its seven ordered-pair checks and comparison ran successfully on the unmodified public witness file. It uses prior reported values as inputs, not independently replayed external proofs.

The same live OEIS comments also report better witness upper bounds than our v1.1 table at n=41,46,61,66,69,71,74,79,82,92. These ten external exact values complement, rather than originate in, our witness dataset. In addition six upper bounds at n=76,84,96,99,102,106 improve on the v1.1 witness energies via the two cited rules; those inequalities alone do not establish optimality. Taken together, the previously indexed prefix, the cited sparse values and our 44 witness-bound matches account for 62 exact finite entries through 108, without attributing external results to this author.

## Proposed OEIS comment

Using explicit balanced partitions and the lower bounds of E. P. White and J. P. Samar, the following seven sparse values hold: a(77)=30, a(85)=33, a(90)=35, a(95)=37, a(98)=38, a(103)=40, and a(108)=42. White's bound suffices for the first six, and Samar's for a(108). These seven are not listed in the comments consulted on Jan 1, 2027. The remaining sparse equalities in the preprint overlap the earlier contributions by Orakwue and Lo, including the stated blow-up corollaries. The dataset provides explicit partitions for all n=1..108; the nonmatching upper bounds are not asserted to be exact values. Integer verification and Lean 4 kernel-checked witness certificates are available at the versioned DOI and public repository; the Lean optimality implications are conditional on the external bound. No contiguous extension or priority claim is made.

Suggested links:
- Milton Roberto Escobar Brunaud, [Finite witnesses for Erdős's minimum-overlap problem through n=108: exact integer and Lean 4 verification](https://doi.org/10.5281/zenodo.25860572), Zenodo, 2027.
- Milton Roberto Escobar Brunaud, [Seven sparse exact values with witness hashes and verifiers](https://github.com/MiltonREB/prdu-erdos-finite-witnesses/blob/main/supplement/oeis_sparse_20270101.csv), GitHub, 2027.

References: [White (arXiv:2201.05704)](https://arxiv.org/abs/2201.05704), [Samar (Lean 4)](https://github.com/jsamar/erdos36-lower-bound-lean4), [Optimization Problems C1b](https://teorth.github.io/optimizationproblems/constants/1b.html).

This supplement neither changes the Zenodo version nor purports to resolve Erdős Problem 36, which concerns an asymptotic constant. The private search engine remains excluded.
