# CNNA – disziplinübergreifende Fadenklassifikation: redaktioneller Entwurf

**Status:** Datengestützter Redaktionsentwurf, nicht Astra-freigegeben. Alle Fadenziele sind existierende aktuelle Lean-Deklarationen, deren Rolle als *Endziel* noch inhaltlich zu bestätigen ist.

## Methodik und epistemische Grenze

- Substrat ist die Typentheorie mit den primitiven Datentypen; es wird nicht als einzelner Forschungsfaden gezählt.
- Ein Disziplinfeld ist eine redaktionelle Einteilung. Komplexe überlappen und nehmen Fäden in Haupt-/Nebenrollen auf.
- Faden ↔ Zielsatz ist Vorschlag, auch wenn der Satz im Lean-Environment vorhanden ist. Dies ist keine mathematische Äquivalenzbehauptung.
- Ein Unterfaden kann mehr als einen Elternkontext benutzen; `teil_von` ist nur eine primäre Navigationshierarchie, nicht exklusive Mitgliedschaft.
- Graphbasierte `benutzt`-/`kreuzt`-Kanten belegen ausschließlich syntaktische Vorkommen; `analog_kandidat` ist eine offene Hypothese.
- Bewiesene Intra-/Interdisziplinarität lässt sich aus Disziplinetiketten nicht mathematisch ableiten: sie bezeichnen Betrachtungsfelder.

## Disziplinen

- **D-LOG** – Konstruktive Logik und Auswahltheorie
- **D-TYP** – Typentheorie, Formalsysteme und Präsentationen
- **D-WORT** – Kombinatorik von Wörtern, Listen und endlichen Strukturen
- **D-NUM** – Zahlentheorie und Zahlengenesis
- **D-ANAL** – Konstruktive Analysis und Vervollständigung
- **D-BAUM** – Graphen, Bäume und Endräume
- **D-NETZ** – Netzwerktheorie, Response und Variationsrechnung
- **D-RAND** – Randwertprobleme, DtN, Green und Kapazität
- **D-ALG** – Algebra und nichtassoziative Strukturen
- **D-FORM** – Bilinearformen, quadratische Formen und Signaturen
- **D-LIE** – Lie-Algebren, Symmetrie und Holonomie
- **D-OP** – Operatoren, Algebren und Funktionalanalysis
- **D-SPEK** – Spektraltheorie und nichtkommutative Geometrie
- **D-INFO** – Historie, Prozesse und Informationsrekonstruktion
- **D-PHYS** – Hypothetische physikalische Vergleichsprogramme
- **D-META** – Beweisarchitektur, Kanonizität und Audit

## Komplexe, Haupt- und Nebenfäden

### K-LOG – Konstruktive Entscheidung, Auswahl und Darstellbarkeit
Disziplinfelder: Konstruktive Logik und Auswahltheorie, Typentheorie, Formalsysteme und Präsentationen. Rollen gelten **nur in diesem Komplex**.

- **T01 (haupt)** – Typentheorie und logische Basis. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`, `LocalStar.Rootless.r31ModulusSelection_of_lpo_uniqueBinary`.
- **T06 (neben)** – Reelle Zahlen, Apartness und Vollständigkeit. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`, `TOField.seqEquiv_iff_bishop`.

### K-GENESIS – Grundlagen und intrinsische Zahlengenesis
Disziplinfelder: Typentheorie, Formalsysteme und Präsentationen, Zahlentheorie und Zahlengenesis, Kombinatorik von Wörtern, Listen und endlichen Strukturen. Rollen gelten **nur in diesem Komplex**.

- **T01 (neben)** – Typentheorie und logische Basis. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`, `LocalStar.Rootless.r31ModulusSelection_of_lpo_uniqueBinary`.
- **T02 (neben)** – Listen, Reihenfolge und Wiederholung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r195Cut_cross_zero_iff_disjoint`, `LocalStar.Rootless.r195Cut_idempotent_iff_nodup`.
- **T05 (haupt)** – Zahlengenesis und rationale Identität. Vorgeschlagene Zielsätze: `LocalStar.RatNF.canonicalFracProduct_represents`, `LocalStar.SymSep.swap01_no_equivariant_section`.
- **T06 (neben)** – Reelle Zahlen, Apartness und Vollständigkeit. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`, `TOField.seqEquiv_iff_bishop`.
- **T44 (neben)** – Gitter, diskrete Invarianten, Theta. Vorgeschlagene Zielsätze: `LocalStar.TransverseAlternating.r205Alternating_equivariant_zero`, `LocalStar.Rootless.r161OmegaShell_clifford_square`.
- **T60 (neben)** – Unabhängige lokale und globale Genesis. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteNonemptySelection_not_allSwaps`, `LocalStar.Rootless.omegaPrimitiveFreeResponse_const_unique`.

### K-WORT – Wortstruktur, freie Operationen und Präsentationen
Disziplinfelder: Kombinatorik von Wörtern, Listen und endlichen Strukturen, Typentheorie, Formalsysteme und Präsentationen. Rollen gelten **nur in diesem Komplex**.

