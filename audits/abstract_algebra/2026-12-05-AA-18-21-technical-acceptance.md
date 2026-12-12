# AA-18–21 — odbiór techniczny i formalne E3 / DG-01, 2026-12-05

Procedura merytoryczna 2+1 zakończona: stabilization-01, stabilization-02, skeptical-confirmation. Nie powtarzano pełnego odczytu matematycznego ani nie zmieniano TeX.

CI Algebra books validation (ITER6) nr 47537320319, job 145727544161: wszystkie kroki PASS, w tym manifesty, testy regresyjne algebry, kompilacja do stabilizacji plików pomocniczych, publikacja artefaktu. Zwalidowana rewizja cae993a2af9a7679fb1548ae36a0a35d6d3cf64e potwierdzona wewnątrz pobranego archiwum. Na HEAD ccb393ae38ea357cae96e073280e9e5bfdc447e3 i rewizji kompilacji potwierdzono zgodność wszystkich 15 blobów źródeł i zależności z trzema wpisami audytu.

## PDF
Artefakt 15940191390 rzeczywiście pobrano i rozpakowano. books/pl/abstract_algebra.pdf: 214 stron, SHA-256 2e797f2103573fa4722b7c45c1ef2117ace5788172aeeee37c7878fe94850099. Obejrzano wszystkie 25 stron zakresu (wyrenderowano pięć arkuszy po pięć stron), skontrolowano diagram uniwersalności iloczynu tensorowego, wzory wielowierszowe, nagłówki, numerację, podziały stron i marginesy. Bez widocznego obcięcia, nachodzenia elementów ani brakujących numerów odsyłaczy. Sprawdzono ekstrakcję tekstu i położenie bloków na wszystkich 25 stronach: bez ??, znaków zastępczych i bloków wychodzących poza margines 10 pt. Log AA bez ostrzeżeń o nierozwiązanych odsyłaczach, powielonych etykietach, brakujących znakach, overfull i błędach kompilacji.

| Rozdział | Blob | Fizyczne strony PDF | E3 | DG-01 |
|---|---|---|---|---|
| AA-18 | f2c0ed703de75c1b74d52eeeffc8bbd5dd3af16f | 159–167 | PASS | PASS |
| AA-19 | 6c3168fdb5170625112b35f855137f31011dc7ee | 168–173 | PASS | PASS |
| AA-20 | 907ce71ffc90f0dab6962b8732601880a0a6f313 | 174–177 | PASS | PASS |
| AA-21 | 6ca214b4608359ce02ebbe42c5fb2e8368852f8c | 178–183 | PASS | PASS |

Zakres merytoryczny: 30 dowodów, 26 bloków przykładów, 6 uwag, 64 etykiety, 29 wystąpień odsyłaczy; szczegółowe pokrycie w poprzednich raportach. Nie dodano nowych przykładów.

## Granice odbioru
Odbiór dotyczy AA-18–21, nie całej biblioteki ani globalnego CI. Split CI 47537164720: oba naprawione testy AA-37 PASS; pozostałe 3 niepowodzenia z FA-24/DT. Bramka notacyjna 47537320405 miała nierozstrzygnięte zgłoszenie ALG-18. Nie zmieniano tych innych skryptów. Historyczne rozbieżności rejestrów poza zakresem pozostają do globalnego uzgodnienia. Kolejne rozdziały AA-22–25.
