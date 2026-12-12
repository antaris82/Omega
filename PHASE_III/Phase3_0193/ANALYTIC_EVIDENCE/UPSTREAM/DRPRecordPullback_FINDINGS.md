# Pulling the actual protected registers back to the Ω source

## Construction

On the completed named Ω energy carrier, write W_k for k repetitions of the existing protected round. Each round is the register writer followed by two advances. Each advance is the mixed-arity sector step followed by the three existing lateral operations. The adjoint is an explicit recipe: reverse the register swaps, reverse the lateral directions in reverse order, and swap the two cuts in the mixed response step. No source-specific inverse is built into this recipe. The native pairing proves that the resulting operator is W_k^*, and the known isometry gives W_k^* W_k = I for the binary-source construction. No right-inverse identity is needed.

For the existing physical-model comparison, the quantities of interest are the actual fixed regional Response projections P_L and P_R. The pulled effects are

    F_i(n) = W_(4+n)^* P_i W_(4+n).

Their full sesquilinear analogue on the native real carrier is the identity B(x,F_i y)=B(P_i W x,P_i W y), with no discrete outcomes or probabilities assumed; in particular B(x,F_i x) is exactly the observed energy. Positivity holds on the global carrier, not just on the calibrated span.

## Exact native result on the calibrated preparations

For the coherent source-only preparation X(a,b), both output registers are initially dark. After four rounds and at any later age, projecting onto the left register yields W_(4+n) X(a,0), and projecting onto the right register yields W_(4+n) X(0,b). These are vector identities, not merely equalities of energies. Therefore on the actual source span,

    F_L(n) X(a,b) = X(a,0),
    F_R(n) X(a,b) = X(0,b).

Both recovered vectors are still initially dark at both register cuts. The two recovered source components add to the original X(a,b) and are orthogonal, even when the two pulled effects are taken at different later ages. Their energies are G a² and G b². Thus the pulled effects distinguish signed components and are complementary sharp coordinate projections on this calibrated span, without a measurement postulate. This also supplies an age-independent operator recipe for identifying the optimal counterpulse of the previous result: take the negative of the chosen pulled component. The word “chosen” matters here. Both components can be recovered; the recipe does not choose which to cancel.

## Scope and next test

The preparation family already contains the coherent mixed input with genuinely blank registers. This is a witness for this Ω construction and not a universal superposability claim about laboratory preparations. The proof does not synthesize the full protected round from a finite word of primitive sector reflections (the existing lateral limits and writer swaps are used). Nor does it prove that an externally specified pulled projection is an autonomous selection operation. The unresolved question is whether any independently justified production mechanism selects one branch while respecting or modifying the hypotheses of the simultaneous-record obstruction. This isolates what would have to be added to the existing reversible, information-preserving construction.