- **T02 (haupt)** – Listen, Reihenfolge und Wiederholung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r195Cut_cross_zero_iff_disjoint`, `LocalStar.Rootless.r195Cut_idempotent_iff_nodup`.
- **T03 (haupt)** – Wortpräsentation und Normalformen. Vorgeschlagene Zielsätze: `LocalStar.Info.sameFibers_iff_factors_both`, `LocalStar.PresentedPrefix.r199Nonzero_profile_iff`.
- **T04 (haupt)** – Zählung, Kindalphabet, Verzweigung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteNonemptySelection_not_allSwaps`, `LocalStar.SymSep.swap01_no_equivariant_section`.
- **T10 (haupt)** – Wortverschiebung und Graduierung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r188ChartRel_unique`, `LocalStar.PrefixPartial.below_unique_max`.
- **T64 (neben)** – Präfixoperatoren und rekonstruierbare Baumrelationen. Vorgeschlagene Zielsätze: `LocalStar.PresentedPrefix.branching_reconstruction`, `LocalStar.PresentedOn.equiv_invFun_injective`.

### K-OMEGA – Wurzelloser Ω-Baum und primitive Kanten
Disziplinfelder: Graphen, Bäume und Endräume, Kombinatorik von Wörtern, Listen und endlichen Strukturen. Rollen gelten **nur in diesem Komplex**.

- **T04 (neben)** – Zählung, Kindalphabet, Verzweigung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteNonemptySelection_not_allSwaps`, `LocalStar.SymSep.swap01_no_equivariant_section`.
- **T08 (haupt)** – Wurzel-/Achsenlosigkeit und primitive Ω-Orientierung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaSelectedWordReach_step_iff`, `LocalStar.Rootless.inclNodeSucc_cone_iff`.
- **T09 (neben)** – Globale Ends und Präfixtopologie. Vorgeschlagene Zielsätze: `LocalStar.FTree.harm_unique_iff`, `LocalStar.Rootless.omegaUndirectedRay_forward_labels_unique`.
- **T20 (haupt)** – Primitive Kanten, Cuts und globale Baumstruktur. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteFreeResponse_primitiveEdge_unique`, `LocalStar.Rootless.r197DtN_agreement_iff_terminal_distances`.
- **T26 (haupt)** – Kofinale Cuts und konstruktive Unmöglichkeit. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`, `LocalStar.Rootless.omegaPinnedRealTightEnergyEnvelope_strong_iff_finiteEnergy`.
- **T67 (neben)** – Achse-0-Spezialisierung vs allgemeine Achse. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaPinnedRealEnergyCauchy_strongExists_of_cofinalExactPotentials`, `LocalStar.Rootless.omegaPinnedRealEnergyCauchy_strongExists_rebase_of_cofinalCharts`.
- **T69 (haupt)** – Longitudinal/transversal bei abzählbar unendlicher Verzweigung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaar_synthesis_reconstruct`, `LocalStar.Rootless.omegaSymmetricLongitudinalToTransverse_zero`.

### K-ENDS – Ends, Präfixtopologie und Grenzgeometrie
Disziplinfelder: Graphen, Bäume und Endräume, Konstruktive Analysis und Vervollständigung. Rollen gelten **nur in diesem Komplex**.

- **T09 (haupt)** – Globale Ends und Präfixtopologie. Vorgeschlagene Zielsätze: `LocalStar.FTree.harm_unique_iff`, `LocalStar.Rootless.omegaUndirectedRay_forward_labels_unique`.
- **T10 (neben)** – Wortverschiebung und Graduierung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r188ChartRel_unique`, `LocalStar.PrefixPartial.below_unique_max`.
- **T25 (haupt)** – Green-Geometrie der wirklichen Ends. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaGreenDipoleQuadratic_distance_reconstruction`, `LocalStar.Rootless.r197DtN_agreement_iff_terminal_distances`.
- **T28 (haupt)** – Harmonische q-Sektoren und cofinite Sterne. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFullForwardLayer_one_nonunique_finiteEnergy`, `LocalStar.Rootless.omegaFullForwardLayer_nonunique_all_depths`.
- **T49 (neben)** – Pearson–Bellissard und regionaler Vladimirov. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r164SectorFirstCylinderWeight_binary_ternary`, `LocalStar.Rootless.omegaShiftedHaarMode_energy_trace_rate`.
- **T53 (neben)** – Spektrale Zustand- und Randdistanz. Vorgeschlagene Zielsätze: `Ray.exists_diff_of_separated`, `Ray.isOpen_iff_cylinders`.
- **T55 (haupt)** – Globale Maß- und Metrikobstruktionen. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r188ChartRel_unique`, `LocalStar.Rootless.omegaInfiniteDegree_no_total_finite_gradient`.

### K-LOCAL – Endliche Sterngeometrie und lokaler Response
Disziplinfelder: Netzwerktheorie, Response und Variationsrechnung, Graphen, Bäume und Endräume. Rollen gelten **nur in diesem Komplex**.

- **T11 (neben)** – Wort-Response-Brücke und Chartisometrie. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarCompletion_responseStep_square_fixed_iff`, `LocalStar.Rootless.r188TipComplex_no_intertwiner`.
- **T12 (haupt)** – Endliche Dimension, longitudinal/transversal. Vorgeschlagene Zielsätze: `LocalStar.ttS_PP_zero_iff_class`, `ChildModule.inS_iff_projL_eq_zero`.
- **T13 (haupt)** – Lokaler Response, R/P und Schur. Vorgeschlagene Zielsätze: `LocalStar.same_distances_different_operators`, `LocalStar.Rootless.omegaFiniteTerminalFlux_unique`.
- **T14 (haupt)** – Geometrie, Distanz und lokale Symmetrie. Vorgeschlagene Zielsätze: `LocalStar.EdgeL1.l1dist_eq_zero_iff`, `LocalStar.permOp_intertwine`.
- **T19 (neben)** – Finite Netze, Ground/Wired/Free. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteFreeResponse_exists_unique_independent`, `LocalStar.Rootless.omegaFiniteFreeResponse_empty_potential_nonunique`.

### K-NETZE – Endliche Netzwerke, Schur und Thevenin
Disziplinfelder: Netzwerktheorie, Response und Variationsrechnung, Randwertprobleme, DtN, Green und Kapazität. Rollen gelten **nur in diesem Komplex**.

- **T13 (haupt)** – Lokaler Response, R/P und Schur. Vorgeschlagene Zielsätze: `LocalStar.same_distances_different_operators`, `LocalStar.Rootless.omegaFiniteTerminalFlux_unique`.
- **T14 (neben)** – Geometrie, Distanz und lokale Symmetrie. Vorgeschlagene Zielsätze: `LocalStar.EdgeL1.l1dist_eq_zero_iff`, `LocalStar.permOp_intertwine`.
- **T19 (haupt)** – Finite Netze, Ground/Wired/Free. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteFreeResponse_exists_unique_independent`, `LocalStar.Rootless.omegaFiniteFreeResponse_empty_potential_nonunique`.
- **T21 (neben)** – Globaler freier Response und Mehrterminalexistenz. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaNestedPinnedFreeResponse_eq_iff_harmonicTrace`, `LocalStar.Rootless.omegaFiniteFreeResponse_exists_unique_independent`.
- **T22 (haupt)** – Schur und solverübergreifende Kanonizität. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaComputedHull_freeResponse_iff_squaredCoefficientMinimum`, `LocalStar.Rootless.omegaFiniteFreeResponse_exists_unique_independent`.
- **T68 (haupt)** – Vier-Kind-Beobachtung, Elternkante und Schur-Elimination. Vorgeschlagene Zielsätze: `LocalStar.LocalGlobalBridge.omegaFourChosen_globalResponse_unique`, `LocalStar.LocalGlobalBridge.omegaFourChosen_PfullAction_kernel_is_constant`.

### K-GLOBAL – Globaler freier Ω-Response und Verklebung
Disziplinfelder: Netzwerktheorie, Response und Variationsrechnung, Graphen, Bäume und Endräume, Konstruktive Analysis und Vervollständigung. Rollen gelten **nur in diesem Komplex**.

- **T20 (neben)** – Primitive Kanten, Cuts und globale Baumstruktur. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteFreeResponse_primitiveEdge_unique`, `LocalStar.Rootless.r197DtN_agreement_iff_terminal_distances`.
- **T21 (haupt)** – Globaler freier Response und Mehrterminalexistenz. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaNestedPinnedFreeResponse_eq_iff_harmonicTrace`, `LocalStar.Rootless.omegaFiniteFreeResponse_exists_unique_independent`.
- **T22 (neben)** – Schur und solverübergreifende Kanonizität. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaComputedHull_freeResponse_iff_squaredCoefficientMinimum`, `LocalStar.Rootless.omegaFiniteFreeResponse_exists_unique_independent`.
- **T23 (haupt)** – Komplementnetze, Gluing und lokale Rollen. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaNestedPinnedFreeResponse_eq_iff_harmonicTrace`, `LocalStar.Rootless.r27NestedBoundedResponseModulus_iff_lpo_of_choice`.
- **T24 (neben)** – Eichquotient, Green und Stromdualität. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaGreenDipoleQuadratic_distance_reconstruction`, `LocalStar.Rootless.omegaRepresentedResponse_split_fixed_iff_current`.
- **T28 (neben)** – Harmonische q-Sektoren und cofinite Sterne. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFullForwardLayer_one_nonunique_finiteEnergy`, `LocalStar.Rootless.omegaFullForwardLayer_nonunique_all_depths`.
- **T29 (haupt)** – Variationsräume und rohe Strahlspuren. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaNestedPinnedFreeResponse_eq_iff_harmonicTrace`, `LocalStar.Rootless.omegaBranchingSingleSector_restriction_obstruction`.

