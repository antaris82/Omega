# CNNA 3.0142 independent attack: a protected channel is not a provenance record

## Scope and evidence

This review uses the actual carrier and the scattering identities of the combined four-ary circuit L=T U W. It is not a replacement model. Let h=x0 be the held unit, i0=x(-1) and ik=L^(-k)i0. With c=4/5, d=3/5 and r_j the orthonormal emitted vectors, the previously derived relations are
```
Lh = c h + d r_1,     Li_0 = -d h + c r_1,
Li_(k+1) = i_k,       Lr_j = r_(j+1).
```
Here h and the i_k are initially O-dark, O r_j=r_j, and OH as well as OH plus the held line are forward invariant. The complete concrete four-ary circuit still has the kernel-integration obligations listed by the 3.0142 archive. The new isolated Lean file uses the actual named completion, with explicit port, linear-readout and orthogonality hypotheses. Its 14 audited theorems use only propext and/or Quot.sound against built CNNA 3.0125 imports. The 2,479 exact rational checks are separate. No canonical source files were changed; no new full build was run. Completed-space estimates below are analytical.

## 1. Exact output collision on the actual carrier

Use the normalized upstream state
```
f = (3 i0 + 2 i1 + i2 + i3 + i4)/4.
```
Its norm squared is (9+4+1+1+1)/16=1. It is orthogonal to h, and both inputs have zero initial O. Nevertheless
```
O L f = (3/4)c r_1 = (3/5)r_1 = O L h.
```
Equality is of energy-carrier vectors, not only one outcome weight. Thus even a phase-sensitive readout or an additional operation confined to this output section has identical input for the two preparations, provided any added work modes have the same initialization. Later full observations could distinguish them; the claim concerns the data available when this entry is made. For an isolated n-th arrival cohort the problem repeats: the held amplitude is d c^(n-1), while i_(n-1) arrives with c. Scale the latter by (d/c)c^(n-1), and use i_n as a noninterfering filler to normalize. They agree on the n-th arrival vector, not on all earlier arrivals when n>1. This is a carrier identity and introduces no event rule.

## 2. Optimal finite-horizon origin test versus a permanent false entry

These results also apply after an arbitrary fixed reversible downstream processing V preserving O and fixing O-perp pointwise, using the new step V L. More generally, assume unitarity, O forward invariant, h perpendicular to O, and Lh=c h+d r with r in O. In this case h plus OH is forward invariant; its outgoing r is orthogonal to L OH as a consequence of unitarity. Put v_n=O L^n h=L^n h-c^n h and p_n=||v_n||^2=1-c^(2n).

1. At a known step n, any effect A with 0<=A<=O that reads h with weight beta_n has some normalized, initially O-dark input orthogonal to h yielding at least beta_n c^(2n)/p_n. The witness is z_n=(c^n h-L^(-n)h)/sqrt(p_n). Its outgoing vector is c^n v_n/sqrt(p_n). The matched effect onto v_n/sqrt(p_n) is sharp: the genuine weight is p_n and the worst false weight is c^(2n), because L^(-n)(v_n/sqrt(p_n)) has squared overlap p_n with h. This is an analysis-window-specific algebraic effect, not a protected permanent record or a primitive implementation.
2. Now require one fixed effect A to record persistently, e.g. L* A L>=A. Set beta_horizon=<L^ell h,A L^ell h>. For every requested silent delay m and every k>=1 define
```
eta_(m,k) = [L^(-(m+k))h - c^k L^(-m)h] / sqrt(1-c^(2k)).
```
This unit input is orthogonal to the held line and has zero held and O readings through step m: after m it is explicitly orthogonal to h and O, and that subspace is backward invariant. At step m+k+ell its inner product in modulus with L^ell h is exactly sqrt(1-c^(2k)). The two pure-state quadratic readings for any positive contraction therefore differ by at most c^k (diagonalize the difference of the two rank-one operators; its nonzero eigenvalues are +c^k and -c^k). The false input can thus read at least beta_horizon-c^k and, if the effect is persistent, retains at least that weight later. Increasing k makes the difference arbitrarily small. For a genuine limiting weight beta, the supremum of the false persistent weights over any such delayed class is at least beta.

The two statements are compatible. Predetermining a late analysis horizon can give accurate provenance for that horizon. It does not give a single permanent, false-entry-free reading at arbitrary later times, because later coherent inputs can imitate the accepted state. The proof does not rule out controlled preparations or a time-dependent test with an independently specified start; it does rule out solving unrestricted provenance by better downstream processing of this autonomous hold/emission mechanism.

## 3. Why an extra tag cannot simply be appended to the old gate

Suppose an enlarged output in the same energy space replaces r_1 by different unit labels r_H and r_I, both orthogonal to h, while keeping the two old columns in the advertised form:
```
h  -> c h + d r_H,
i0 -> -d h + c r_I.
```
The pairing between the columns is cd(<r_H,r_I>-1). Reversibility (pair preservation) forces the labels to be identical. Protected distinct tags would require modifying the coherent two-column gate, providing an additional compensating branch, or restricting admissible coherent preparations. For orthogonal tags at the same outgoing amplitudes the old coherent weight contrast disappears: the normalized in-phase and opposite-phase inputs gave 49/50 and 1/50, whereas their tagged weights are 1/2 and 1/2. The largest change of outgoing weight on this two-dimensional input plane is exactly 12/25 for orthogonal tags. The Lean module checks the overlap and tag equality obstruction on the named carrier, independently of a probability interpretation.

## 4. A channel can be protected using only existing emitted modes

Let S be the closed span of r_j for j>=1 and K the closed span of all L^m r_1 for integer m. The projection P_S is forward invariant within O. It is the **least** invariant projection in O whose range contains the first emitted unit r_1. It detects the initialized holding orbit with weight 1-c^(2n) and is exactly silent on the reducing complement K-perp, including arrivals from the other orthogonal wandering directions in D=O-L O L*. On this promise class there is return-free, distinguishable and persistent encoding. The same-channel upstream states i_k are in K and are not separated. This uses the selected hold, not a declaration that all Ω modes naturally form particle species or detector states.

A finite-horizon effect is built from existing primitive words. For the jth mode conjugate its three-letter binary root-shell sign by the transported version of the 66-letter converter T; this gives R_j=2|r_j><r_j|-I in at most 135 primitive factors by re-anchoring its cuts (no extra geometric transport operations counted in the sign). The signs commute since the r_j are orthogonal. Their product for j=1..N is (-1)^N(I-2K_N), with K_N the projection onto the first N lines. Reading this sign gives K_N exactly; this is a finite effect, not a claim that a projective instrument is supplied by the sign word itself. For the initialized holding orbit K_N agrees with P_S through step N, but thereafter gives c^(2(n-N))(1-c^(2N)). The limit K_N -> P_S is strong and the norm error is 1 at each finite N. This is not a general obstruction to all other norm approximations or to all possible other encodings.

A concrete next coupling must act **before** the shared port, state clearly what coherent gate it changes and where the additional preparation lives, and check stability of its selected record algebra. A physical single event is still not an implication of the orthogonal weight decomposition.
