# H-CONTINUUM — primary-source reading ledger

Access date 2026-12-02. These works are comparison references, not imported proof dependencies. Bibliographic dates refer to original publication, not scan upload dates. Statements are limited to the inspected material.

| Source | Inspected portion and use | Limitation |
|---|---|---|
| E. Bishop, *Foundations of Constructive Analysis*, McGraw-Hill (1967), https://books.google.com/books?id=o2mmAAAAIAAJ | Bibliographic record; foundational approach. | Full book not inspected. No specific theorem attributed to the book here. |
| D. S. Bridges, *Locating Ax, where A is a subspace of B(H)*, LMCS 10(2:9), 2014, https://doi.org/10.2168/LMCS-10(2:9)2014; https://arxiv.org/abs/1404.6956 | Author's abstract and text on locatedness, §2 and concluding counterexample. Constructive projection existence has extra conditions. | PDF screenshot request failed; textual extraction and publisher page available. No assumption that its operator-image theorem applies to CNNA. |
| P. E. T. Jorgensen, E. P. J. Pearse, *A Hilbert space approach to effective resistance metric*, arXiv:0906.2535v3 (2009), https://arxiv.org/pdf/0906.2535 | Def. 1.1 (finite total conductance), Defs. 1.10–1.11, Lemma 1.12, Thm. 1.13, p. 5 screenshot verified. Royden decomposition and finite-support/harmonic comparison. | General Ω unit-conductance infinite-degree vertex violates their total-conductance hypothesis. Compare selected sectors and boundary convention only. |
| A. Haar, *Zur Theorie der orthogonalen Funktionensysteme*, Erste Mitteilung, Math. Ann. 69 (1910), 331–371, https://doi.org/10.1007/BF01456326; https://history-of-approximation-theory.com/fpapers/haar1910.pdf | Original scan located; reference for orthogonal interval systems. | Bibliographic/scan lookup only; no completeness or convergence theorem used without separate proof. Haar basis and Haar measure are distinct. |
| A. N. Kolmogorov, *Grundbegriffe der Wahrscheinlichkeitsrechnung* (1933), English translation *Foundations of the Theory of Probability*, https://www.york.ac.uk/depts/maths/histstat/kolmogorov_foundations.pdf | Ch. III §4, pp. 28–31: cylinders, compatible finite distributions, extension. Screenshot pp. 30–31 checked. | No full measure extension imported. Finite consistency is not itself a Lean proof of σ-additivity. |
| A. M. Gleason, *Measures on the Closed Subspaces of a Hilbert Space*, J. Math. Mech. 6 (1957), 885–893, https://doi.org/10.1512/iumj.1957.6.56050; https://mathweb.ucsd.edu/~nwallach/gleasonq.pdf | Intro p. 885 screenshot, Thm. 4.1 pp. 892–893 text. Squared projection norm gives measures; classification under separability, dimension >=3, additivity. | CT-03 proves the direct construction only, not the converse classification or physical Born rule. |
| C. A. Fuchs, J. van de Graaf, *Cryptographic distinguishability measures for quantum-mechanical states*, IEEE TIT 45 (1999), 1216–1227, https://doi.org/10.1109/18.761271; https://arxiv.org/abs/quant-ph/9712042 | Original author abstract: comparison of distinguishability measures. | No trace distance theorem imported; CT-03 uses its own elementary projection/energy argument. |
| A. G. Schubert, *A Bit from Nothing: Information Access and Measurement Backaction in a Dynamical Reference*, v1 posted 2026-12-02, https://www.preprints.org/manuscript/202612.0199 | Author's abstract: fixed-resolution record, Gaussian position marginal, mutual information and kinetic backaction. | Not peer-reviewed. Abstract checked in this round; specific manuscript inequalities not independently validated here. Motivation, not proof input. |
| Lean core reference, https://lean-lang.org/doc/api/Init/Classical.html and https://lean-lang.org/doc/reference/latest/Axioms/ | `Classical.em`, `Classical.axiomOfChoice`, axiom accounting. | Current online API is not the pinned installed toolchain. Verify on host Lean 4.35.0 before claiming a compiled wrapper. |