### K-DTN – DtN, Green, Stromdualität und Rekonstruktion
Disziplinfelder: Randwertprobleme, DtN, Green und Kapazität, Netzwerktheorie, Response und Variationsrechnung. Rollen gelten **nur in diesem Komplex**.

- **T24 (haupt)** – Eichquotient, Green und Stromdualität. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaGreenDipoleQuadratic_distance_reconstruction`, `LocalStar.Rootless.omegaRepresentedResponse_split_fixed_iff_current`.
- **T25 (haupt)** – Green-Geometrie der wirklichen Ends. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaGreenDipoleQuadratic_distance_reconstruction`, `LocalStar.Rootless.r197DtN_agreement_iff_terminal_distances`.
- **T31 (neben)** – Trace, Kapazität und Dirichlet-Operator. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`, `LocalStar.Rootless.omegaBalancedSide_denseVariation_unique_under_upper`.
- **T32 (haupt)** – Endliche DtN-Grenzen und Operator-Konvergenz. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaBalancedPairCutFiniteDtNEnergy_converges_closed`, `LocalStar.Rootless.omegaHaarRealLift_boundaryFlux_sameTrace_operator`.
- **T46 (neben)** – Zentrumsbereinigte Dualität und fehlende Brücken. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r187BinaryTernary_union_duality_strict`, `LocalStar.Rootless.r182Compression_real_commutant`.
- **T51 (haupt)** – Green-Widerstand und Punktkapazität. Vorgeschlagene Zielsätze: `LocalStar.Wired.path_unique`, `LocalStar.Rootless.omegaUnitEnergyRayGrowth_arbitrarilyLarge`.
- **T56 (neben)** – Strom/Hodge und effektive Kreisflüsse. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaRelativeBoundaryFlux_unique`, `LocalStar.Rootless.omegaStarCommonCurrent_zero_iff`.

### K-COMP – Konstruktive Energie- und Zahlvervollständigung
Disziplinfelder: Konstruktive Analysis und Vervollständigung, Randwertprobleme, DtN, Green und Kapazität. Rollen gelten **nur in diesem Komplex**.

- **T05 (neben)** – Zahlengenesis und rationale Identität. Vorgeschlagene Zielsätze: `LocalStar.RatNF.canonicalFracProduct_represents`, `LocalStar.SymSep.swap01_no_equivariant_section`.
- **T06 (haupt)** – Reelle Zahlen, Apartness und Vollständigkeit. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`, `TOField.seqEquiv_iff_bishop`.
- **T07 (haupt)** – Baryzentrische, Präfix- und L2-Abschlüsse. Vorgeschlagene Zielsätze: `LocalStar.SComplex.constB_equiv_iff`, `LocalStar.SComplex.realFlow_image_iff_tail_of_choiceNN`.
- **T26 (neben)** – Kofinale Cuts und konstruktive Unmöglichkeit. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`, `LocalStar.Rootless.omegaPinnedRealTightEnergyEnvelope_strong_iff_finiteEnergy`.
- **T27 (haupt)** – Kantenintegration, primitive Completion. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`, `LocalStar.Rootless.omegaNestedRealIntegratedLimit_tracked_iff_rationalStrongCode`.
- **T30 (neben)** – Haar-Zerlegung und tatsächlicher Randraum. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteHaarCover_iff_nonemptyFreeResponse`, `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`.
- **T33 (haupt)** – Sektortransfer, gerichtete Union und Approximation. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarUnion_allAnchorsApprox_iff_constant`, `LocalStar.Rootless.omegaHaarUnionEnergyApprox_iff_coneTailTight`.
- **T66 (haupt)** – Vervollständigungsträger im Vergleich (gewurzelt ↔ Ω). Vorgeschlagene Zielsätze: `LocalStar.SComplex.constB_equiv_iff`, `LocalStar.FTree.const_equiv_iff`.

### K-HAAR – Haar-Koordinaten, Randspuren und Energieräume
Disziplinfelder: Konstruktive Analysis und Vervollständigung, Operatoren, Algebren und Funktionalanalysis, Randwertprobleme, DtN, Green und Kapazität. Rollen gelten **nur in diesem Komplex**.

- **T07 (neben)** – Baryzentrische, Präfix- und L2-Abschlüsse. Vorgeschlagene Zielsätze: `LocalStar.SComplex.constB_equiv_iff`, `LocalStar.SComplex.realFlow_image_iff_tail_of_choiceNN`.
- **T27 (neben)** – Kantenintegration, primitive Completion. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`, `LocalStar.Rootless.omegaNestedRealIntegratedLimit_tracked_iff_rationalStrongCode`.
- **T29 (neben)** – Variationsräume und rohe Strahlspuren. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaNestedPinnedFreeResponse_eq_iff_harmonicTrace`, `LocalStar.Rootless.omegaBranchingSingleSector_restriction_obstruction`.
- **T30 (haupt)** – Haar-Zerlegung und tatsächlicher Randraum. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteHaarCover_iff_nonemptyFreeResponse`, `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`.
- **T31 (haupt)** – Trace, Kapazität und Dirichlet-Operator. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r31BMC_iff_lpo_of_uniqueBinary`, `LocalStar.Rootless.omegaBalancedSide_denseVariation_unique_under_upper`.
- **T32 (neben)** – Endliche DtN-Grenzen und Operator-Konvergenz. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaBalancedPairCutFiniteDtNEnergy_converges_closed`, `LocalStar.Rootless.omegaHaarRealLift_boundaryFlux_sameTrace_operator`.
- **T33 (haupt)** – Sektortransfer, gerichtete Union und Approximation. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarUnion_allAnchorsApprox_iff_constant`, `LocalStar.Rootless.omegaHaarUnionEnergyApprox_iff_coneTailTight`.
- **T40 (neben)** – Schalentransport und Holonomie. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r181MarkedRectangle_endpointObstruction`, `LocalStar.Rootless.r168BinaryTernaryBinary_intertwines`.

