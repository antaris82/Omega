# Rev22 – gewöhnliche Permutationsobstruktion

Rev21 ist hostbestätigt (1560 Jobs, 4 Module, 23 Hauptsätze, 31 Konstanten, erlaubte Axiome). Die vier Quellen bleiben unverändert. B11.1, B02.1 und P31.1 sowie die Dreieralphabet-Trennung sind integriert im dokumentierten Geltungsbereich. Die bedingte Fan-Beschränktheitsaussage setzt FanPrinciple voraus; kein unbedingtes Fan-Prinzip.

B34.1: `LocalStar.TransverseAlternatingObstruction` formuliert die Obstruktion für den vorhandenen Nullsummenraum auf beliebigem `Child b`. Die bilineare Abbildung ist als beliebiges Objekt quantifiziert. Ihr Ziel ist der volle Kinderkoordinatenraum, nicht nur der Nullsummenraum. Für jede Zielkoordinate h spannen e_i−e_h den Quellraum. Die Transposition (ij) fixiert h und vertauscht die Eingänge; Alternierung erzwingt Nullität an h. Ausnahmen i=h,j=h,i=j folgen unmittelbar. Keine Orientierungs- oder Framewahl. Der Satz für alle Transpositionen impliziert die Aussage für alle Permutationen. Keine Behauptung über getwistete Zielwirkungen, Charakteristik zwei oder die gesamte Response-Algebra. 

Sechs öffentliche Hauptsätze, fünf private Beweishilfen, keine neue Arithmetik. Wiederverwendung von `lincomb`, `lincomb_inS`, `sumC`, `delta_perm`, `CPerm.swap`, `eq_zero_of_eq_neg`. Neuer Lean-Entwurf, Kernelprüfung offen. B35.1 wird separat von Claude bearbeitet.

Exakte unabhängige Rangrechnung über die feste Standardbasis: für b=0,…,7 jeweils voller Spaltenrang, insgesamt 3486 Gleichungen und 210 Unbekannte über die acht getrennten Systeme. Charakteristik-zwei-Gegenprobe bestanden. Kein universeller Lean-Nachweis durch die Rechnung.
