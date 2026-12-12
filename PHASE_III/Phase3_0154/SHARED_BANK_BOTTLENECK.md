# Shared ancestor channel: attenuation and a fixed-bank obstruction

Status: analytic deduction on the compatible real Hilbert realization; no new kernel theorem. It uses `ff_cross_adjoint`/`ff_cross_project_on_base` (native candidates), `r249_eta_cons`, `r249_eta_norm`, `r249_norm_closed`, `r249_profile_self` and `r248CEnergy`. All candidate bridges must pass the native host run. No additional response carrier or number foundation is introduced.

## Exact channel norm

Use forward addresses. Fix a binary split a and take the two complete antichains `a0s`, `a1t` with `|s|=|t|=n`, each of cardinality d=2^n. At each anchor choose a strictly wider finite cut Q_u with actual width f_u>2. Distinct station ranges are orthogonal because the anchors are incomparable. Let E_L and E_R denote the orthogonal sums of these ranges. Let P be the global binary projection at the common base, R_P=2P-I. The cross-station factorization in NATIVE_PORT_REPORT gives

    Q_v R_P Q_u = 2 gamma_a d^(-2) |Pi_v><Pi_u|,
    gamma_a = -(2 + 4^(-|a|))/3.

The profile norm squared is c(f)=(f-2)/(4(f-1)) by `r249_profile_self` and `r248CEnergy`. In particular c(4)=1/6 and c(f)<1/4 for every finite f. Define L=sum_u Pi_u/d and R=sum_v Pi_v/d. Orthogonality yields

    E_R R_P E_L = 2 gamma_a |R><L|,
    ||E_R R_P E_L|| = ||E_R R_P E_L||_1
      = 2 |gamma_a| sqrt((sum_u c(f_u))(sum_v c(f_v)))/d^2
      < |gamma_a|/(2d) <= 1/(2d).

Here ||.||_1 is the trace/nuclear norm, equal to operator norm for a rank-one map. For a common width f on both banks the exact value is 2 |gamma_a| c(f)/d; at width four it is |gamma_a|/(3d). Thus collecting all the stationary leaf channels does not remove their attenuation. This statement remains true for independently chosen finite widths at every station; it does not assert that every primitive cut is such a station.

## A restricted architecture cannot give a linear exact shortcut

Fix E=E_L+E_R and consider a sequence of contractions on E. Each step is either block diagonal relative to E_L/E_R or a compressed base reflection E R_P E (possibly interleaved with arbitrary block-diagonal contractions). The same proof allows any inter-bank step whose directed cross block has nuclear norm bounded by kappa. Fix a d-dimensional initial packet F contained in E_L and let V_j be the product restricted to F. Then ||V_j||<=1. With X_j=E_R V_j, the block recurrence gives

    X_j = E_R T_j E_R X_(j-1) + E_R T_j E_L V_(j-1).

Hence ||X_j||_1 <= ||X_(j-1)||_1 + kappa on an inter-bank step, and no increase on a block-diagonal step. Since X_0=0, after r inter-bank steps ||X_m||_1<=r kappa. If the desired isometry C:F->E_R is approximated with operator error <= eps<1, all d singular values of X_m are at least 1-eps; therefore

    r kappa >= d(1-eps).

For fixed balanced leaf banks with arbitrary finite widths this requires r>2 d^2(1-eps); for uniform width four it requires r>=3 d^2(1-eps)/|gamma_a|. In particular exact transfer would require quadratically many shared-reflection calls in this restricted architecture. This is a necessary bound, not an existence result. Compressing after a reflection is not itself a primitive reflection and may lose energy. Even allowing arbitrary norm-contractive control inside each bank cannot improve the bound.

## Scope and consequence for the grand attack

The result does **not** bound arbitrary primitive Omega words. In particular a genuine global reflection need not preserve E, so an uncompressed word may carry amplitudes in its complement. Moving anchors toward the split, temporarily storing amplitude in shallower profiles, or allowing a wider family of intermediate directions evades the fixed-bank argument. The exact O(d log d) buffer synthesis is not contradicted: it changes anchors and is not constrained to this compressed two-bank architecture. Rank-one capacity alone permits O(d), but the shared *stationary deep* channel is too weak. The decisive next problem is to construct or rule out a moving-bank schedule with controlled cumulative cross-station capacity and exact marker clearance, rather than trying to increase width at the same deep anchors. An unrestricted O(d) upper bound or superlinear lower bound is still open.

CHECK_SHARED_BANK.py checks the derived Gram entries and exact squared channel norms with rational arithmetic; it does not test the universal operator inequality on the CNNA carrier or certify a Lean proof.
