# DA-17 — audyt naprawczy, sekcje 4–6 (09.12.2026)

DA-owner. Wejście d9028c75ea3836809590bc547f1f5cbf7b12f10f. Pierwszy zapis 409 wskutek równoległego przesunięcia gałęzi; ponownie pobrano źródło i plan, oba niezmienione. Zapis 84c738dda78f8844ade962eda9e2cecd66d62d94, następnie lokalne doprecyzowanie 11269ffee0780eb31a37e08968fdcb7ed9799926. Aktualny blob 54bc9c5ab3ae35b5010a1d982236923f45082687. 1354 wiersze, 13 dowodów, 24 etykiety, 33 zamiany tekstowe. Sekcje 1–3 niezmienione. Kontrola statyczna etykiet i środowisk PASS przed ostatnią korektą tekstową.

## Oceny wejścia R3/S3
Naprawa zapisana nie oznacza czystej stabilizacji. Oceny grup odrębne od formalnego DK-01.

| Grupa | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| 1. Punkty grupy algebraicznej | defekt → naprawiono | defekt → naprawiono | Funktor na przemiennych algebrach, iniekcja punktów po zmianie ciała przez wspólną kartę. |
| 2. da:thm:sn-kolchin-group i realizacja | defekt → naprawiono | defekt → naprawiono | Wskazano właściwą realizację Kolchina, zgodność dla pośrednich ciał stałych, przedłużenia; źródło tw.3.21. Uzgodnienie dokładnej identyfikacji realizacji do ponownej kontroli w stabilizacji. |
| 3. da:def:sn-fixed-fields | PASS | PASS | Typy podgrup i ciał, kontekst C, warunki ustalania elementów. |
| 4. da:st:sn-galois-connection | PASS | PASS | Domknięcie na działania i D, zamiana kwantyfikatorów. |
| 5. da:thm:sn-galois-correspondence | defekt → naprawiono | defekt → naprawiono | Uniwersum nad F, jednoznaczność z twierdzenia o zerach, normalność jako morfizm sprzężenia, znaczenie ilorazu fppf i istnienie jako część wyniku. |
| 6. Ograniczenie automorfizmów | PASS | PASS | Dowód zachowania F przy normalności, jądro, surjektywność cytowana. |
| 7. da:cor:sn-fixed-field-dimension | defekt → naprawiono | PASS | Rozpisano addytywność stopnia przestępności w wieży. |
| 8. da:st:sn-pv-implies | PASS | PASS | DA-05: generatory, stałe, rachunek macierzowy i obie inkluzje. |
| 9. da:thm:sn-affine-pv | PASS | defekt → naprawiono | Jawny kontekst L/K, GL_n jako grupa algebraiczna i kanoniczny odsyłacz. |
| 10. Przeszkoda abelowa | PASS | PASS | Właściwość, całkowitość i globalne funkcje stałe wykluczają afiniczność dodatniego wymiaru. |
| 11. da:def:sn-log-derivative | defekt → naprawiono | defekt → naprawiono | Jawna zmiana bazy H^{(F)}, uniknięto kolizji H_F, dowód identyfikacji przestrzeni stycznej, homomorfizm liczb dualnych. |
| 12. Dg, translacja i Ad | defekt → naprawiono | defekt → naprawiono | Derywacja względem ewaluacji na A tensor F, typ A i reguła Leibniza. |
| 13. da:st:sn-log-product-kernel | defekt → naprawiono | defekt → naprawiono | Jedyny punkt widma liczb dualnych zapewnia wspólną kartę; homomorfizmy algebr, nie ciał. |
| 14. da:cor:sn-log-fibres | PASS | PASS | Prawa warstwa, odwracalność Ad, jądro. |
| 15. Przypadek GL_n | PASS | defekt → naprawiono | Jawne n, V, Y, odwrotność I+epsilon V. |
| 16. Ciało współrzędnych K(g) | defekt → naprawiono | defekt → naprawiono | Ewaluacja A→U, zstępowanie punktu, skończony typ otwartej afinicznej karty; niezależność karty poprawna. |
| 17. da:thm:sn-log-extension | defekt → naprawiono | defekt → naprawiono | Równość logarytmiczna nad M przez iniekcję skalarów; ewaluacja nad N i zgodność sigma(K(g))=K(sigma(g)), reszta dowodu poprawna. |
| 18. Torsory | PASS | defekt → naprawiono | Przypomnienie struktury przestrzeni jednorodnej głównej; bez twierdzenia o trywialności. |
| 19. Geometria Weierstrassa | defekt → naprawiono | defekt → naprawiono | Wyróżnik, nierozkładalność, Jacobian także w O, rodzaj 1, grupa algebraiczna z zewnętrznego wyniku, jawny rachunek dx/y przy y=0 i w O, niezmienniczość po zmianie bazy i normalizacja współrzędnej. |
| 20. da:cor:sn-weierstrass i przypadek stały | PASS | defekt → naprawiono | b≠0, Du≠0, v=Du/b, brak nowych stałych; ujednolicono terminologię. Nie utożsamiamy grupy Galois z całą E. |

## Zależności i źródła
- Dotychczasowe 6/6 blobów zgodne: DA-01 c0d502ae1e1295121ed1b18bbe9ee745d37f6886; DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539; DA-05 727df7ec9ed0345022bdb511849dd683b7688179; AA-18 e7569717f17b0b5c40307406b5f783a444989aa4; ALG-19 cf28b282a59d8fd69a521ee7f6c4c79951541b5b; ALG-20 fc65b9d0f923fb72920b8bca571918910ebe99da. Dodano zależność ALG-04 ae439f8c70f08db07b339bf94118b71202a7ca52, tw:plane-genus i tw:elliptic-group, odczytano hipotezy. ALG-04 dowodzi prawa grupowego na punktach, nie jego algebraiczności; ten drugi fakt jawnie zewnętrzny (Silverman, rozdz. III), dokładna lokalizacja do sprawdzenia. ALG-02 i TG-01 przejrzane celowo, bez nowych odsyłaczy.
- Ponownie zweryfikowano PDF i obrazy: Brouette–Point arXiv:1512.05998, s.13–14 (tw.3.21, Notation 3.22, wnioski 3.23 i 3.25); Kumbhakar–Srinivasan arXiv:2507.16435, s.7–8 (afiniczność, odpowiedniość, kowymiar, iloraz); Blázquez-Sanz–Morales-Ruiz arXiv:0901.4480, s.15 (tw.3.23). Wersje z sufiksem v1 zwracały błąd narzędzia, adresy bez sufiksu dały właściwe pliki. Pierwotna monografia Kolchina i pełne archiwa nadal nieodczytane. 
- Nie przeprowadzono kompilacji, CLI ani resolvera, formalne R3/S3 pozostają otwarte. Audyt naprawczy 6/6 sekcji, 37 grup diagnostycznych (17+20), brak czystych odczytów stabilizacyjnych. Przykład eliptyczny do uzgodnienia, bez wstawiania. Następnie pierwsza stabilizacja sekcji 1–3, potem 4–6; sprawdzić szczególnie zakres hipotez modelu, źródło algebraiczności prawa grupowego, zgodność realizacji Kolchina i formę w O. DA-16 odbiór techniczny odrębny.
