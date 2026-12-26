# RTPC-28 — druga stabilizacja sekcji 5, partia 4 i domknięcie rundy (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization2-section5-part3.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: rem:lcs-pettis15b i końcowa uwaga „Zakres teorii”; dwie jednostki bez osobnych dowodów.

- Całka Pettisa w przestrzeni lokalnie wypukłej — PASS: jawnie określona ciągła przestrzeń sprzężona, całkowalność wszystkich skalaryzacji i reprezentacja po każdym zbiorze mierzalnym. Jednoznaczność dzięki rozdzielaniu punktów przez dual przestrzeni lokalnie wypukłej Hausdorffa. Funktorialność względem ciągłych odwzorowań liniowych wynika z testowania przez złożenia funkcjonałów; nie wymaga zupełności przestrzeni docelowej.
- Kontrprzykład — PASS: f(n)=2^n e_n w c_0 z masami 2^{-n}; całkowalność skalarna przez dual ell^1, całka Dunforda po całej przestrzeni odpowiada ciągowi jedynek w ell^∞, który nie należy do kanonicznego obrazu c_0. Zupełność przestrzeni wartości nie wystarcza do całkowalności Pettisa.
- Porównanie z Riemannem — PASS: ciągłość na zwartym przedziale oraz zupełność ciągowa przestrzeni lokalnie wypukłej Hausdorffa zapewniają całkę Riemanna. Funktorialność względem funkcjonałów i zgodność skalarnych całek dają reprezentację po całym odcinku; jeżeli całka Pettisa istnieje, jej wartość po całym odcinku jest równa całce Riemanna. Nie wyprowadza się nieuzasadnionej całkowalności Pettisa po wszystkich zbiorach mierzalnych.
- Zakres teorii — PASS: poprawne rozróżnienie pięciu rodzajów całek, pochodnej dystrybucyjnej i punktowej słabej; zastosowania do równań ewolucyjnych i równań różniczkowych cząstkowych pozostają poza zakresem. Zastrzeżenie o braku automatycznej dostępności rozdzielania punktów przez dual bez lokalnej wypukłości poprawne.

Potwierdzono trzy jawne cele odsyłaczy: ex:dunford-not-pettis15b w RTPC-25 (blob 88cbd3ebd86ad248036ba46e53c5c93a6ec53868), thm:riemann-existence15a i thm:riemann-functorial15a w RTPC-21 (blob 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3). Bez zmian źródła, pełnego resolvera i CI/PDF.

## Rozliczenie całej drugiej rundy

36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Sekcje 1–5 odebrane bez zmian na tym samym blobie b3118b954d674197140c7889836bdbc89700bc57. Pierwsza runda zawierała korekty w sekcji 1 i sekcji 2 partii 4, dlatego nie liczy się jako czysty przebieg. Druga runda stanowi pierwszą pełną czystą stabilizację: 1/2. DG-01 in_progress, E0; formalizacja pozostaje otwarta. Niniejszy raport nie modyfikuje rejestrów kanonicznych.

**RTPC-28 — Następnie:** trzeci przebieg (druga czysta stabilizacja), sekcja 1 — własność Radona–Nikodyma, uzupełnienie miary, kryterium podziałowe, przestrzenie Hilberta i ell^1 oraz kontrprzykład C([0,1]). Siedem jednostek, sześć dowodów i jeden przykład. Bez ponawiania audytu naprawczego R3/S3, pełnego resolvera ani CI/PDF.
