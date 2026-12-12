# Shared-mode detector research — 3.0156

## Scope and evidence

The three input reviews supply the initial disjoint-station onset, the shared three-letter round and a protected one-shot capture. Their original isolated Lean audits do not certify the native ports. All new or changed files are locally unelaborated. The active numerical certificate data use TreeZ, the existing QStar step and the fixed-scale trace bridge from 3.0155; TreeN supplies counts and indices. The existing p3psWord and actual Response carrier are retained. The candidate namespace stays Phase3_0154 because recovery has not yet passed. No original archive or alternate Dot source tree is carried.

## Exact analysis of the common round

Let the coordinate order be (e0,eL,eR,PiL,PiR), with e modes orthonormal, Pi norm squared 1/6, <e0,PiL>=1/12, <e0,PiR>=-1/12, <eL,PiL>=<eR,PiR>=1/6 and other cross terms zero. These pairings use the existing R249 profile relations and disjoint cuts in ExteriorCutBank. The Gram matrix is positive definite (Schur complement, or exact leading principal minors). ExteriorCoordinates.p3exStepQ supplies the three step maps; the word is [outerL,outerR,base]. Its column-action matrix is

```
 2/3 -1/3  1/3 -1/6  1/6
-1/3  1/3    0 -1/3    0
 1/3    0  1/3    0 -1/3
   1    2    0    1    0
  -1    0    2    0    1
```

Each step preserves the actual Gram form. The detector rows are (0,1,0,1/6,0) and (0,0,1,0,1/6); their common kernel in this five-dimensional family is exactly x=a e0+b hL+c hR, hL=eL-6PiL, hR=eR-6PiR. This is a finite-dimensional statement, not a classification of the entire global dark space. The initial energy is a^2+5b^2+5c^2-ab+ac = (9/10)a^2+5(b-a/10)^2+5(c+a/10)^2. The first detector amplitudes are -a/6+5b/3 and a/6+5c/3. Hence the exact difference between (5/9) times initial energy and summed detector energy is a^2/2. For nonzero x the efficiency is at most 5/9; equality iff a=0, including exclusive hL or hR. Both channels can be nonzero. No probability law is used.

The next readout rows on (a,b,c) are (-1/2,19/9,1/9), (1/2,1/9,19/9), followed by (-2/3,53/54,17/54), (2/3,17/54,53/54). Each side's three-row observability matrix has determinant 5/108. A nonzero initially doubly dark state in this family cannot keep either side dark in all three rounds; (10,1,26) makes the left side dark for two rounds. This is a statement about repeated T, not repeated capture. The two Dot sign preparations (10,1,1) and (10,-1,-1) have equal energies 110, inner product 90, first selected energy 100/9 (fraction 10/99). Their normalized overlap is 9/11. A pair-preserving transformation cannot perfectly discriminate them into globally orthogonal full records. If both have equal selected-record energy fraction w in mutually orthogonal readout subspaces with no cross contribution, the residuals must carry overlap 9/11, so w<=2/11 by Cauchy-Schwarz. This does not forbid partial exclusive readout. A deterministic symmetric law acting on a fully exchange-invariant initial state cannot create unequal exchange-related readouts. Real relative sign is not thermalization or an event probability.

## Repeatable capture and shift — proof on actual packet geometry

Use T=the shared round, C=ffCaptureTwo, L=p3csStep, r_n=p3csEmitted z n and A=L C T. C has 39 route reflections followed by the established translation and two 66-reflection converters. L has five reflections, a translation and a 66-reflection converter. Thus a macrostep has 245 primitive reflections and two translations; no claim of minimality. It is the same chosen word at every macrostep, not a law uniquely determined by Omega.

For n>=1, r_n is a quaternary packet at the all-left address of length n+2 by p3pp_emission_packet. The local cuts of T and the route in C are at the root or its left child with local paths [], [left], [right], [left,left], [left,right] (forward paths 00 and 10 for the outer cuts). All are at depth <=3. Every all-left outer cut contains the packet, giving identity by p3cs_packet_cut and nested-up. Every right-diverging cut is disjoint from the packet by the sibling disjointness and downward monotonicity of edge disjointness, giving negation. For each binary containing cut V, use p3cs_packet_shadow: the base projection of any packet vector is a scalar times the local Haar mode y_w. By nested-down, Vx=V P_base x; by the seed's containment, V y_w=y_w. Thus Vx=P_base x and its reflection is R_base. All three actions preserve the packet class: identity trivially, negation via scaling, R_base via the difference of the original packet and a scaled Haar seed. Hence the classification remains valid at every prefix. The exact word inventory is 12 identity, 14 negation and 16 base reflection letters. Negation and base reflection commute and are involutions. The 42-letter composite is identity on the packet. No assertion about r_0 is needed.

