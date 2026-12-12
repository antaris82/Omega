# CNNA independent delta: two-step coherent labels on the existing carrier

## Scope

Read against Phase 3.0142 Arrival Multiplicity and the previous protected-record independent review. Write L=T U W for the existing global four-ary circuit, h for the held unit, i_k for its orthonormal incoming ladder, and r_j for its orthonormal emitted ladder. Use c=4/5 and d=3/5. Its analytical endpoint relations are
```
Lh=c h+d r1,   Li0=-d h+c r1,   Li_(k+1)=i_k,   Lr_j=r_(j+1).
```
The finite conclusions below use these identities on the actual named Response carrier. The nine detached Lean 4.35.0 proofs in TwoStepLabels.lean check the two-step endpoint algebra and midpoint hold pairing on that carrier with explicit linearity and port hypotheses (only propext and Quot.sound). The full concrete four-ary circuit is not newly kernel-certified. The analytical closures, family-level operator readout and m-block generalization below are not Lean results. The exact test contains 2,160 rational checks. No change was made to production or to the physical assumptions.

## 1. Two genuinely distinct labels with the old hold still present

Write sigma=sqrt(1+c²) and define incoming units b=(i0-c i1)/sigma and g=(c i0+i1)/sigma. Define outgoing units H_0=(c r1+r2)/sigma and J_0=(-r1+c r2)/sigma. These are orthonormal on each side. The existing dynamics gives, without a new reflection generator,
```
L² h = (16/25)h + (sqrt(369)/25) H_0,
L² g = -(sqrt(369)/25)h + (16/25) H_0,
L² b = J_0.
```
The second equation follows either by expansion or unitarity inside the three-dimensional input-to-output cell. Thus the original one-cell tag obstruction is not contradicted: the protected label is obtained for a coherent pre-merge two-slot input, not by painting distinct labels onto the two unchanged columns.

The translated pairs H_j and J_j (replace r1,r2 by r_(2j+1),r_(2j+2)) lie in the same no-return space OH. Their closed spans are orthogonal and separately forward invariant under L². The two fixed projections are permanent labels at every L² endpoint. For initialized h the retained energy after n such steps is (256/625)^n, and the H label reads its complement. For initialized b, J reads one after its arrival and forever at L² endpoints. The bypass input bank consists of the orthogonal translates (i_(2j)-c i_(2j+1))/sigma. A restricted initial condition making H a valid label for the hold is therefore vanishing guard coefficient c a_(2j)+a_(2j+1) in every incoming block. This is a linear preparation/access constraint, not a stochastic rule. Arbitrary incoming vectors can still populate the guard g and imitate the H label.

One L² application contains the two actual applications of L, hence at most 142 primitive reflections and two occurrences of the existing geometric U. They are not mutually inverse or identity padding: the squared hold and two output slots differ from the one-step map. Neither a physical clock nor an intrinsic choice of the double-step phase is asserted.

## 2. Readout from the existing algebra, not a detector instrument

In the orthonormal basis (r1,r2), the two effect matrices are
```
P_H = [[16,20],[20,25]]/41,
P_J = [[25,-20],[-20,16]]/41.
```
The off-diagonal operator is available from the existing primitive-generated Response algebra on the actual carrier. For an adjacent prepared pair at addresses j,j+1, the translated converters T_j and T_(j+1) obey T_(j+1)x_j=x_j and T_j r_(j+1)=r_(j+1), by the established own-axis shadow and downstream translated-front identities. Thus A=T_j T_(j+1) maps (x_j,x_(j+1)) to (r_j,r_(j+1)). Conjugate the known adjacent five-reflection W by A to obtain C. Its two-column restriction is the existing 3/5,4/5 reflection matrix, so P_(r_j) C P_(r_(j+1))=(4/5)|r_j><r_(j+1)| with the earlier sign convention. Diagonal projections come from the conjugated binary shell signs. This constructs both finite-cell label effects by actual algebraic combinations (at most 269 primitive factors for C before compression). Finite sums are algebraic; the entire fixed label projection is a strong orthogonal sum. No exact single-word implementation of either effect, no norm convergence of those finite sums, and no physical projective instrument are claimed.

## 3. The pairing cadence is a real limitation

At the intermediate L step the normalized bypass has held weight 9/41. It is not a native-step bypass in the sense of avoiding the held line at each intermediate instant. Its H-label weight on the first odd step is 256/1681, and on every later odd step it is 881/1681, before becoming zero again at the corresponding even endpoints. Indeed, after n>=2 native steps its outgoing vector is (-r_(n-1)+c r_n)/sigma. Therefore the selected label is not monotone for L.

There is also a native-step obstruction independent of these particular label projections. Let A be a positive effect supported in O. If A is silent on b at every L step, it kills the projected b orbit, since zero of a positive quadratic form means membership in its null space. The first output is c r1/sigma and the following outputs have nonzero coefficient c on each newest r_n, with only r_(n-1) behind it. Their linear span is dense in the full selected outgoing scalar lane. Consequently A must kill that lane and is silent on the held preparation too. If A is L-monotone, silence already required at all even endpoints implies silence at the odd steps as well. A genuine native-step protected label needs a different coupling or a derived additional phase, not just better numerical precision.

## 4. General finite-block structural statement

For any m>=2, L^m gives an isometric map from span(h,i0,...,i_(m-1)) onto span(h,r1,...,r_m). With a=c^m and q=sqrt(1-a²), the held output defines H=(L^m h-a h)/q and the unique incoming guard line is generated by G=(a h-L^(-m)h)/q. Then L^m G=-q h+aH. The orthogonal complement of G in the m-dimensional incoming block is mapped isometrically onto the orthogonal complement of H in the m-dimensional emitted block. Under block translations this yields m-1 usable bypass labels, all on the same carrier, and still one incoming guard direction per block that can imitate the hold. The m=2 basis above is the first nontrivial case. This identifies precisely which part is a constructive label and which part is a choice of sampling phase and preparation class.
