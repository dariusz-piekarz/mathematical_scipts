# L1.3 — szkic LA-01: kryterium podprzestrzeni

Data: 12.12.2026. Zakres: wyłącznie `thm:lin-kryterium-podprzestrzeni` z
`chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex`, blob Git
`c23cdc57f12d5737669fab1ef4cbd558e4bd9424`. Nie zmieniono źródła
LaTeX ani przydziału właściciela AL.

`application/lean/src/LA01_SubspaceCriterion.lean` formalizuje trzy
równoważne warunki. (i) oznacza istnienie podmodułu `Submodule K V`, którego
zbiór elementów jest równy `W`; (ii) oznacza niepustość `W` i domknięcie na
wszystkie kombinacje `a • u + b • v`; (iii) oznacza zawieranie zera oraz
domknięcie na dodawanie i mnożenie przez skalar. Parametry mają typy
`K : Type u`, `V : Type v`, `W : Set V`, a struktury to `Field K`,
`AddCommGroup V`, `Module K V`. Dowód jest rozdzielony na (i)⇔(iii) i
(ii)⇔(iii); wspólny warunek (iii) daje równoważność całej trójki.
Nie zakłada się niepustości `V`, skończonego wymiaru ani ograniczenia
charakterystyki ciała. Zbiór pusty jest odrzucony przez każdy z trzech
warunków. To kontrola własna zakresu, nie niezależna recenzja semantyczna.

Wykonano lokalnie w WSL Ubuntu 24.04, w `/home/dariusz/atlas-lean-pilot`,
`lake env lean LA01_SubspaceCriterion.lean` po skopiowaniu aktualnego pliku
z repozytorium: kod wyjścia 0. Środowisko ma Lean 4.26.0 i Mathlib
`2df2f0150c275ad53cb3c90f7c98ec15a56a1a67`; oba `#print axioms`
zwróciły wyłącznie `propext`. Z katalogu `application` uruchomiono
`python3 -m unittest tests.test_lean_ci_audit -q`: 19 testów, OK.
Komunikat o brakującym logu dotyczył oczekiwanego testu negatywnego.

Manifest zawiera jedno nowe mapowanie i dwie deklaracje ze statusem
`needs_review`, bez `source_document_sha256`. `certificate=false`.
Następny krok: opublikować commit i sprawdzić właściwy CI Lean/Mathlib
na tym SHA; następnie przygotować pakiet do niezależnego porównania
stwierdzeń z aktualnym źródłem. Lokalna kompilacja nie jest wynikiem CI.
