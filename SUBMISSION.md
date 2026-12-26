# Submission on Erdős #812 — explicit finite window bounds (PARTIAL)

> **Correction / citation update (2026-12-26).** Corrections (submission gp38w9): n=1 lies outside the range of the lemma (the numbers themselves are correct), and R(6)≤160 comes from Table Ib (not Tables Ia/Ib (R(6)≤160 is from Table Ib; see correction above)). Wording below is corrected accordingly; the n=1 row must not be presented as covered by the lemma. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


**Claim.** With R(n)=r(n,n), Δ_n=R(n+1)−R(n): the transfer lemma
R(n+h)−R(n) ≥ r(h+1,n+h)−1 (BEFS 1989; July 2026 working report)
plus Radziszowski DS1 rev.18 (24 Apr 2026) lower bounds give
explicit two-gap bounds Δ_n+Δ_{n+1} ≥ 5,8,13,17,22,27,35,39,46,52,
60,66,73 for n=1..13 and three-gap bounds
Δ_n+Δ_{n+1}+Δ_{n+2} ≥ 17,24,35,48,58,72,91,101,127,138,147,158
for n=1..12. The three-gap bounds beat summing Δ_m≥4m−4 for
n=7..12 (e.g. Δ12+Δ13+Δ14≥158 vs 144); the two-gap bounds do not
beat the per-gap sum in range, stated honestly. Diagonal enclosures
q4∈[43/18,23/9], q5∈[51/23,160/43], Δ5∈[56,117]. Two further rows
(Δ17+Δ18≥108, Δ18+Δ19≥111) are conditional on the unrefereed
Nov 2026 claim r(3,19)≥109, r(3,20)≥112 and are labelled as such.
#812 remains open; finite partial table only, no prize. This is a
compilation/corollary of cited bounds, not a new Ramsey bound.

**Verification.** verify.py: table arithmetic from cited DS1 bounds
as exact fractions; r(3,3)=6 by exhaustive enumeration of all 2^15
colourings of K6 plus C5 witness; Paley-17 no monochromatic K4;
blue-join of explicit (3,4)-good circulant C8(1,4) and (3,3)-good
C5 colourings giving r(3,6)≥14; negative controls. Cited Ramsey
bounds are inputs, not re-proved. Adversarial self-audit only.
Clean-copy PASS.

**Prior work / novelty.** July 2026 working report on #812 declared
(transfer lemma, asymptotics, limsup q_n≥√2) — not untouched, lemma
not claimed new. Searches 2026-12-25 located no Erdős Problem a Day
submission on #812 and no December 2026 Zenodo/preprint claim
specifically for #812. OEIS A059442 b-file/Links checked 2026-12-25.
Novelty search-based, not a priority proof.

**Repository.** https://github.com/davidbp87-droid/erdos-812-ramsey-gap-windows (commit dcf2ac4)

Signed: David Balsa <davidbp87@gmail.com>
AI disclosure: Muse Spark 1.3 assisted with the mathematics, code,
verification and text.
Consent to submit: yes.
Checked personally by David: no.
Peer review: none.