## 3.0089 additions and arithmetic scope

- John Pearson and Jean Bellissard, *Noncommutative Riemannian Geometry and Diffusion on Ultrametric Cantor Sets*, arXiv:0802.1336 (2008), published J. Noncommut. Geom. 3 (2009), 447–480, DOI 10.4171/jncg/43. https://arxiv.org/abs/0802.1336 and https://doi.org/10.4171/jncg/43. Original author abstract and publication metadata checked 2026-12-02. It constructs spectral triples on ultrametric Cantor sets; comparison requires the actual metric, carrier, weights and operator, not merely a geometric series. No identity of its Dirac zeta with the CNNA Haar energy operator is asserted.
- NIST DLMF §§25.2(i), 25.11(i) (reference, not primary research): https://dlmf.nist.gov/25.2 and https://dlmf.nist.gov/25.11. The Hurwitz series and recurrence identify the inverse-square tail, while the Riemann Euler product requires a prime index and Re(t)>1. These definitions are comparison targets, not imported premises. Accessed 2026-12-02.
- Palle Jorgensen and Erin Pearse, arXiv:0906.2535, reference retained above. The finite-conductance hypothesis matters: only the selected finite-degree sector with the specified incoming boundary can be compared directly. Do not infer the result for all primitive children.

### Ultrametric comparison, 3.0090

- S. V. Kozyrev, Wavelet theory as p-adic spectral analysis, Izv. Math. 66(2), 367–376 (2002), DOI 10.1070/IM2002v066n02ABEH000381, https://arxiv.org/abs/math-ph/0012019 .
- S. V. Kozyrev and A. Yu. Khrennikov, Pseudodifferential operators on ultrametric spaces and ultrametric wavelets, Izv. Math. 69(5), 989–1003 (2005), https://arxiv.org/abs/math-ph/0412062 .
- S. V. Kozyrev, Wavelets and spectral analysis of ultrametric pseudodifferential operators, Sb. Math. 198(1), 97–116 (2007), https://doi.org/10.1070/SM2007v198n01ABEH003830 .
- DLMF 25.11.1, defining series: https://dlmf.nist.gov/25.11.E1 .

Author abstracts and publication metadata verified; full mathematical operator comparison not yet performed. No equality of eigenvalues or carriers inferred from wavelet terminology.

## 3.0100 — detector response and thermal comparison

Accessed publisher HTML on 2026-12-03. Arnold Neumaier, *The Born Rule—100 Years Ago and Today*, Entropy 27 (2025), 415, https://doi.org/10.3390/e27040415, section 3: operational detector response and positive operator families. Arnold Neumaier and Thomas Stör, *Measurement in a Laplacian Quantum Universe*, Entropy 28(11) (2026), 1265, https://doi.org/10.3390/e28111265, MI1/MI2: concrete localized detector events and a reduced stochastic process with DRP mean rates remain open model requirements. The CNNA comparison concerns algebraic response weights and explicit approximation bounds only. No detector rate, physical intensity, collapse, stochastic frequency or thermal equilibrium principle is imported. These are references, not proof dependencies.

Phase 3.0114 comparison (publisher HTML accessed 2026-12-04): DOI 10.3390/e28111265, section 2.5, distinguishes the abstract state from the density-operator representation for a standard system and normal state, and emphasizes the potential nonautonomy of an open subsystem. This motivates the exact algebraic state-restriction comparison in `PHASE_III/Phase3_0114/RESEARCH_FINDINGS.md`. No identification of CNNA states with physical thermal states, or of response weights with detector frequencies, follows from the reference.