### K-OPER – Projektionen, Operatorstruktur und algebraische Kommutanten
Disziplinfelder: Operatoren, Algebren und Funktionalanalysis, Algebra und nichtassoziative Strukturen. Rollen gelten **nur in diesem Komplex**.

- **T34 (haupt)** – Globale Projektionen, Paarung und Nichtkommutation. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarCompletion_responseStep_square_fixed_iff`, `LocalStar.Rootless.omegaHaarCompletion_commutator_square_zero_iff`.
- **T35 (neben)** – Historie, dynamische Reihenfolge und Zeit. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaTwoContextEnergy_not_unique_reversible_transition`, `LocalStar.Rootless.omegaTerminalResponse_nontrivial_closed_experiment`.
- **T36 (haupt)** – Globale Algebra und Kommutant. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r185Algebra_no_global_complex`, `LocalStar.Rootless.r181SectorCommutant_iff`.
- **T37 (haupt)** – Komplexe Teilträgersysteme, Parität und Überdeckung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarLocalPlaneMap_intertwines`, `LocalStar.Rootless.r179Marked_clifford_form`.
- **T38 (haupt)** – Ternäre Spektralkorrektur. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarLocalPlaneMap_intertwines`, `LocalStar.Rootless.r165ShellPlane_clifford`.
- **T43 (neben)** – Formenscharen, Radikal, Defekt und Phasen. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaRepresentedResponse_split_fixed_iff_current`, `LocalStar.Rootless.r180Radical_difference_congruence`.
- **T52 (neben)** – Sprunggradient, Dirac und Spektraltripel. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarTrackedGraph_domain_iff_range`, `LocalStar.Rootless.omegaHaarTrackedGraph_iff_form_pair`.
- **T62 (haupt)** – Basis- und Koordinatenträger, finite Operatoren. Vorgeschlagene Zielsätze: `LocalStar.LinPre.decomposition_unique_all`, `LocalStar.respR_grounded_eig_iff`.

### K-CPLX – Komplexe und Split-Strukturen: Clifford, Zorn, Lie, B13
Disziplinfelder: Algebra und nichtassoziative Strukturen, Lie-Algebren, Symmetrie und Holonomie, Bilinearformen, quadratische Formen und Signaturen. Rollen gelten **nur in diesem Komplex**.

- **T15 (neben)** – Komplexe Historie und Informationsverlust. Vorgeschlagene Zielsätze: `LocalStar.PLie.b23aj3_zero_iff_six_leaf_coordinates`, `LocalStar.Rootless.omegaHaarLocalPlaneMap_intertwines`.
- **T16 (haupt)** – Lie, Geburt, Clifford und Quaternionen. Vorgeschlagene Zielsätze: `LocalStar.PLie.b22r_canonical_last_birth_unique_six`, `LocalStar.PLie.b22r_canonical_last_birth_word_independent`.
- **T17 (haupt)** – Lorentz, Signatur und Normierungswahl. Vorgeschlagene Zielsätze: `LocalStar.PLie.b20_canonical_zorn_orientation`, `LocalStar.PLie.b20_canonical_history_lorentz`.
- **T18 (haupt)** – Zorn, G2 und alternative Produkte. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarLocalPlaneMap_intertwines`, `LocalStar.Zorn.linearDerivation_existsUnique`.
- **T37 (neben)** – Komplexe Teilträgersysteme, Parität und Überdeckung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarLocalPlaneMap_intertwines`, `LocalStar.Rootless.r179Marked_clifford_form`.
- **T39 (neben)** – Globale lokale Lie-/Clifford-Brücken. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarProjectorDifference_square_nonneg`, `LocalStar.Rootless.omegaHaarLocalPlaneMap_intertwines`.
- **T41 (neben)** – Ambientholonomie und Lie-Gruppenabschlüsse. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r174MarkedAdjacent_ambient_noncommute`, `LocalStar.Rootless.r171IntersectionIsometry_iff`.
- **T42 (haupt)** – Twist, Lorentz, Split und Signatur. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaRepresentedResponse_split_fixed_iff_current`, `LocalStar.Rootless.r176Marked_twisted_rotation_obstruction`.

### K-ZORN – Alternative Produkte, Zorn und G₂
Disziplinfelder: Algebra und nichtassoziative Strukturen, Lie-Algebren, Symmetrie und Holonomie. Rollen gelten **nur in diesem Komplex**.

- **T16 (neben)** – Lie, Geburt, Clifford und Quaternionen. Vorgeschlagene Zielsätze: `LocalStar.PLie.b22r_canonical_last_birth_unique_six`, `LocalStar.PLie.b22r_canonical_last_birth_word_independent`.
- **T18 (haupt)** – Zorn, G2 und alternative Produkte. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarLocalPlaneMap_intertwines`, `LocalStar.Zorn.linearDerivation_existsUnique`.

### K-B13 – Lorentz- und Signaturformen, Normierungswahl
Disziplinfelder: Bilinearformen, quadratische Formen und Signaturen, Lie-Algebren, Symmetrie und Holonomie. Rollen gelten **nur in diesem Komplex**.

- **T12 (neben)** – Endliche Dimension, longitudinal/transversal. Vorgeschlagene Zielsätze: `LocalStar.ttS_PP_zero_iff_class`, `ChildModule.inS_iff_projL_eq_zero`.
- **T17 (haupt)** – Lorentz, Signatur und Normierungswahl. Vorgeschlagene Zielsätze: `LocalStar.PLie.b20_canonical_zorn_orientation`, `LocalStar.PLie.b20_canonical_history_lorentz`.
- **T42 (haupt)** – Twist, Lorentz, Split und Signatur. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaRepresentedResponse_split_fixed_iff_current`, `LocalStar.Rootless.r176Marked_twisted_rotation_obstruction`.
- **T43 (haupt)** – Formenscharen, Radikal, Defekt und Phasen. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaRepresentedResponse_split_fixed_iff_current`, `LocalStar.Rootless.r180Radical_difference_congruence`.
- **T58 (neben)** – Physikalische Skalen, Signatur und Zeitkalibrierung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaTwoContextEnergy_not_unique_reversible_transition`, `LocalStar.Rootless.r161OmegaShell_clifford_square`.
- **T69 (neben)** – Longitudinal/transversal bei abzählbar unendlicher Verzweigung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaar_synthesis_reconstruct`, `LocalStar.Rootless.omegaSymmetricLongitudinalToTransverse_zero`.

### K-HOL – Schalentransport, Winkel und Holonomie
Disziplinfelder: Lie-Algebren, Symmetrie und Holonomie, Operatoren, Algebren und Funktionalanalysis. Rollen gelten **nur in diesem Komplex**.

- **T16 (neben)** – Lie, Geburt, Clifford und Quaternionen. Vorgeschlagene Zielsätze: `LocalStar.PLie.b22r_canonical_last_birth_unique_six`, `LocalStar.PLie.b22r_canonical_last_birth_word_independent`.
- **T34 (neben)** – Globale Projektionen, Paarung und Nichtkommutation. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarCompletion_responseStep_square_fixed_iff`, `LocalStar.Rootless.omegaHaarCompletion_commutator_square_zero_iff`.
- **T39 (haupt)** – Globale lokale Lie-/Clifford-Brücken. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarProjectorDifference_square_nonneg`, `LocalStar.Rootless.omegaHaarLocalPlaneMap_intertwines`.
- **T40 (haupt)** – Schalentransport und Holonomie. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r181MarkedRectangle_endpointObstruction`, `LocalStar.Rootless.r168BinaryTernaryBinary_intertwines`.
- **T41 (haupt)** – Ambientholonomie und Lie-Gruppenabschlüsse. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r174MarkedAdjacent_ambient_noncommute`, `LocalStar.Rootless.r171IntersectionIsometry_iff`.
- **T42 (neben)** – Twist, Lorentz, Split und Signatur. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaRepresentedResponse_split_fixed_iff_current`, `LocalStar.Rootless.r176Marked_twisted_rotation_obstruction`.

