# Phase 3.0045 — Genesis, Referenzorientierung, projektiver Transport

## Genesis und Geltung

Lean-Typentheorie, Listen, Wörter und Pfade sind die vorgelagerte konstruktive Grundlage. Omega ist konstruiert, nicht ontisch oder axiomatisch gegeben. Das Prädikat primitiv ist relativ zu Response. Die Pfeile diskret → kontinuierlich und statisch → dynamisch bezeichnen konstruktive Abhängigkeiten, nicht Ersetzung oder Zeitentwicklung. Der primitive Baum bleibt unverändert. Kontinuierliche/zyklische Response-Strukturen sind eigene Träger. Reduktionen auf endliche oder unendliche Arity-Ausschnitte müssen die globale Außenwirkung und Randbedingung berücksichtigen; eine Arity ist keine ontische Auswahl. Keine physikalische Identifikation.

Die Referenzorientierung ist explizit in der geordneten Konstruktion, nicht subtil und nicht durch einen zusätzlich ausgesuchten Vorzeichenparameter. Die Eindeutigkeit unter Ordnungskompatibilität ist jedoch keine Eindeutigkeit aus dem unmarkierten Baum. Alternative Orientierungen bleiben zulässig. Keine Identifikation der historischen lokalen J-Konstruktion mit dem globalen Haar-Pair-J ohne eigenständige Trägerbrücke.

## Bestand

- Foundation/Words/PrimitiveTree/UnaryPaths.lean und ListOps.lean; Foundation/FiniteTree/PrimitiveTree/FiniteWords.lean; GlobalOmega/Primitive/Rootless_F0_A0/PrimitiveOmegaCore.lean: OmegaNode, omegaStep_parent, omega_no_forward_cycle, omega_no_primitive_cycle. Das separat gewurzelte Wortmodell OmegaTree ist nicht OmegaNode.
- LocalStars/History/LocalStar/HistoryDuality.lean: histJ aus Kommutator geordneter Response-Operatoren; histJ_orient, histJ_opposite, histJ_orient_rev.
- Phase3_0007.PairedSeries: p3gTwice, p3gPairAddress, p3gRotateStreams, p3gBlockJ. Phase3_0008.PairSpace: p3hPairJ, p3hHermitian. Phase3_0013.OrderedPair: p3mOrderedCompatible, p3m_ordered_J_unique, explizite nichtnegative Vorwärtswirkung auf geraden Einheitsrichtungen.
- Phase3_0022.SignActions und SignedResponse: p3vSignedJ = Fσ J Fσ, Fσ = p3vDiagonal (p3vOddMask σ), involutive Isometrie; p3v_signed_forward und konstante Vorzeichen. Phase3_0030/0031 und Phase3_0036: Paaradressen, Trennung, Orthogonalität. Phase3_0044.ProjectiveDistance: D als Norm des Bestapproximationsrests. D ist Pseudometrik auf normierten Vektoren, Metrik auf Phasenquotient.

## Neue Kandidaten

HSσ(A,B) = h(Fσ A,Fσ B). Die komplexe Skalarwirkung mit Jσ verflicht mit Fσ. Dσ(A,B) = D(Fσ A,Fσ B) erfüllt auf Einheitsvektoren die Dreiecksungleichung und die Phasen-Nullrelation. Damit folgt mathematisch ein isometrischer Transport der Phasenquotienten; ein eigener alternativer Quotiententyp wird in diesem Delta nicht deklariert.

Festgehaltene Daten: Bei konstantem Vorzeichen bleibt D erhalten. Bei unterschiedlichen Bits i,j sei A=(u_{2i}+u_{2j})/√2, B=JA. E(A,A)=E(B,B)=1, E(A,B)=0, E(Jσ A,B)=(s_i+s_j)/2=0. Deshalb D(A,B)=0 und Dσ(A,B)=1. Dies klassifiziert die festgehaltenen normierten Daten: Dσ=D für alle solchen Paare genau dann, wenn σ konstant ist. Im Gegensatz dazu ist Dσ(Fσ A,Fσ B)=D(A,B) für jedes σ. Es handelt sich nicht um ein Verbot, keine Auszeichnung allein durch die Metrik und keinen Beweis physikalischer Verschiedenheit.

## Status

Host 3.0044: 1657 produktiv, 25 isoliert, alle 25 für die nächste Integration registriert. Tatsächlicher Merge N18/T275/V626, neue Hypothesenklasse p3asBall (Ballmitgliedschaft, kein Axiom). 18 neue öffentliche statische Kandidaten. Kein lokaler Lean-/Lake-Lauf. Die exakten Modellkontrollen ersetzen keinen Kernelbeweis. Rev48/196/289 und Gate NOT_READY unverändert.
