# R55 – Formale Ergebnisse, Grenzziehungen und tatsächliche Prüfstände

## I. Hostbestätigte bestehende Ergebnisse (nicht neu ausgeführt)

1. `Rootless_F0_A0.PrimitiveOmegaCore.omega_no_primitive_cycle`: der primitive Ω-Graph besitzt keinen primitiven Graphzyklus. **Bestehender kernelgeprüfter Satz**, unveränderte Quelle.
2. `LocalStar.FTree.starTree_center_elim`: Für einen tatsächlichen endlichen `FTree.starTree` mit mindestens einem Kind und zwei verschiedenen Blättern hat die durch Mittelpunktelimination entstehende `dtnMat` den Eintrag `-inv (natCast b)`. Der gleichgewichtete Fall `b=3` liefert alle drei Kopplungen des effektiven Dreiecks. Die primitive Sternstruktur bleibt azyklisch. `LocalStar.FTree.twoStar_clique` und `LocalStar.K3_eq_freeResp` sind weitere **bereits bestehende** Schur-/Response-Verknüpfungen.
3. `Rootless_Global.G741LabelledDtNReconstruction.r197DtN_agreement_iff_terminal_distances`: Unter `NodupL` und injektiven Realisierungen ist Gleichheit gelabelter endlicher DtN-Einträge äquivalent zur Gleichheit der tatsächlichen **primitiven Ω-Terminaldistanzen**. Keine Identifikation von primitive-edge und effective-response graph.
4. `LocalStar.Cliff.r54GeneratedCover_kernel`, `_kernel_two_elements`, `r54GeneratedCover_surjective`, `r54GeneratedCoverSection_mul` und `_right_inverse`: **Extern hostgeprüft** aus der konkreten R54C-Datei, `propext`/`Quot.sound`. Erzeugte Clifford-Potenzquotientengruppen, nicht vollständiges Spin der gesamten orthogonalen Gruppe.
5. `LocalStar.Rootless.r54_global_pinned_complete_of_choice`: **Extern hostgeprüft**, `TreeR.ChoiceNN → r51GlobalPinnedStrongComplete p`; nicht implizit dieselbe Aussage für den benannten Haar-Träger. `r54_ambient_fifth_and_nontrivial` ist ebenfalls extern hostgeprüft, mit markiertem Response-Träger.

## II. Neue Lean-Kandidaten – noch kein Kernel-PASS

| Datei | Präzise Aussage | Benutzte Quelle | Nicht bewiesen |
|---|---|---|---|
| `R55PB01DepthNoDigits.lean` | `Child`-Kopfwahl kann unter `q≥2` nicht durch `DepthClass` faktorisiert werden | `DepthQuotient.cls_sound`, `Child.first_ne_second` | allgemeine Ziffer-/Residuenstruktur PB05/06 |
| `R55PB04CylinderEntourages.lean` | Reflexiv, symmetrisch, transitiv, absteigende Stufen, punktgetrennt | `Ray.prefixAt_succ`, `Ray.eq_of_prefixAt` | totale ultrametrische Randmetrik oder sequentielle Kompaktheit |
| `R55PB11DistanceToResponse.lean` | injektive Relabellierung **mit vorausgesetzter tatsächlicher Ω-Distanzerhaltung** liefert Gleichheit der beiden gelabelten DtN-Daten | `G741.r197DtN_agreement_iff_terminal_distances` | Distanzerhaltung einer arithmetischen Einheit als neue Ω-Wirkung; G173-DtN-Listenpermutation |

Die drei Dateien enthalten keine `sorry`/`admit`/`native_decide` und besitzen vollständige Satz- bzw. Beweisskripte. **Statische Proof-Inspektion ist kein Kerneltest.** `lake`/`lean` sind hier nicht installiert.

## III. Exakt gerechnete endliche Modelle, nicht CNNA-G173-Kernel

`TESTS/exact_layer_tests.py` prüft mit rationaler Ganzzahlarithmetik unabhängig:

- 1000 positive/gewichtete Stern-Energiekonfigurationen (`E_eff = UᵀΛU = Σ_{i<j} g_i g_j/G (u_i-u_j)²`);
- 150720 Paartests endlicher unit-multiplizierter Restklassen (Erhaltung der ersten verschiedenen Basis-q-Ziffer);
- 4032 Paarvergleiche zur 4-adischen/2-adischen endlichen Bewertungsabschätzung;
- Inkompatibilität von Hauptblock des vollen Dreistern-DtN (`-1/3`) und neu minimiertem Zweiterminal-DtN (`-1/2`).

**Kein Test beweist die nicht durchgeführte Übergabe auf die globale `omegaFiniteDtNMatrix`.**

## IV. Zentrale ungelöste Trägerübergänge

- Die als endlicher FTree bereits bewiesene Stern-DtN-Klique benötigt zur **globalen** Aussage einen tatsächlichen Omega-Stern-Chart mit Erhaltung der primitiven Einheitskanten, Terminalmenge, Energiefunktion und endlicher G173-Matrix. Existenz eines Charts allein beweist nicht alle Response-Operator-Identitäten.
- `G548.omegaHaarCompletion_complete_of_named` ist bedingt bewiesen, wenn für **jede Indexposition** ein gemeinsamer benannter Cauchyvertreter geliefert ist. Die nötige globale Vertreterfolge folgt nicht unmittelbar aus dem definierten `TreeR.ChoiceNN` (`TreeN`-Wahl), und `TreeR.SequenceLifting` betrifft skalare `TreeR`-Quotienten. Allgemeine starke Vollständigkeit der benannten Haar-Klassen bleibt offen.
- PB05/PB06: Konstruktive Modulo-`q^n`-Ringstruktur und Digit-Übertragsberechnung müssen im eigenen `TreeZ`-Fundament hergeleitet werden. Kein Import eines fremden `ZMod` in den Primärbeweis.
- PB13: selbst eine endliche nichtskalare DtN-Charakterzerlegung liefert keine Dirichlet-L-Funktion, Eulerproduktgleichung oder Nullstellenrelation.

## V. Stärkster nächster Formalisierungsschritt

**Zuerst:** Die drei kleinen PB01/PB04/PB11-Dateien mit Lean 4.35.0 prüfen; danach den bereits globalen Ω-Terminalabstand aus G45 und G259 auf einen wirklichen gewählten Stern reduzieren und die primitive Schur-FTree-G173-Kommutativität beweisen. Erst nach dieser Brücke darf man den endlichen FTree-Zykel als einen konkreten G173-Ω-Responsezykel bezeichnen. Parallel separat die gemeinsame Quotientenvertreterfolge für `OmegaHaarNamedEnergyCompletion` untersuchen.