### K-INFO – Historien, Provenienz und Informationsfasern
Disziplinfelder: Historie, Prozesse und Informationsrekonstruktion, Kombinatorik von Wörtern, Listen und endlichen Strukturen, Algebra und nichtassoziative Strukturen. Rollen gelten **nur in diesem Komplex**.

- **T15 (haupt)** – Komplexe Historie und Informationsverlust. Vorgeschlagene Zielsätze: `LocalStar.PLie.b23aj3_zero_iff_six_leaf_coordinates`, `LocalStar.Rootless.omegaHaarLocalPlaneMap_intertwines`.
- **T35 (haupt)** – Historie, dynamische Reihenfolge und Zeit. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaTwoContextEnergy_not_unique_reversible_transition`, `LocalStar.Rootless.omegaTerminalResponse_nontrivial_closed_experiment`.
- **T61 (neben)** – Informationsfasern und Rekonstruktion. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaTerminalConfiguration_insert_changes_iff`, `LocalStar.Rootless.r197DtN_agreement_iff_terminal_distances`.
- **T63 (haupt)** – Geburtsinnovation, Provenienz und endliche Signatur. Vorgeschlagene Zielsätze: `LocalStar.PLie.b23aj3_zero_iff_six_leaf_coordinates`, `LocalStar.PLie.b23aj20_lieGen_iff_skewGauge`.

### K-REKON – Rekonstruktion, Operatorträger und Parallelbegriffe
Disziplinfelder: Historie, Prozesse und Informationsrekonstruktion, Operatoren, Algebren und Funktionalanalysis, Typentheorie, Formalsysteme und Präsentationen. Rollen gelten **nur in diesem Komplex**.

- **T03 (neben)** – Wortpräsentation und Normalformen. Vorgeschlagene Zielsätze: `LocalStar.Info.sameFibers_iff_factors_both`, `LocalStar.PresentedPrefix.r199Nonzero_profile_iff`.
- **T61 (haupt)** – Informationsfasern und Rekonstruktion. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaTerminalConfiguration_insert_changes_iff`, `LocalStar.Rootless.r197DtN_agreement_iff_terminal_distances`.
- **T62 (neben)** – Basis- und Koordinatenträger, finite Operatoren. Vorgeschlagene Zielsätze: `LocalStar.LinPre.decomposition_unique_all`, `LocalStar.respR_grounded_eig_iff`.
- **T63 (haupt)** – Geburtsinnovation, Provenienz und endliche Signatur. Vorgeschlagene Zielsätze: `LocalStar.PLie.b23aj3_zero_iff_six_leaf_coordinates`, `LocalStar.PLie.b23aj20_lieGen_iff_skewGauge`.
- **T64 (haupt)** – Präfixoperatoren und rekonstruierbare Baumrelationen. Vorgeschlagene Zielsätze: `LocalStar.PresentedPrefix.branching_reconstruction`, `LocalStar.PresentedOn.equiv_invFun_injective`.
- **T70 (haupt)** – Gleichnamige Parallelbegriffe und Kanonizität. Vorgeschlagene Zielsätze: `LocalStar.SComplex.constB_equiv_iff`, `LocalStar.sigmaR_exchange_ne_iff`.

### K-LOCOP – Algebrennetze, Lokalität und Dualität
Disziplinfelder: Operatoren, Algebren und Funktionalanalysis, Graphen, Bäume und Endräume. Rollen gelten **nur in diesem Komplex**.

- **T36 (haupt)** – Globale Algebra und Kommutant. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r185Algebra_no_global_complex`, `LocalStar.Rootless.r181SectorCommutant_iff`.
- **T45 (haupt)** – Algebrennetz, Regionsbegriff und Lokalität. Vorgeschlagene Zielsätze: `LocalStar.starHist_omega_differ`, `LocalStar.cross_same_center_iff`.
- **T46 (haupt)** – Zentrumsbereinigte Dualität und fehlende Brücken. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r187BinaryTernary_union_duality_strict`, `LocalStar.Rootless.r182Compression_real_commutant`.
- **T47 (haupt)** – Zustände, zyklische Darstellungen, Typen. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r186BinaryProjector_metric_unbounded`, `LocalStar.Rootless.r182Commutant_no_finiteRange_complex`.
- **T57 (neben)** – Statistische/Quanten-Rekonstruktion und Messung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteCrossEnergy_self_gauge_invariant`, `LocalStar.Rootless.omegaProcessStepEnergy_not_state_function`.
- **T65 (neben)** – Nichtlokale Kopplung und physikalische Vergleichstheorie. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r188Complex_intertwine`, `LocalStar.Rootless.r187BinaryTernary_union_duality_strict`.

### K-SPEK – Spektralzählung, Zeta, Dirac und fraktale Analysis
Disziplinfelder: Spektraltheorie und nichtkommutative Geometrie, Konstruktive Analysis und Vervollständigung. Rollen gelten **nur in diesem Komplex**.

