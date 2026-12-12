# Rev36 – gezielter Host- und mathematischer Prüflauf

1. Bytegleichheit aller 1.467 Rev35-Mathematikmodule und korrigierter G762-Hash `2737c382...` gegen Hostpatch.
2. G763: exakte Signaturen aus G745/G750/G762; korrektes `r35PositiveTrace_iff_sigmaOne_lifting`. Ist nur LPO erforderlich, ohne implizites Σ₁-Prinzip?
3. G764: fünf Syntaxkonstruktoren, alle Induktionsziele und Verknüpfungen über `r31PairIndex`; keine falsche Repräsentantenwahl; keine Behauptung unendlicher Quantorentiefe.
4. G765: die Orientierung von `Iff` und die Auswahldaten prüfen; zeigt keiner der Sätze die bedingte Σ₁-Präsentation ohne die passende Voraussetzung?
5. `bash PHASE_II/REV36/check_host.sh`; die Module einzeln vorab. Audit: alle 14 Sätze, keine `sorryAx`, keine `Classical.choice`, nur `propext`/`Quot.sound`.
6. Bei Compilerproblemen ausschließlich minimalen Sourcepatch und korrespondierende Manifest-/Registry-/Inventarhashes liefern. Kein Kernel-PASS ohne tatsächlich ausgeführten Build.
