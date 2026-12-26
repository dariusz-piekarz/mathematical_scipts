# Klasyfikacja pozostałych 43 workflow po wydzieleniu CI treści

Data 08.12.2026. Baza d12129331153863ee9fc64b1120e81433f69dea3. Katalog gałęzi roboczej a4ffc7ef3e14e4ccc6d1a517dd201d930dda22c1 zawiera 212 istniejących workflow. 168 objęto kontraktem znacznika; pełny workflow aplikacji jest 169. osobno zmodyfikowanym mechanizmem. Poniższe 43 workflow odczytano pod kątem zdarzeń i zadań. Klasyfikacja nie jest odbiorem wykonawczym. 29 zachowano celowo; 14 wymaga dalszego audytu. Nowe pomocnicze workflow nie wchodzą do mianownika 212.

## Automatyczne kontrole manifestów, struktury i terminologii — zachować (5)

Bramki wspólne i narzędziowe; presnop jest odrębnym mechanizmem zapisującym poprawki, nie dowodem audytu.

- algebraic-geometry-manifests.yml
- global-code-listings.yml
- math-standards.yml
- mathematical-terminology.yml
- terminology-presnop.yml

## Bramki migracji i resolverów — zachować (8)

Zachowanie szczególnych kontroli źródeł, aliasów i odsyłaczy; zakres nie jest zastępowany zwykłym PDF.

- algebraic-topology-renumbering-preflight.yml
- algebraic-topology-resolver.yml
- algebraic-topology-staging-check.yml
- at-integrated-final-gates.yml
- differential-algebra-renumbering-preflight.yml
- linear-algebra-matrix-norms-migration.yml
- linear-algebra-renumbering-preflight.yml
- distribution-harmonic-integration.yml

## Infrastruktura aplikacji, Lean i systemu — zachować (8)

Wyzwalacze już odnoszą się do określonych narzędzi, testów lub przypiętych żądań. Nie ograniczać bramek bezpieczeństwa.

- atlas-rootless-probe.yml
- atlas-stabilization.yml
- concept-graph.yml
- lean-formalization.yml
- lean-inspection-core-compiler.yml
- lean-inspection-fast.yml
- lean-windows-job.yml
- ollama-pinned-version-smoke.yml

## Lokalne regresje bez pełnej kompilacji skryptów — zachować (7)

Testy przeniesionego materiału, niewielkie modele diagnostyczne. Możliwa późniejsza konsolidacja bez utraty dowodów.

- functional-analysis-ch14.yml
- functional-analysis-ch15.yml
- functional-analysis-ch15a.yml
- functional-analysis-ch15b.yml
- functional-analysis-ch16.yml
- integration_theory.yml
- lst02-finite-model-audit.yml

## Osobny wąski zeszyt zadań — zachować (1)

Wyzwalacz dotyczy konkretnego zeszytu i konfiguracji, nie wszystkich rozdziałów CAT.

- category-theory-exercises.yml

## Ciężkie historyczne i przekrojowe bramki — dalszy audyt (14)

Wymagają kontroli aktualnych właścicieli, historycznej numeracji AT, migracji OP oraz statusów publikowanych przez ME15 LII. Nie zawężać wyzwalaczy w ciemno.

- global-geometry-topology-audit.yml
- functional-analysis-ch29.yml
- functional-analysis-ch30.yml
- functional-analysis-ch31.yml
- functional-analysis-ch32.yml
- functional-analysis-ch33.yml
- measure-theory-ch15-lii-gate.yml
- paired-at-dg-cohomology-homology-audit.yml
- paired-at-dg-duality-characteristic-audit.yml
- paired-at-dg-euler-index-boundary-audit.yml
- paired-at-dg-higher-homotopy-hurewicz-audit.yml
- paired-at-dg-homotopy-homology-audit.yml
- paired-at-dg-morse-homology-audit.yml
- paired-at-dg-pontryagin-thom-cobordism-audit.yml

CI kontraktu po podziale aplikacji 48072145987 PASS. Przebieg atlas-content-validation 48072146006 nadal w toku w chwili odczytu, bez końcowego odbioru. Odbiór pełnego CI aplikacji po zmianie bramki tożsamości oraz integracja z gałęzią roboczą pozostają otwarte. Nie zmieniano powyższych 43 workflow w tym etapie. Nie zmieniano TeX ani rejestrów.
