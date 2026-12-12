# R225 – P55-Komplexifizierung, echte Eigenprojektoren auf dem Bildträger

## Stand und Umfang

- **R224 (Host):** 4/4 nach `dsimp only` vor dem `rw` kernelgeprüft, `[propext, Quot.sound]`; im R225-Forschungsquelltext bytegleich zum Host-Fix. Die Hostlog-ZIP bleibt außerhalb des Vollprojekts.
- **R225 (hier):** **Hostgeprüfter Forschungsstand** mit 6 Lean-Theoremen und Definitionen, einschließlich tatsächlicher injektiver Einbettung `r225P55Lift` in `R180ComplexVector o`. Keine `.lake`-Bibliothek ergänzt; der aktuelle Kernelgraph bleibt deshalb für seine produktive Modulmenge korrekt.
- `J_C` wirkt diagonal auf beiden reellen P55-Komponenten; `i_ext` ist die von `Run2B05.externalScalar` bereits vorgesehene äußere Multiplikation mit `i`. Diese Gleichheit ist auf der Einbettung noch gesondert zu formalisieren.

## Exakt nachgerechnete Mathematik, noch keine neuen Lean-Projektorsätze

Mit c=(x,y,s,t), wobei (x,y) die reale und (s,t) die imaginäre P55-Komponente sind, gilt

    J_C(x,y,s,t)=(-y,x,-t,s)
    i_ext(x,y,s,t)=(-s,-t,x,y)

und die Kandidaten für die Eigenprojektoren auf dem **eingebetteten vier-reellen-Koordinatenträger** sind

    P+(c)=1/2*(x-t, y+s, s+y, t-x)
    P-(c)=1/2*(x+t, y-s, s-y, t+x).

Für diese beiden Projektoren wurden exakt mit SymPy nachgerechnet:

    P+²=P+, P-²=P-, P++P-=I, P+P-=0;
    J_C P+=i_ext P+, J_C P-=-i_ext P-;
    H(P+X,Y)=H(X,P+Y), H(P-X,Y)=H(X,P-Y);
    H(P+X,P-Y)=0.

Die komplexe hermitesche Paarung ist auf der P55-Ebene **E(U)-mal** die Standard-Hermitesch-Paarung mit **konjugiert-linearer erster Variable**. Der positive Energiefaktor wird **nicht** auf E(U)=1 normalisiert. In konstruktiver Logik folgt aus U≠0 kein universeller positiver Apartness-Zeuge für E(U); keine Inverse wird vorausgesetzt.

Die beiden koordinierten Eigenvektoren c+=(1,0,0,-1) und c-=(1,0,0,1) sind verschieden von null, weil ihr erster Teil U_o≠0 ist. Sie haben die Eigenwerte +i beziehungsweise -i. Jeder Bildraum ist eine komplexe Dimension (unter der üblichen, hier explizit koordinierten Skalarmultiplikation).

**Wichtig:** Der globale R225Jdiag-Operator ist *kein* globaler komplexer Operator mit J²=-I; seine Quadrat-/Projektoreigenschaften gelten derzeit ausschließlich auf dem Bild von `r225P55Lift`. Eine universelle P±-Formel auf dem ganzen `R180ComplexVector` wäre unbegründet. Der originale historische J-Operator und die Lorentzform sind separat.

## Tatsächliche Host-Beweispflichten

1. `r225_P55_Jdiag_coordinates`, `r225_P55_Jcoords_square`.
2. `r225_P55_lift_injective` ohne Auswahl, aus G572/G590/P55.
3. `r225_P55_Jdiag_square_on_lift`.
4. `r225_P55_plus_eigen_coordinates`, `r225_P55_minus_eigen_coordinates`.
5. Danach als nächste Module: P± idempotent und komplementär **auf dem Bildträger**, Gleichheit `i_ext = Run2B05.externalScalar (0,1)`, hermitesche Orthogonalität mit `Run2B05.externalHermitian`, Nichttrivialität beider Bilder.
6. Erst anschließend die Frage nach **mindestens zwei kompatiblen intrinsischen Modenebenen** mit unterschiedlichen reellen Winkel-Eigenwerten; ohne diese Untersuchung ist ±i lediglich die generische Komplexifizierung einer einzelnen reellen J-Ebene.

### Hostlauf

    bash PHASE_II/RESEARCH_R225_P55_SPECTRAL_IDEMPOTENTS/host_check_R225.sh /tmp/cnna_r225_spectrum

**Erkenntnisstatus:** R224 vom Nutzerhost kernelgeprüft, R225-Koordinatensätze 6/6 isoliert hostgeprüft nach Entfernen der überflüssigen Taktik; redaktionell/linterbereinigte Fassung in R226 zur gemeinsamen Nachprüfung; Projektoralgebra rechnerisch exakt geprüft, keine neuen Kernelbehauptungen. Keine überholten Graphen, doppelten Archive oder alten Hostlogs in das ZIP übernommen.