- **T38 (neben)** – Ternäre Spektralkorrektur. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarLocalPlaneMap_intertwines`, `LocalStar.Rootless.r165ShellPlane_clifford`.
- **T44 (haupt)** – Gitter, diskrete Invarianten, Theta. Vorgeschlagene Zielsätze: `LocalStar.TransverseAlternating.r205Alternating_equivariant_zero`, `LocalStar.Rootless.r161OmegaShell_clifford_square`.
- **T49 (haupt)** – Pearson–Bellissard und regionaler Vladimirov. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r164SectorFirstCylinderWeight_binary_ternary`, `LocalStar.Rootless.omegaShiftedHaarMode_energy_trace_rate`.
- **T50 (haupt)** – Spektralzählung, Zeta, Dimension. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaShiftedHaarMode_energy_trace_rate`, `LocalStar.Rootless.r181CylinderDistance_strong_triangle`.
- **T51 (neben)** – Green-Widerstand und Punktkapazität. Vorgeschlagene Zielsätze: `LocalStar.Wired.path_unique`, `LocalStar.Rootless.omegaUnitEnergyRayGrowth_arbitrarilyLarge`.
- **T52 (haupt)** – Sprunggradient, Dirac und Spektraltripel. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarTrackedGraph_domain_iff_range`, `LocalStar.Rootless.omegaHaarTrackedGraph_iff_form_pair`.
- **T53 (haupt)** – Spektrale Zustand- und Randdistanz. Vorgeschlagene Zielsätze: `Ray.exists_diff_of_separated`, `Ray.isOpen_iff_cylinders`.
- **T55 (neben)** – Globale Maß- und Metrikobstruktionen. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r188ChartRel_unique`, `LocalStar.Rootless.omegaInfiniteDegree_no_total_finite_gradient`.

### K-DYN – Dynamik, Dissipation und Prozessordnung
Disziplinfelder: Historie, Prozesse und Informationsrekonstruktion, Konstruktive Analysis und Vervollständigung. Rollen gelten **nur in diesem Komplex**.

- **T35 (haupt)** – Historie, dynamische Reihenfolge und Zeit. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaTwoContextEnergy_not_unique_reversible_transition`, `LocalStar.Rootless.omegaTerminalResponse_nontrivial_closed_experiment`.
- **T48 (haupt)** – Persistenz, Autonomie und Lokalisierung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaTwoContextEnergy_not_unique_reversible_transition`, `LocalStar.Rootless.r185RegionAlgebra_parent_obstruction`.
- **T54 (haupt)** – Dissipative Dynamik und kritische Diffusion. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarFiniteEnergyPair_smul_left`, `LocalStar.Rootless.omegaHaarFiniteEnergyPair_add_right`.

### K-PHYS – Physikalische Vergleichshypothesen ohne Zielsetzung
Disziplinfelder: Hypothetische physikalische Vergleichsprogramme, Operatoren, Algebren und Funktionalanalysis. Rollen gelten **nur in diesem Komplex**.

- **T47 (neben)** – Zustände, zyklische Darstellungen, Typen. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r186BinaryProjector_metric_unbounded`, `LocalStar.Rootless.r182Commutant_no_finiteRange_complex`.
- **T48 (neben)** – Persistenz, Autonomie und Lokalisierung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaTwoContextEnergy_not_unique_reversible_transition`, `LocalStar.Rootless.r185RegionAlgebra_parent_obstruction`.
- **T57 (haupt)** – Statistische/Quanten-Rekonstruktion und Messung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteCrossEnergy_self_gauge_invariant`, `LocalStar.Rootless.omegaProcessStepEnergy_not_state_function`.
- **T58 (haupt)** – Physikalische Skalen, Signatur und Zeitkalibrierung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaTwoContextEnergy_not_unique_reversible_transition`, `LocalStar.Rootless.r161OmegaShell_clifford_square`.
- **T65 (haupt)** – Nichtlokale Kopplung und physikalische Vergleichstheorie. Vorgeschlagene Zielsätze: `LocalStar.Rootless.r188Complex_intertwine`, `LocalStar.Rootless.r187BinaryTernary_union_duality_strict`.

### K-META – Audit, Architektur, Kanonizitäts- und Premisenkontrolle
Disziplinfelder: Beweisarchitektur, Kanonizität und Audit, Konstruktive Logik und Auswahltheorie. Rollen gelten **nur in diesem Komplex**.

- **T59 (haupt)** – Quellenabdeckung, historische Alternativen und Audit. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaWordAncestors_mem_iff`, `LocalStar.Rootless.omegaSpineCone_iff_base_le`.
- **T70 (haupt)** – Gleichnamige Parallelbegriffe und Kanonizität. Vorgeschlagene Zielsätze: `LocalStar.SComplex.constB_equiv_iff`, `LocalStar.sigmaR_exchange_ne_iff`.

### K-LOCALGLOBAL – Lokale und globale Genesis und Transportbrücken
Disziplinfelder: Graphen, Bäume und Endräume, Netzwerktheorie, Response und Variationsrechnung, Beweisarchitektur, Kanonizität und Audit. Rollen gelten **nur in diesem Komplex**.

- **T08 (neben)** – Wurzel-/Achsenlosigkeit und primitive Ω-Orientierung. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaSelectedWordReach_step_iff`, `LocalStar.Rootless.inclNodeSucc_cone_iff`.
- **T11 (haupt)** – Wort-Response-Brücke und Chartisometrie. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarCompletion_responseStep_square_fixed_iff`, `LocalStar.Rootless.r188TipComplex_no_intertwiner`.
- **T23 (haupt)** – Komplementnetze, Gluing und lokale Rollen. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaNestedPinnedFreeResponse_eq_iff_harmonicTrace`, `LocalStar.Rootless.r27NestedBoundedResponseModulus_iff_lpo_of_choice`.
- **T39 (haupt)** – Globale lokale Lie-/Clifford-Brücken. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaHaarProjectorDifference_square_nonneg`, `LocalStar.Rootless.omegaHaarLocalPlaneMap_intertwines`.
- **T60 (haupt)** – Unabhängige lokale und globale Genesis. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaFiniteNonemptySelection_not_allSwaps`, `LocalStar.Rootless.omegaPrimitiveFreeResponse_const_unique`.
- **T66 (haupt)** – Vervollständigungsträger im Vergleich (gewurzelt ↔ Ω). Vorgeschlagene Zielsätze: `LocalStar.SComplex.constB_equiv_iff`, `LocalStar.FTree.const_equiv_iff`.
- **T67 (haupt)** – Achse-0-Spezialisierung vs allgemeine Achse. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaPinnedRealEnergyCauchy_strongExists_of_cofinalExactPotentials`, `LocalStar.Rootless.omegaPinnedRealEnergyCauchy_strongExists_rebase_of_cofinalCharts`.
- **T68 (neben)** – Vier-Kind-Beobachtung, Elternkante und Schur-Elimination. Vorgeschlagene Zielsätze: `LocalStar.LocalGlobalBridge.omegaFourChosen_globalResponse_unique`, `LocalStar.LocalGlobalBridge.omegaFourChosen_PfullAction_kernel_is_constant`.

### K-STROM – Flüsse, Hodge und Kapazitätsstruktur
Disziplinfelder: Randwertprobleme, DtN, Green und Kapazität, Bilinearformen, quadratische Formen und Signaturen. Rollen gelten **nur in diesem Komplex**.

- **T51 (neben)** – Green-Widerstand und Punktkapazität. Vorgeschlagene Zielsätze: `LocalStar.Wired.path_unique`, `LocalStar.Rootless.omegaUnitEnergyRayGrowth_arbitrarilyLarge`.
- **T56 (haupt)** – Strom/Hodge und effektive Kreisflüsse. Vorgeschlagene Zielsätze: `LocalStar.Rootless.omegaRelativeBoundaryFlux_unique`, `LocalStar.Rootless.omegaStarCommonCurrent_zero_iff`.

## Explizite Unterfäden und mehrstufige Verschachtelung

Die nachstehenden 60 Unterfäden sind Kandidaten aus konkreten Modulnamen und Theoremdeklarationen, keine behauptete vollständige semantische Zerlegung.

### T06 – Reelle Zahlen, Apartness und Vollständigkeit
- **U-06-CHOICE**: Repräsentantenauswahl und konstruktive Vollständigkeit – 23 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.r34ComparisonChoice_iff_LPO_of_uniqueBinary`.
- **U-06-APART**: Reelle Apartness, LPO und Cauchy-Namen – 27 quellbezogene Module. Zielkandidat: `TOField.seqEquiv_iff_bishop`.

