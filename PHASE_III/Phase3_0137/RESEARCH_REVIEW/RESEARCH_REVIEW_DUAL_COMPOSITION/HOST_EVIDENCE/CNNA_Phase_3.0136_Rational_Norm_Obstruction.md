# CNNA 3.0136: the rational q=8 norm obstruction is independent of label symmetry

**Scope.** Rational harmonic Response contrasts on the actual named carrier, not a substituted edge count. This note strengthens the Walsh/translation-specific test in the Octonion & Independence review. It draws on the existing R249 energy pairing in the checksum-verified Octonion Independence review (SHA-256 6dffc8a85de80766b9d12bbdd89e6e703f9119abe44d0940b52a269660ed6e4f) and does not add Lean modules.

## Actual rational pairings

Let T be the seven-dimensional space of rational balanced amplitudes at an actual octary Response Haar block. Write h(x,y)=Σ_(c=0)^7 x_c y_c. In the rational basis e_i−e_0 (1≤i≤7) the Gram matrix of h is I_7+11^T, hence det(h)=8. The exact theorem `r249_block_pair_same` says that the harmonic Response block has energy pairing h_resp=(7/8)h at this arity. The uniform boundary probability pairing at the root block is h_bd=(1/8)h. This is the lowest mean-free DtN rate 7: h_resp=7 h_bd, an existing energy/mean-square comparison, not a tacit identification. Thus the relevant square classes of the rational Gram determinants are

| pairing on T | determinant in the displayed basis | rational square class |
|---|---:|---:|
| Unscaled sibling edge energy | 8 | 2 |
| Actual harmonic Response energy | 8(7/8)^7 | 7 |
| Normalized boundary mean-square | 8(1/8)^7 | 1 |

A rational basis transform multiplies any determinant by a rational square. So these three pairings are not rationally isometric. The real isometric normalization between the edge-contrast and harmonic blocks does not establish a rational isometry on these rational forms.

## A symmetry-free obstruction

Extend T by a longitudinal unit e orthogonal to T and of length one. Suppose there is *any* rational bilinear unital multiplication for which the specified eight-dimensional positive quadratic norm N is multiplicative. There is no assumption of label symmetry, alternativity, Walsh multiplication, or an existing octonion classification.

Pick a nonzero x orthogonal to e, and write G for the Gram matrix of N and L_x for left multiplication by x. Polarize N((e+t x)y)=N(e+t x)N(y) and compare the coefficient of t. This gives G L_x+L_x^T G=0. Multiplicativity also yields L_x^T G L_x=N(x)G, so det(L_x)^2=N(x)^8 and L_x is nonsingular. Since G is positive definite, det(G)>0. The rational nonsingular alternating matrix G L_x has positive square determinant (e.g. reduce the alternating form by rational basis change to 2×2 blocks). It follows that det(L_x)>0 and therefore det(L_x)=N(x)^4, itself a rational square. Dividing det(G L_x) by det(L_x) shows that det(G) must be a rational square.

Adjoining the unit of length one does not change the transverse determinant. Both the unscaled edge and the *actual* harmonic Response choices are therefore impossible, even if every label symmetry is abandoned. The obstruction is not present for the normalized boundary pairing. This does not exclude a positive real product or the rational split Zorn construction on its own different paired carrier.

## Exact scalar classification for the octary comparison family

For a positive rational t, the transverse norm t h (with a unit of length one orthogonal to it) admits such a rational composition product if and only if 8t is a rational square. Necessity follows from det(t h)=8t^7. For sufficiency, the seven nonconstant Walsh characters then have the common rational norm sqrt(8t) and are mutually orthogonal. Their normalized basis, together with the unit, transfers the signed rational multiplication already checked in the Octonion & Independence review. This proves existence for those scaled metrics, not uniqueness or an intrinsic choice of product.

In particular, converting the harmonic metric to boundary mean-square divides by seven. The factor already occurs in the actual DtN relation, but choosing to preserve boundary mean-square instead of Response energy is a substantive change of pairing. The raw octary harmonic form can be made rationally orthonormal over Q(sqrt(7)); any extension in which the full proposed norm is a composition norm must already make 7 a square by the determinant proof. The analogous edge factor is sqrt(2). This explains why the two rational carriers cannot be silently identified.

**Next test.** Determine whether the actual coupled elimination, or a dual metric constructed from it, selects an invariant pairing rather than merely admitting rescaled comparisons. Do not equate normalization with a physical choice of compact or split multiplication.
