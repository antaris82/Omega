GenesisRationalQuotientStability.lean (Claude host contribution, not part of the delivered 3.0182 tree).
Compiled against the fresh 3.0182 integration (0181 integrated) with Lean 4.35.0: 18 public declarations,
axioms only [propext, Quot.sound] or [Quot.sound]; no warnings (compile.log, P4.log).
M1 t := 1/2 instead of 7/12 (t^2 = 1/4 < 1/3): rejected, decide refutes 1/3 <= 1/4.
M2 common part S not removed (claims 5/12 E(x) <= E(Q_a x) + E(Q_d x); false on the common blind space): rejected (unification).
Rejection of a mutant is not a refutation.

Suggested placement: PHASE_III/Phase3_0183/GenesisRationalQuotientStability.lean (module Phase3_0183.GenesisRationalQuotientStability),
imports Phase3_0181.GenesisComplementReconstruction, Phase3_0180.GenesisResponseComplementAtlas,
RESEARCH_R247_GLOBAL_ORDER.R247_ResponseOrder. Named targets: all 18 #print axioms lines.
Main results:
  ffq_quotient_bound_core          generic: 0 <= l <= t^2, t > 0  =>  (1-t) E(x - E1(P_a x)) <= E(Q_a x) + E(Q_d x)
  ffq_r249_lambda_le_third         native: r249Lambda b d k <= 1/3 for b < d (from r249C_lambda_closed)
  ff_r249_quotient_five_twelfths   all crossed R249 pairs: coefficient 1 - 7/12 = 5/12