### T08 – Wurzel-/Achsenlosigkeit und primitive Ω-Orientierung
- **U-08-ROOTLESS**: Ω-Baum, Orientierung und Azyklizität – 39 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaFiniteFreeResponse_solve_cutFold_canonical_eq_original`.

### T09 – Globale Ends und Präfixtopologie
- **U-09-END**: Endräume und Präfixtopologie – 57 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaGreenDipoleQuadratic_distance_reconstruction`.

### T15 – Komplexe Historie und Informationsverlust
- **U-15-HIST**: Historien und Informationsverlust – 46 quellbezogene Module. Zielkandidat: `LocalStar.PLie.b20_canonical_zorn_orientation`.
- **U-15-INFO**: Informationsfasern und Relationen – 12 quellbezogene Module. Zielkandidat: `LocalStar.HistInfo.complete_order_reconstruction`.

### T16 – Lie, Geburt, Clifford und Quaternionen
- **U-16-CLIFF**: Clifford-Kern, Darstellung und algebraische Operationen – 3 quellbezogene Module. Zielkandidat: `LocalStar.Cliff.actS_unique`.
  - **U-16-CLIFF-EVEN**: Gerade Clifford-Klassifikation – 1 quellbezogene Module. Zielkandidat: `LocalStar.Cliff.even_clifford_hamilton`.
- **U-16-QUAT**: Quaternionen und Lie-Klammerbrücken – 3 quellbezogene Module. Zielkandidat: `LocalStar.Quat.crossO_orientations_differ`.
- **U-16-LIE**: Geburts-Lie-Strukturen und Lie-Klassifikation – 3 quellbezogene Module. Zielkandidat: `LocalStar.PLie.pDoubleZero_iff_pCarrier`.
- **U-16-BIRTH**: Geburtsinkremente und transversaler Innovationsoperator – 7 quellbezogene Module. Zielkandidat: `LocalStar.PLie.b23t_last_transition_coefficients`.

### T17 – Lorentz, Signatur und Normierungswahl
- **U-17-B13**: B13-Signatur, Gram und transversale Koordinaten – 29 quellbezogene Module. Zielkandidat: `LocalStar.PLie.b20_canonical_zorn_orientation`.
- **U-17-NORM**: Lorentz-Normierung, Mehrdeutigkeit und Signum – 3 quellbezogene Module. Zielkandidat: `LocalStar.PLie.b13a_two_distinct_admissible`.

### T18 – Zorn, G2 und alternative Produkte
- **U-18-ZORN**: Zorn-Produkt und Koordinatenträger – 3 quellbezogene Module. Zielkandidat: `LocalStar.Zorn.zmulSZ_composition_iff`.
  - **U-18-G2**: G₂-Koordinaten, Wurzeln und Struktur – 4 quellbezogene Module. Zielkandidat: `LocalStar.Zorn.root_decomposition_unique`.
  - **U-18-DER**: Zorn-Derivationen und Lie-Ableitungen – 3 quellbezogene Module. Zielkandidat: `LocalStar.Zorn.linearDerivation_existsUnique`.

### T19 – Finite Netze, Ground/Wired/Free
- **U-19-BOUND**: Ground/Wired/Free und finite Netzenergie – 24 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaFiniteGradient_iff_primitiveNonemptyResponse`.

### T21 – Globaler freier Response und Mehrterminalexistenz
- **U-21-FREE**: Existenz globaler freier Response für endliche Terminale – 3 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaFiniteFreeResponse_exists_unique_independent`.
- **U-21-VAR**: Variationsminimum und orthogonale Zerlegung – 17 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaParallelCentreCanonicalFold_correct`.

### T22 – Schur und solverübergreifende Kanonizität
- **U-22-SCHUR**: Schur-Reduktion und finite Solver – 18 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaFiniteFreeResponse_solve_cutFold_canonical_eq_original`.

### T23 – Komplementnetze, Gluing und lokale Rollen
- **U-23-GLUE**: Komplementnetzwerke und konstruktive Verklebung – 22 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaThreeRegionGlue_least_iff_interface_balance`.
- **U-23-ROLE**: Wechsel lokaler Knotenrollen und Exterior-Verträge – 3 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaNestedPinnedFreeResponse_eq_iff_harmonicTrace`.

### T24 – Eichquotient, Green und Stromdualität
- **U-24-GREEN**: Green-Kern, Eichquotient und Strompaarung – 57 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaGreenDipoleQuadratic_distance_reconstruction`.

### T25 – Green-Geometrie der wirklichen Ends
- **U-25-ENDS**: Green-Distanzen und Randrekonstruktion – 38 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaGreenDipoleQuadratic_distance_reconstruction`.

### T26 – Kofinale Cuts und konstruktive Unmöglichkeit
- **U-26-COFINAL**: Kofinale Schnitte und Gegenbeispiele – 63 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaConfluentWeightedPotential_endpointDifference`.

### T27 – Kantenintegration, primitive Completion
- **U-27-INTEG**: Primitive reelle Kantenintegration – 3 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaFiniteEdgeIntegral_unique`.
- **U-27-TRACK**: Getrackte Energien, Supremum und Completion – 50 quellbezogene Module. Zielkandidat: `LocalStar.SComplex.constB_equiv_iff`.