Editorial verification (2026-12-11): Neumaier, A., & Stör, T. (2026). Measurement in a Laplacian Quantum Universe. *Entropy, 28*(11), 1265. https://doi.org/10.3390/e28111265. Publisher HTML, §§4.2–4.5: the detector response principle (DRP) is part of the detector definition; the theorem gives a quantum measure for detectors meeting the conditions. The remaining model obligation is not closed by this definition. CNNA compares derived energy/response structures, not an already demonstrated detector mean-rate law. The 2025 single-author reference above is distinct.


## Constructive reverse mathematics

Accessed 2026-12-12. These references establish the existing context for the logic thread; they are not dependencies of the native proofs.

| Source | Inspected material and comparison limit |
|---|---|
| D. Bridges and F. Richman, *Varieties of Constructive Mathematics*, Cambridge University Press (1987), https://doi.org/10.1017/CBO9780511565663 | Publisher metadata and preface; full book not inspected. Background on varieties of constructive mathematics; no exact theorem attribution based on metadata. |
| M. Mandelkern, *Limited Omniscience and the Bolzano-Weierstrass Principle*, Bull. London Math. Soc. 20 (1988), 319–320, https://doi.org/10.1112/blms/20.4.319; author scan https://www.zianet.com/mandelkern/mandelkern_bwp.pdf | Original theorem, p. 319 (page image inspected): LPO, bounded monotone convergence and Bolzano–Weierstrass among equivalent principles in Bishop's setting. Compare the precise constructive sequence and choice contracts before transferring the converses to native CNNA. |
| H. Ishihara, *Constructive Reverse Mathematics: Compactness Properties*, in *From Sets and Types to Topology and Analysis*, Oxford University Press (2005), pp. 245–267, https://academic.oup.com/book/5354/chapter-abstract/148155757 | Publisher search abstract and bibliographic record only; direct full chapter access unavailable. Relevant to compactness and formal foundations. |
| H. Diener, *Constructive Reverse Mathematics*, arXiv:1804.05495v3 (2020; first posted 2018), https://arxiv.org/abs/1804.05495 | Original PDF §1.2.1, Proposition 1.2.1, printed p. 13 (page image inspected): real trichotomy, bounded monotone convergence and other LPO equivalents. The proof of some equivalences uses unique choice. The native `TreeR.zeroOrApart_iff_lpo` reconstructs a familiar logical result in its own carrier; `TreeR.lpo_of_bmc` is a scoped one-way implication, not a claim of a new general LPO equivalence. |

The question specific to CNNA is the construction and comparison of actual ray, real, cut, energy and observation interfaces. A standard reduction does not become novel by recoding it. Conversely, a known abstract identity does not settle the originality of a concrete construction or its relation to another carrier. The full literature comparison and foundational translation remain open.

## Abbreviations and reading conventions

| Abbreviation | Meaning and scope |
|---|---|
| CNNA | ComplemeNt Net Architecture |
| Ω | Primitive rootless graph (not the operator network or a physical manifold) |
| DtN | Dirichlet-to-Neumann response |
| DRP | Detector response principle; see Neumaier (2025), Neumaier & Stör (2026) above |
| LPO / WLPO | Limited / weak limited principle of omniscience; explicit logical principles, not native axioms |
| MP | Markov's principle in constructive logic; in Neumaier & Stör §4 it instead labels the derivation of persistence |
| BMC / LUB | Bounded monotone convergence / least upper bound; exact native formulation matters |
| POVM | Positive operator-valued measure; an operational comparison, not automatically physical frequencies |
| T / V | Actual kernel type / value dependencies, distinct from source import or editorial relationships |
| H-CONTINUUM / H-HILBERT | Main-thread identifiers for continuum comparison and represented Haar energy |
| FR | Future research record identifier |
| RSS | Resident set size, used only in host resource measurements |

The symbol `p` may denote actual arity in analytic formulas, whereas some native anchor indices use arity `b+2`. Follow the precise signatures, not the notation alone. In particular MP in the logical thread must not be confused with the paper's label MP for persistence.
