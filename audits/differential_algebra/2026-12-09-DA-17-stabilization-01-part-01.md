# DA-17 — pierwszy odczyt stabilizacyjny, sekcje 1–3 (09.12.2026)

DA-owner. Odczyt wejścia 54bc9c5ab3ae35b5010a1d982236923f45082687; po lokalnych naprawach 4d35b1c246f464f8df360101062ef095727c8b3b (commit 4fbb716b5ad07ab011297725a88f50dc86647e81). 17 grup odczytanych, 14 czystych, 3 wymagają ponownego odczytu po naprawie. Pozostałe 20 grup (sekcje 4–6) nieodczytane w tej rundzie, bajtowo bez zmian. Nie jest to zaliczenie całej pierwszej stabilizacji. Oceny dotyczą grup z raportu repair-audit-01, a nie formalnego DG-01.

| Grupa | R3 | S3 | Pierwsza stabilizacja i dowód kontroli |
|---|---|---|---|
| 1. Wprowadzenie i kontekst | PASS | PASS | Czysta: K, F i D jawne, C_F z DA-01, brak przedwczesnego założenia algebraicznej domkniętości. |
| 2. Generowanie różniczkowe | PASS | PASS | Czysta: przecięcie niepustej rodziny, pochodne wszystkich rzędów, reguła ilorazu, pusty zbiór generatorów. |
| 3. da:def:sn-embedding | PASS | PASS | Czysta: dziedzina, przeciwdziedzina, jedynka, stałość na bazie, odwrotność komutuje z D. |
| 4. da:def:sn-universal i istnienie | defekt → naprawiono | defekt → naprawiono | Nieczysta: niedostatecznie precyzyjny stopień nasycenia oraz brak przejścia od typu generatorów do zanurzenia. Jawne κ>max(|K|,aleph_0), definicje typu, nasycenia i jednorodności; zgodność typów nad K przez eliminację kwantyfikatorów i zwartość, równość jąder ewaluacji i przejście do ułamków. Jednorodność zastosowana do F o właściwej mocy. Istnienie modelu pozostaje jawnie zewnętrzne. |
| 5. da:st:sn-universal-constants | PASS | PASS | Czysta: p dodatniego stopnia, pierwiastek w rozszerzeniu algebraicznym, jedyne przedłużenie D, q'(a)≠0, układ p=0 i Da=0, różniczkowa domkniętość. |
| 6. Kompozyt | PASS | PASS | Czysta: pierścień sum iloczynów zawiera oba ciała, dziedzina, reguły D i ułamki. |
| 7. da:lem:sn-linear-disjointness | defekt → naprawiono | defekt → naprawiono | Nieczysta: jawny typ przestrzeni endomorfizmów w iterowanym zastosowaniu uniwersalności tensora, homomorfizm mnożenia sprawdzony równaniem na tensorach prostych. Minimalna relacja, różniczkowanie, niezależność i funkcjonały współrzędnych poprawne. |
| 8. da:cor:sn-base-change-constants | PASS | PASS | Czysta: p/q, baza skończonej przestrzeni współczynników, iniekcja tensora, funkcjonały współrzędnych, p_i=zq_i, q_i≠0 dla pewnego i. |
| 9. da:def:sn-strong-embedding | PASS | PASS | Czysta: L/K w U, dwa warunki silnego zanurzenia, skończone generowanie, obraz stałych. |
| 10. da:thm:sn-no-new-constants | PASS | PASS | Czysta w zakresie cytowanego wyniku: Prop.9 Kolchina zgodna z przytoczeniem Brouette–Point s.5; bez wymogu C algebraicznie domkniętego. |
| 11. da:st:sn-characterization | PASS | PASS | Czysta: wszystkie implikacje, przedłużenie σ, τ i τ^{-1} zachowują Ω, obie inkluzje kompozytów. |
| 12. Przejście do sekcji 3 | PASS | PASS | Czysta: algebraiczna domkniętość C od sekcji 3, L silnie normalne w sekcjach 3–4, Ω nie jest utożsamiane z C. |
| 13. da:def:sn-galois-groups | PASS | PASS | Czysta: dwa zbiory automorfizmów, różne ciała działania i bazy. |
| 14. Stałe KΩ i LΩ | PASS | PASS | Czysta: wniosek o dołączeniu stałych dla obu ciał, C_L=C_K. |
| 15. da:thm:sn-extension-of-embeddings | defekt → naprawiono | defekt → naprawiono | Nieczysta: jawne r,q,u,v∈R, q,v≠0, s∈N_0, dopisano zachowanie sumy i iloczynu ułamków. Izomorfizm tensorów, komutowanie D, jednoznaczność i surjektywność poprawne. |
| 16. Działanie na zbiorze zanurzeń | PASS | PASS | Czysta: transport działania przez bijekcję, neutralny i odwrotny, poprawne dziedziny. |
| 17. da:st:sn-small-galois-group | PASS | PASS | Czysta: ograniczenie odwraca przedłużenie na obrazie j, homomorfizm przez jednoznaczność. |

## Zależności i rozliczenie
7/7 blobów zgodnych z raportami naprawczymi: DA-01 c0d502ae1e1295121ed1b18bbe9ee745d37f6886; DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539; DA-05 727df7ec9ed0345022bdb511849dd683b7688179; AA-18 e7569717f17b0b5c40307406b5f783a444989aa4; ALG-19 cf28b282a59d8fd69a521ee7f6c4c79951541b5b; ALG-20 fc65b9d0f923fb72920b8bca571918910ebe99da; ALG-04 ae439f8c70f08db07b339bf94118b71202a7ca52. 10 etykiet z DA-01/02/05/AA-18 sprawdzono w źródłach. Ponownie odczytano obrazy stron 4–5 Brouette–Point arXiv:1512.05998v2 (eliminacja kwantyfikatorów, nasycenie, jednorodność, definicja silnej normalności i brak nowych stałych). Nie odczytano pierwotnej monografii Kolchina.

Kontrola statyczna po zapisie: 1401 wierszy, 24 etykiety zachowane w tej samej kolejności, zagnieżdżenie środowisk PASS, sekcje 4–6 identyczne. Naprawy grup 4,7,15 doprecyzowują istniejące hipotezy i uzasadnienia, nie zmieniają tez ani zastosowań w 14 pozostałych grupach; zachowujemy ich czysty odczyt. Nie wykonano czystego odczytu zmienionych jednostek po zapisie. R3/S3 formalne, DK-01, E3/DG-01, resolver, pełny grep archiwów, CI/PDF otwarte. Bez aktywacji i zmian wspólnych rejestrów. Następnie lokalny ponowny odczyt grup 4,7,15, następnie pierwsza stabilizacja sekcji 4–6. DA-16 technika odrębna.
