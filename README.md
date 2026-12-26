# Erdős Problem #812 — explicit finite window bounds for Ramsey gaps

> **Correction / citation update (2026-12-26).** Corrections (submission gp38w9): n=1 lies outside the range of the lemma (the numbers themselves are correct), and R(6)≤160 comes from Table Ib (not Tables Ia/Ib (R(6)≤160 is from Table Ib; see correction above)). Wording below is corrected accordingly; the n=1 row must not be presented as covered by the lemma. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


**Result class: finite partial result only (explicit table). Problem
#812 remains open. No complete solution, no prize.**

## Statement

Let \(R(n)=r(n,n)\) be the diagonal Ramsey number,
\(\Delta_n=R(n+1)-R(n)\), \(q_n=R(n+1)/R(n)\). #812 asks: is
\(q_n\ge1+c\) for some \(c>0\) and all large \(n\)? Is
\(\Delta_n\gg n^2\)?

## What is proved here

Using the fixed-window transfer lemma (Burr–Erdős–Faudree–Schelp
1989; reproved in the July 2026 working report, declared below)

\[
R(n+h)-R(n)\ \ge\ r(h+1,n+h)-1\qquad(n\ge2,\ h\ge1),
\]

together with the off-diagonal lower bounds in Radziszowski's
*Small Ramsey Numbers*, Dynamic Survey DS1 revision 18
(24 April 2026), Tables Ia/Ib (R(6)≤160 is from Table Ib; see correction above), we obtain the following explicit finite
bounds. **This is a compilation/corollary of cited bounds, not a new
Ramsey bound**; its content is the explicit window table, which the
July report (asymptotic form only) does not tabulate.

Two-gap windows \(\Delta_n+\Delta_{n+1}\ge r(3,n+2)-1\):

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bound | 5 | 8 | 13 | 17 | 22 | 27 | 35 | 39 | 46 | 52 | 60 | 66 | 73 |

Three-gap windows \(\Delta_n+\Delta_{n+1}+\Delta_{n+2}\ge r(4,n+3)-1\):

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bound | 17 | 24 | 35 | 48 | 58 | 72 | 91 | 101 | 127 | 138 | 147 | 158 |

Honest comparison with summing the per-gap bound
\(\Delta_m\ge4m-4\) over the window: the two-gap table does **not**
beat the per-gap sum anywhere in \(2\le n\le13\) (the
\(r(3,t)\asymp t^2/\log t\) growth wins only later), while the
three-gap table beats it for \(7\le n\le12\); e.g. at \(n=12\),
\(\Delta_{12}+\Delta_{13}+\Delta_{14}\ge158\) against
\(44+48+52=144\) from per-gap bounds alone, so some gap in that
window is at least \(\lceil158/3\rceil=53\). The usable bound in
each window is the maximum of the two.

Diagonal enclosures from DS1 rev.18 (\(R(4)=18\),
\(43\le R(5)\le46\), \(102\le R(6)\le160\)):
\(q_4\in[43/18,\,23/9]\), \(q_5\in[51/23,\,160/43]\),
\(\Delta_5\in[56,117]\).

Conditional on the unrefereed November 2026 claim
\(r(3,19)\ge109\), \(r(3,20)\ge112\) (Schippers, 26 Nov 2026,
declared, not checked here): \(\Delta_{17}+\Delta_{18}\ge108\) and
\(\Delta_{18}+\Delta_{19}\ge111\). These two rows are explicitly
conditional and are not part of the unconditional table.

## Transfer lemma (proof sketch)

For \(1\le h\le t-2\), blue-join an \((m,t-h)\)-good colouring on
\(r(m,t-h)-1\) vertices with an \((m,h+1)\)-good colouring on
\(r(m,h+1)-1\) vertices (all cross edges blue): no red \(K_m\) (it
would lie in one part), and a blue clique uses at most \(t-h-1\)
vertices of the first part and \(h\) of the second. Hence
\(r(m,t)\ge r(m,t-h)+r(m,h+1)-1\). Put \(m=t=n+h\) and use
monotonicity/symmetry. Full details: July 2026 working report §1.

## Verification (`verify.py`)

- Table arithmetic recomputed from the cited DS1 lower bounds
  (\(r(3,l)\), \(l=3..15\); \(r(4,l)\), \(l=4..15\); diagonal bounds),
  including BEFS comparisons and ratio/gap enclosures as exact
  fractions.
- Exhaustive enumeration of all \(2^{15}\) colourings of \(K_6\):
  every one has a monochromatic triangle; C5 colouring of \(K_5\)
  has none, so \(r(3,3)=6\) is checked from scratch. Exact values
  beyond this are cited DS1 inputs.
- Paley-17 colouring has no monochromatic \(K_4\) (\(R(4)\ge18\)).
- Blue-join mechanism checked concretely: a \((3,4)\)-good colouring
  on 8 vertices blue-joined with a \((3,3)\)-good colouring on 5
  gives a \((3,6)\)-good colouring on 13 vertices (\(r(3,6)\ge14\)).
- Negative controls: tampered bound and wrong window index detected.

Adversarial self-audit only (no independent reviewer). The cited
Ramsey lower bounds themselves are **not** re-proved here; they are
inputs from DS1 rev.18 (exact values \(r(3,l)\), \(l\le9\),
\(r(4,4)=18\), \(r(4,5)=25\); other entries are published lower
bounds). Clean-copy: `python3 verify.py`.

## Novelty / prior work (checked 2026-12-25)

- Erdős Problem a Day working report on #812, 2026-07-27
  (https://www.erdosproblemaday.com/report/812): transfer lemma,
  asymptotic window bounds, \(\limsup q_n\ge\sqrt2\), finite
  certificates \(r(3,3),r(3,4)\), Paley-17. Declared; **#812 is not
  untouched**, and the lemma/asymptotics are not claimed as new here.
- No Erdős Problem a Day submission on #812 and no December 2026
  Zenodo/preprint claim specifically for #812 were located in
  searches on 2026-12-25. Search-based statement, not a priority proof.
- Radziszowski DS1 rev.18 (24 April 2026) for all Ramsey bounds used
  unconditionally. Schippers November 2026 \(r(3,19)\) claim declared
  as unrefereed input for two conditional rows only.
- OEIS A059442 (Ramsey numbers array) checked 2026-12-25: b-file is
  synthesized from the sequence entry; Links include Radziszowski
  DS1 and erdosproblems.com/77,78,87,545,986 (no #812 link seen).
  No OEIS sequence for \(\Delta_n\) or \(q_n\) located.
- December 2026 Ramsey preprints located (Draganić–Sudakov sparse
  Ramsey; Ramsey multiplicities) do not address #812's pointwise
  ratio/gap questions. The general problem remains open: window sums
  do not control distribution among terms (July report §5 surrogate).

## Files

- `verify.py` — table arithmetic + finite certificates + controls
- `SUBMISSION.md` — prepared submission text (not sent)

## Authorship / disclosure

Prepared for David Balsa <davidbp87@gmail.com> with AI assistance
(Muse Spark 1.3). David has not personally checked the mathematics;
no peer review. Consent to submit: yes.
