# DA-17 — uzgodnienie DK-01 i inwentaryzacja E3 (09.12.2026)

DA-owner. Migawka a6078bac878f1acae75eb32c35b7fe5d3d571037; aktualny szkic `drafts/pl/differential_algebra/17-silnie-normalne-rozszerzenia-kolchina.tex`, blob 36d3701aeceddf89eac0995d10026c002cb80fe0. AGENTS 601eb2ded9c7e0ab844e288344be7981eaf09d8a i standardy zgodne z poprzednim odczytem. Odczytano plan, rejestry i raporty. Nie wykonano dodatkowej stabilizacji ani ponownego audytu dowodów.

## Uzgodnienie dowodów pokrycia

Poniższe oceny są przeniesieniem rzeczywistych odczytów, nie nowymi odczytami. Identyfikatory grup według [repair-audit-01](2026-12-09-DA-17-repair-audit-01.md) (wstęp i sekcje 1–3, wiersze 1–652 aktualnego źródła) i [repair-audit-02](2026-12-09-DA-17-repair-audit-02.md) (sekcje 4–6, wiersze 653–1487). Dowody: [lokalny odbiór i sceptyczny 1](2026-12-09-DA-17-stabilization-02-local-and-skeptical-01.md), [sceptyczny 2](2026-12-09-DA-17-skeptical-02.md), [stabilizacja 2, część 1](2026-12-09-DA-17-stabilization-02-part-01.md) i [część 2](2026-12-09-DA-17-stabilization-02-part-02.md). Ostatnie korekty bibliograficzne zachowują treść, jak udokumentowano w sceptical-02. Dwa czyste odczyty i sceptyczny odbiór 37/37. Zakres obejmuje wstęp, tekst ciągły, konstrukcje i dowody, nie tylko środowiska.

| Grupa | R3 | S3 |
|---|---|---|
| I 1. Wprowadzenie i ustalenia globalne | PASS | PASS |
| I 2. Generowanie różniczkowe | PASS | PASS |
| I 3. da:def:sn-embedding | PASS | PASS |
| I 4. da:def:sn-universal i istnienie | PASS | PASS |
| I 5. da:st:sn-universal-constants | PASS | PASS |
| I 6. Kompozyt | PASS | PASS |
| I 7. da:lem:sn-linear-disjointness | PASS | PASS |
| I 8. da:cor:sn-base-change-constants | PASS | PASS |
| I 9. da:def:sn-strong-embedding i komentarz | PASS | PASS |
| I 10. da:thm:sn-no-new-constants | PASS | PASS |
| I 11. da:st:sn-characterization | PASS | PASS |
| I 12. Przejście do sekcji 3 | PASS | PASS |
| I 13. da:def:sn-galois-groups | PASS | PASS |
| I 14. Stałe K Omega i L Omega | PASS | PASS |
| I 15. da:thm:sn-extension-of-embeddings | PASS | PASS |
| I 16. Działanie na zbiorze zanurzeń | PASS | PASS |
| I 17. da:st:sn-small-galois-group | PASS | PASS |
| II 1. Punkty grupy algebraicznej | PASS | PASS |
| II 2. da:thm:sn-kolchin-group i realizacja | PASS | PASS |
| II 3. da:def:sn-fixed-fields | PASS | PASS |
| II 4. da:st:sn-galois-connection | PASS | PASS |
| II 5. da:thm:sn-galois-correspondence | PASS | PASS |
| II 6. Ograniczenie automorfizmów | PASS | PASS |
| II 7. da:cor:sn-fixed-field-dimension | PASS | PASS |
| II 8. da:st:sn-pv-implies | PASS | PASS |
| II 9. da:thm:sn-affine-pv | PASS | PASS |
| II 10. Przeszkoda abelowa | PASS | PASS |
| II 11. da:def:sn-log-derivative | PASS | PASS |
| II 12. Dg, translacja i Ad | PASS | PASS |
| II 13. da:st:sn-log-product-kernel | PASS | PASS |
| II 14. da:cor:sn-log-fibres | PASS | PASS |
| II 15. Przypadek GL_n | PASS | PASS |
| II 16. Ciało współrzędnych K(g) | PASS | PASS |
| II 17. da:thm:sn-log-extension | PASS | PASS |
| II 18. Torsory | PASS | PASS |
| II 19. Geometria Weierstrassa | PASS | PASS |
| II 20. da:cor:sn-weierstrass i przypadek stały | PASS | PASS |

R3 37/37, S3 37/37; pokrycie DK-01 merytorycznie kompletne według istniejących raportów, brak otwartych grup teorii w tym podziale. Nie jest to niezależna recenzja ludzka. DG-01: przesłanki matematyczne udokumentowane, formalny odbiór wymaga pozostałych bramek. Nie nadano formalnego DG-01.

## Zależności

Wszystkie poniższe bloby ponownie pobrano z migawki, zgodne z raportem sceptical-02:

| Zależność | Blob |
|---|---|
| DA-01 | c0d502ae1e1295121ed1b18bbe9ee745d37f6886 |
| DA-02 | 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539 |
| DA-05 | 727df7ec9ed0345022bdb511849dd683b7688179 |
| AA-18 | e7569717f17b0b5c40307406b5f783a444989aa4 |
| ALG-04 | ae439f8c70f08db07b339bf94118b71202a7ca52 |
| ALG-19 | cf28b282a59d8fd69a521ee7f6c4c79951541b5b |
| ALG-20 | fc65b9d0f923fb72920b8bca571918910ebe99da |

## Inwentaryzacja E3

Szkic: 1487 wierszy, 24 etykiety, 6 definicji, 6 twierdzeń, 6 stwierdzeń, 1 lemat, 4 wnioski, 13 bloków proof. Brak wyodrębnionych przykładów i kontrprzykładów. Przypadek GL_n, przeszkoda abelowa, konstrukcja krzywej Weierstrassa i wniosek o rozszerzeniu wraz z przypadkiem stałym są grupami teorii II.10, II.15, II.19–20 (nie nowe zadania rachunkowe); istniejące odczyty obejmują ich argumentację. Nie powtarzano rachunków. Nie nadano E3 na podstawie zerowej liczby środowisk: potrzebne pozostają odbiór techniczny i formalne rozliczenie po integracji. Proponowany samodzielny przykład eliptyczny pozostaje niezatwierdzony i poza źródłem. Nie dodano żadnego przykładu.

## Stan i następny krok

DA-17 nadal poza aktywnym katalogiem (16 rozdziałów DA); brak wpisu DA-17 w rejestrach E/DG/audit_registry, nie tworzono konkurencyjnego rejestru ani nie zmieniano wspólnych statusów. Źródło i zależności bez zmian. Pełny skan archiwów i rozstrzygnięcie właścicieli, produkcyjny resolver, aktywacja, CI i kontrola PDF otwarte. Oryginał Kolchina i pełna strona Silvermana nieodczytane; zachowano udokumentowane źródła zastępcze, nie przypisano nowej weryfikacji. Następnie kontrola przedintegracyjna: właściciele/archiwa, zależności kompilacyjne, kolizje etykiet, plan integracji. Bez ponawiania teorii. DA-16 odbiór techniczny odrębny.