The translation in C sends r_n to r_{n+1} by p3cs_T_transport, p3cs_mode_transport and p3cs_spine_succ. The two converter anchors are the length-two and length-three all-left addresses; both are strict ancestors of this shifted packet for n>=1. p3pp_actual_converter_passes fixes it. L then shifts once more by p3cs_actual_shift. Therefore A r_n=r_{n+2} for n>=1. Every step preserves the global pair. ff_capture_two_seed and p3cs_actual_shift send the right input readout mode to +/-r_1 and the left to +/-r_2 after capture/shift. For arbitrary x, the two squared pairings with r_1,r_2 after A are exactly the two squared pairings of T x with the respective detector modes; capture signs cancel in energy.

For n>=1, <r_{n+2},Ax>=<Ar_n,Ax>=<r_n,x>. Repetition gives exact retention of the first readout in the odd and even slots, and of every subsequent readout at its corresponding age. These address sets are disjoint, unlike the original one-step two-slot construction. In a compatible Hilbert realization their closed spans yield two fixed orthogonal projections that distinguish isolated right/left labels without age metadata. This is a label distinction, not a proof of two spatially local banks, or of absence of unrelated initial background in those spans. The two native modules SharedRecordAutonomousTail and SharedRecordAutonomous encode the actual packet proof and fixed-word pair/entry/shift/age arguments. They are unelaborated candidates, not a host result.

## A finite energy budget and a relaxation consequence

Let q_b(j) be the actual readout amplitude <e_b,T A^j x> at macrostep j, and take a finite history of N macrosteps. At A^N x the corresponding squared amplitudes occupy the orthogonal emitted modes with indices 1+2(N-1-j) and 2+2(N-1-j). This follows by the entry and shift identities and does not require the initial record tail to be empty; interpretation as newly written records assumes the intended initial preparation. The finite Bessel inequality (subtract the orthogonal projection onto these finitely many unit vectors and use nonnegative residual energy) gives

    sum_{j=0}^{N-1} sum_b |q_b(j)|^2 <= ||x||^2.

This is an analytic consequence for the actual fixed word, conditional on its packet proof and the compatible positive Hilbert realization. Every finite sum is bounded; in the classical real completion the nonnegative summands tend to zero. This supplies regional relaxation by export of record energy under a reversible global law, not monotonicity at each step, finite-time exhaustion, thermal equilibrium, a Gibbs/KMS state or entropy production. The finite Bessel and limit bridge have not been formalized in this round.

## Limits and next decisive attacks

- The original shared T alone is not the autonomous capture A. A chosen periodic composite avoids switching after the first result; selection of a physical interaction law is still open.
- A stores earlier values and distinguishes channels, but later both sides can have records. A one-sided first readout is not an exclusive global event. No observer, point particle, stochastic selection or Born weights have been assumed or proved.
- Full native port of the incoming detector material is staged, no inherited kernel status. First validate ExteriorTrace/Clear/FixedScale, then native endpoints and capture dependencies, then the autonomous tail and macrostep; do not treat a partial guard as a full PASS.
- The unrestricted O(d) exact primitive packet-routing question remains open. The station-bank obstruction in SHARED_BANK_BOTTLENECK applies only to its specified compression architecture; this detector result does not resolve that complexity question.
- Existing release gate NOT_READY remains; the 0149--0153 actual host binder data are now merged into the existing registry. The historic kernel graph plus the actual overlay is the effective current graph; old chain hashes are not rewritten. Global release and semantic premise validators remain pending.

## Reproduction

`python3 -B CHECK_SHARED_DETECTOR.py` verifies the exact Gram and response matrices, sharp bound, determinants, overlap, all 24 native shared trace rows and literal word schedule classification at 128 depths. Its log is included. This is an independent exact check, not an elaboration test. `DETECTOR_PROVENANCE.json` records input archives and source hashes.
