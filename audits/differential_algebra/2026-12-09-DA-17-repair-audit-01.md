# DA-17 — audyt naprawczy, sekcje 1–3 (09.12.2026)

DA-owner. Źródło drafts/pl/differential_algebra/17-silnie-normalne-rozszerzenia-kolchina.tex. Odczyt blobu b3f29e5306905d3e9af4e9517d72796c1bdd0f9b, po naprawach d9028c75ea3836809590bc547f1f5cbf7b12f10f (commit f3a276bcb068e703e28127a77beb1da1ee16e36b). AGENTS i standardy odczytane ponownie, zgodne. 17 grup diagnostycznych, obejmujących 11 jednostek etykietowanych oraz tekst ciągły. 23 zamiany (22 tekstowe i komentarz statusowy). Nie jest to czysty odczyt stabilizacyjny.

## Diagnostyka R3/S3 osobno
Ocena wejścia; „naprawiono” oznacza zmianę zapisaną, jeszcze bez czystej stabilizacji. Oceny PASS dotyczą odczytu danej grupy, nie formalnego DK-01.

| Grupa | R3 | S3 | Uzasadnienie i naprawa |
|---|---|---|---|
| 1. Wprowadzenie i ustalenia globalne | PASS | defekt → naprawiono | Dodano wskazanie definicji macierzy fundamentalnej i jawny fakt, że C_F jest podciałem. |
| 2. Generowanie różniczkowe | defekt → naprawiono | defekt → naprawiono | Niepusta rodzina podciał, przecięcie zachowuje derywację; notacja listy generatorów, także r=0. |
| 3. da:def:sn-embedding | defekt → naprawiono | defekt → naprawiono | Wskazanie kanonicznej definicji DA-01, jedynka, weryfikacja struktury grupy i komutowania odwrotności z D. |
| 4. da:def:sn-universal i istnienie | defekt → naprawiono | defekt → naprawiono | Trzech własności nie utożsamiamy z pełną hipotezą modelu używaną w źródle; wybór dostatecznie nasyconego i jednorodnego modelu, rozmiar K i N, eliminacja kwantyfikatorów, jawne F/K, zmienne i m. Szczegółowe ugruntowanie twierdzenia o istnieniu pozostaje zewnętrzne. |
| 5. da:st:sn-universal-constants | PASS | PASS | Wielomian dodatniego stopnia, rozszerzenie algebraiczne z derywacją, rozdzielczy wielomian minimalny; układ p(X)=DX=0 ma rozwiązanie i w U. |
| 6. Kompozyt | defekt → naprawiono | defekt → naprawiono | Jawny podpierścień sum iloczynów, ciało ułamków i zamkniętość na D. |
| 7. da:lem:sn-linear-disjointness | defekt → naprawiono | defekt → naprawiono | Minimalna relacja poprawna; doprecyzowano wspólne ciało skalarów, iterowane zastosowanie uniwersalności do czteroliniowej reguły, homomorfizm algebr i przypadek pustej sumy. W kierunku odwrotnym funkcjonały współrzędnych zamiast niejawnego przestawienia czynników w twierdzeniu o sumie prostej. |
| 8. da:cor:sn-base-change-constants | defekt → naprawiono | PASS | Wyprowadzono niezależność u_i nad Omega przez iniekcję tensora i funkcjonały współrzędnych; reszta argumentu p-zq poprawna. |
| 9. da:def:sn-strong-embedding i komentarz | PASS | defekt → naprawiono | Jawne L/K zawarte w U; oba warunki zgodne ze źródłem, automatyczna inkluzja obrazu stałych poprawna. |
| 10. da:thm:sn-no-new-constants | PASS (cytowane) | defekt → naprawiono | Wprost wskazano ustalone ciało uniwersalne; zgodność z Prop. 9 Kolchina sprawdzona w Brouette–Point s.5; bez dowodu zewnętrznego twierdzenia. |
| 11. da:st:sn-characterization | PASS | PASS | Wszystkie trzy implikacje poprawne; odwrotna inkluzja po zastosowaniu tau do warunku dla tau^{-1}; zakres skończonego generowania. |
| 12. Przejście do sekcji 3 | PASS | defekt → naprawiono | Zakres stałego L/K ograniczono do sekcji 3–4, algebraiczna domkniętość C obowiązuje dalej. |
| 13. da:def:sn-galois-groups | PASS | PASS | Dwa różne ciała działania i grupy nad odpowiednimi bazami. |
| 14. Stałe K Omega i L Omega | PASS | PASS | Wniosek o dołączeniu stałych z B=Omega ma właściwe hipotezy. |
| 15. da:thm:sn-extension-of-embeddings | defekt → naprawiono | defekt → naprawiono | Dopisano uzasadnienie C_{L'}=C, różniczkowość R i R', niezerowość mianownika, niezależność reprezentanta, odwrotność i wzór komutowania z D; zastosowanie DA-02 o lokalizacji. |
| 16. Działanie na zbiorze zanurzeń | PASS | PASS | Działanie transportowane przez bijekcję, neutralny i odwrotny określone; nie składamy niezgodnych dziedzin. |
| 17. da:st:sn-small-galois-group | PASS | PASS | Jednoznaczność przedłużenia daje homomorfizm i obraz równy stabilizatorowi podciała. |

## Zależności i kontrola
- 6/6 blobów zgodnych: DA-01 c0d502ae1e1295121ed1b18bbe9ee745d37f6886; DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539; DA-05 727df7ec9ed0345022bdb511849dd683b7688179; AA-18 e7569717f17b0b5c40307406b5f783a444989aa4; ALG-19 cf28b282a59d8fd69a521ee7f6c4c79951541b5b; ALG-20 fc65b9d0f923fb72920b8bca571918910ebe99da. W odczytanym zakresie sprawdzono dokładne hipotezy DA-01/02 i AA-18. Odsyłacze AA-18 zmieniono na kwalifikowane atlasref; bez zmian etykiet właściciela. Wykonawczy resolver i CI nadal otwarte.
- Brouette–Point, arXiv:1512.05998v2, s.4–5: ponownie odczytano tekst i obrazy stron; sprawdzono hipotezę modelu nasyconego, eliminację kwantyfikatorów, przedłużanie zanurzeń, definicję silnej normalności i wskazanie Prop. 9. Oryginał Kolchina nieodczytany. 
- Kontrola statyczna PASS: zagnieżdżenie środowisk, 24 etykiety zachowane w tej samej kolejności, sekcje 4–6 porównane bajtowo bez zmian. 1224 wiersze po naprawach, 13 bloków proof. Nie uruchomiono CLI.
- Audyt naprawczy 3/6 sekcji, bez czystych odczytów stabilizacyjnych. Formalne R3/S3, DK-01, E3/DG-01 pozostają otwarte. Pełny grep archiwów i rozliczenie techniczne pozostają odrębne. Bez nowych przykładów, aktywacji, CI/PDF i zmian wspólnych rejestrów.
- Następnie audyt naprawczy sekcji 4–6, w tym dokładne źródła odpowiedniości, kanoniczna realizacja grupy Galois i geometria równania Weierstrassa; potem pierwsza stabilizacja całej teorii.
