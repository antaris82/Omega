# Protected register provenance on the actual Ω Response carrier

The attached revision replaces the preceding `GenesisDRPProtectedBridge.lean`;
it keeps the same original detector, register sites, writer, and autonomous round.
It checks 13 new public theorems and preserves the 14 earlier audited theorems.
No Mathlib, classical choice, or placeholders occur in the audited dependencies.
This is isolated native verification against the 3.0177 archive, with the
previous DRP overlay modules, not a full build or production integration.

## Exact provenance counterexample for energy readout

In either chosen register, write (Y_j) for the actual inlet modes and (X_j)
for its output modes. With (V) the existing combined advance and (W=V^2G)
the existing protected round (writer (G)), there are two preparations:

- The selected detector-bank phase packet is initially dark in both register
  cuts. After round one it becomes (X_2+X_3) in the chosen register.
- The distinct precursor (Y_1-Y_0) is initially dark in both register cuts
  and in the original binary output/inlet and foreign cuts. The original
  mixed step acts identically on the whole inlet arm because it is on a
  disjoint senary child branch of the same node. The same (W) maps the
  precursor to (X_0-X_1) in round one, without the writer recording it.

The antisymmetric packet at age zero pairs to zero with the writer's
symmetric target (X_0+X_1), so the second round does not send it back into the
detector. Both packets then advance two slots per round, with identical
energies in both fixed cuts at **every** round, including round zero. The
occupied cut reads 2 in the unscaled convention after each positive round.
Thus no inference using only those two energy histories can tell whether
the record came through the writer or the register's own inlet.

## Exact coherent separator

For the fixed chosen cut (P), the additional test
(langle Px,V,Pxangle) reads (+1) for the written packet and (-1)
for the bypass packet at every positive round. It does not need the packet's
age: orthogonality leaves just one shared Haar mode in the one-step overlap.
The tested advance preserves this register sector. This is a distinction
available from a richer regional Response readout, not from either cut
energy, and not a universal provenance classifier for arbitrary inlet states.
Its physical availability and any finite primitive-word synthesis of the
writer or the coherent readout remain separate questions.

## Scope of the DRP inference

The counterexample does not disprove DRP. It refutes interpreting these
two energy traces alone as verified counts of detector-originated records
on a preparation class that includes the exhibited inlet. The constructive
phase test separates this pair. It does not provide a physically justified
general source class, a stationary event-rate law, an intrinsic restriction
excluding bypass inputs, or an account of why a single event occurs.
