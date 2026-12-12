# Finite-horizon loading: sharp optimality on the Ω-Response carrier

## Result and domain

Use the same autonomous mixed-arity Ω port as in GenesisDRPMatchedLoading. The admissible sources in this theorem are arbitrary finite signed trains of length N in its actual geometric inlet, with the mouth, transverse memory, and output bank initially empty. A trailing zero is used to align the terminal mouth. It contributes no energy. The first step merely moves the leading pulse into the mouth.

Let c be the port's self-amplitude and I the actual incident Response energy. At the endpoint the complement of the full geometric readout of the port holds at most (1-c^(2N)) I. At least c^(2N) I is already in the visible output. The matched train from the previous module attains both bounds. For the binary/ternary port the unavoidable emitted fraction is (9/16)^N, for every waveform restricted to this inlet and horizon.

## Why the extremizer appears

The endpoint memory of an arbitrary train, starting empty, is a pairing against an actual inlet vector. That vector has coefficients -2 c^(N-1-j) on the orthogonal inlet modes; each coefficient is determined by the transfer recurrence, not a basis fit. Its squared energy multiplied by the transverse energy factor equals 1-c^(2N). Cauchy–Schwarz on the named Ω-Response energy completion then bounds the stored energy. The previous explicit matched pulse construction yields equality. Global conservation and the exact complementary projection give the emitted-energy lower bound.

## What this does not prove

This rules out a better pulse shape at fixed length for this port and source class. It does not rule out a different Ω coupling, multiple inlet channels, already correlated source/medium preparations, or nonlinear effective observables. It neither creates a stable dark reserve nor turns the quadratic energy split into an event law. No physical time, threshold, resets, or probabilistic source distribution were introduced.

Targeted Lean 4.35.0 check against the available 3.0177 source baseline with detached DRP dependency modules. No production integration or full project build is claimed.