### T30 – Haar-Zerlegung und tatsächlicher Randraum
- **U-30-HAAR**: Endliche Haar-Zerlegung und Balancierung – 11 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.r164ShellProjection_fixed_iff`.
- **U-30-COMP**: Benannte Haar-Energievervollständigung – 14 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaHaarCompletion_limit_unique`.
  - **U-30-TRACK**: Haar-Tracking mit expliziten Trunkierungen – 2 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaHaarNamedEnergyEquivalent_iff_limit`.

### T31 – Trace, Kapazität und Dirichlet-Operator
- **U-31-TRACE**: Randspur, Kapazität und Dirichletoperator – 26 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaFiniteSelectedVariation_regular_difference_capacity`.

### T32 – Endliche DtN-Grenzen und Operator-Konvergenz
- **U-32-DTN**: DtN-Grenzen und Konvergenz – 43 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.r197DtN_agreement_iff_terminal_distances`.

### T33 – Sektortransfer, gerichtete Union und Approximation
- **U-33-DIRECT**: Gerichtete Schnitte und Haar-Trunkierung – 16 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaUndirectedRay_forward_labels_unique`.

### T34 – Globale Projektionen, Paarung und Nichtkommutation
- **U-34-PROJ**: Re-Minimierungsprojektionen, Paarung und Nichtkommutativität – 25 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaHaarProjectorDifference_square_nonneg`.

### T35 – Historie, dynamische Reihenfolge und Zeit
- **U-35-HISTORY**: Response-Historien und Pfadabhängigkeit – 36 quellbezogene Module. Zielkandidat: `LocalStar.PLie.b20_canonical_zorn_orientation`.

### T36 – Globale Algebra und Kommutant
- **U-36-COMM**: Globale Algebra und Kommutant – 26 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaRepresentedResponse_split_fixed_iff_current`.

### T37 – Komplexe Teilträgersysteme, Parität und Überdeckung
- **U-37-COVER**: Teilträger, Parität und Überdeckung – 9 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaFiniteHaarCover_iff_nonemptyFreeResponse`.

### T40 – Schalentransport und Holonomie
- **U-40-TRANSP**: Markierte Schalentransporte – 5 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.r167BinaryTernaryBinary_transport_coordinates`.
- **U-40-HOL**: Holonomie und Paralleltransport – 7 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.r181MarkedRectangle_endpointObstruction`.

### T41 – Ambientholonomie und Lie-Gruppenabschlüsse
- **U-41-LIE**: Bivektor-, Quaternionen- und Lie-Operatorbrücken – 8 quellbezogene Module. Zielkandidat: `LocalStar.PLie.pDoubleZero_iff_pCarrier`.
- **U-41-AMBIENT**: Ambient-Rotationen und Kommutatoren – 3 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.r174MarkedAdjacent_ambient_noncommute`.

### T42 – Twist, Lorentz, Split und Signatur
- **U-42-TWIST**: Twist und Split-Strukturen – 18 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaComputedHullVertex_two_nonempty_branch_hulls`.
- **U-42-SIGN**: Signatur und Lorentz-Wahl – 45 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.r176Marked_twisted_rotation_obstruction`.

### T43 – Formenscharen, Radikal, Defekt und Phasen
- **U-43-RADICAL**: Radikale, Defekte und Formenscharen – 11 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaRelativeBoundary_positive_if_nontrivial`.

### T45 – Algebrennetz, Regionsbegriff und Lokalität
- **U-45-LOC**: Algebrennetz und lokale Regionen – 16 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaThreeRegionGlue_least_iff_interface_balance`.

### T46 – Zentrumsbereinigte Dualität und fehlende Brücken
- **U-46-COMPL**: Relativer Kommutant und Dualitätsobstruktion – 8 quellbezogene Module. Zielkandidat: `LocalStar.transverse_duality_unique`.

### T48 – Persistenz, Autonomie und Lokalisierung
- **U-48-AUTO**: Persistenz und Autonomie im Response – 34 quellbezogene Module. Zielkandidat: `LocalStar.PLie.b20_canonical_zorn_orientation`.

### T49 – Pearson–Bellissard und regionaler Vladimirov
- **U-49-VLAD**: Regionaler Vladimirov und Pearson–Bellissard – 1 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.r182Regional_actual_density`.

### T50 – Spektralzählung, Zeta, Dimension
- **U-50-ZETA**: Spektralzählung und Zetafunktion – 10 quellbezogene Module. Zielkandidat: `LocalStar.respR_grounded_eig_iff`.

### T52 – Sprunggradient, Dirac und Spektraltripel
- **U-52-DIRAC**: Sprunggradient und Diracoperator – 3 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.r187CriticalShell_sum_lower`.

### T55 – Globale Maß- und Metrikobstruktionen
- **U-55-MASS**: Maß- und Metrikobstruktionen – 11 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.r194Inverse_overlap_unique`.

### T56 – Strom/Hodge und effektive Kreisflüsse
- **U-56-HODGE**: Flüsse und Hodge – 18 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaFiniteInterface_balance_iff_minimum`.

### T60 – Unabhängige lokale und globale Genesis
- **U-60-BRIDGE**: Unabhängigkeit der lokalen/globalen Genesis – 41 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaParallelCentreCanonicalLastStep_correct`.

### T61 – Informationsfasern und Rekonstruktion
- **U-61-FIBER**: Informationsfasern und rekonstruktive Defizite – 12 quellbezogene Module. Zielkandidat: `LocalStar.HistInfo.complete_order_reconstruction`.

### T63 – Geburtsinnovation, Provenienz und endliche Signatur
- **U-63-BIRTH**: Geburtssignatur und Provenienz – 27 quellbezogene Module. Zielkandidat: `LocalStar.Prov.r195Equivariant_section_iff_fixed_pair`.

### T64 – Präfixoperatoren und rekonstruierbare Baumrelationen
- **U-64-PREFIX**: Präfixoperatoren und Strukturrekonstruktion – 35 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaGradientCutCoordinates_reconstruct_at`.

### T66 – Vervollständigungsträger im Vergleich (gewurzelt ↔ Ω)
- **U-66-ROOT**: Vergleich gewurzelter und wurzelloser Vervollständigung – 34 quellbezogene Module. Zielkandidat: `LocalStar.SComplex.constB_equiv_iff`.

### T68 – Vier-Kind-Beobachtung, Elternkante und Schur-Elimination
- **U-68-SCHUR**: Vier-Kind-Beobachtung und Schur-Elimination – 18 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaFourActiveChildSupport_unique_set`.

### T69 – Longitudinal/transversal bei abzählbar unendlicher Verzweigung
- **U-69-BRANCH**: Unendliche Verzweigung und Querstruktur – 36 quellbezogene Module. Zielkandidat: `LocalStar.Rootless.omegaComputedHullVertex_two_nonempty_branch_hulls`.

### T70 – Gleichnamige Parallelbegriffe und Kanonizität
- **U-70-PAR**: Gleichnamige Parallelbegriffe und Kanonizität – 19 quellbezogene Module. Zielkandidat: `LocalStar.PLie.b22r_canonical_last_birth_unique_six`.

