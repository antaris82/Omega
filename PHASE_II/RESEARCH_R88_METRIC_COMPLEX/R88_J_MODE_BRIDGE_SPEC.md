# R88D – Exakte Anschluss-Spezifikation (kein Lean-PASS)

## Träger und vorauszusetzende Sätze
- H_p = OmegaHaarNamedEnergyCompletion p (G546).
- J U := omegaHaarSpectralComplex p a d r U (G571).
- Voraussetzung h : OmegaHaarAngleMode p a d l U und hr : (r*r)*((1-l)*l)=1.
- G571 liefert J(J U) = -U nur auf den betreffenden U.
- G571 liefert J schiefadjungiert, G567 `omegaHaarSkewOperator_add` und `_scale` liefern Linearität; G554 liefert Module-Gesetze.

## Gesuchter Satz
Für W_(s,t) U := s•U + t•(J U) und dieselben, überall definierten linearen Operationen:

W_(s,t)(W_(s,t) U) = (s*s + -(t*t))•U + (t*s+s*t)•(J U).

Der Beweis setzt J²U=-U ein und ist nur für diesen U; **nicht** J²=-I auf ganz H_p. Mit der R87C-Paaridentität folgt
W_(S(z))² U = a•U + |b|•(J U), falls U die expliziten G571-Moden-/Normierungsprämissen erfüllt.

Keine Aussage über die vektorielle Interpretation aller Operatoren, keine globale komplexe Struktur, keine Wahl eines Vorzeichens des Imaginärteils. Zu prüfen: exakte module laws für r169Frame, `omegaHaarCompletion_add`, G567 und Quaternion-/Frame-Konventionen.
