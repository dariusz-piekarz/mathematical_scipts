# DA-17 — druga stabilizacja sekcji 4–6 (09.12.2026)

DA-owner. Odczyt wejścia 2f5434630541e34afff457c39617b2fc523f4ca7. Po naprawach blob 517328331bed209601a9506c7107ea13d759c1b5, commit 184d2b9dadb80470cef1ad5f76499dda98a717a0. AGENTS, standardy, plan, rejestry i raport poprzedniej partii pobrane. 7/7 zależności zgodnych. Pierwsza stabilizacja historycznie 37/37; nie powtarzano 17 odebranych grup drugiej stabilizacji sekcji 1–3. Oceny nie są formalnym R3/S3, DK-01 ani DG-01.

## Druga stabilizacja sekcji 4–6 (numeracja repair-audit-02)

| Grupa | R3 | S3 | Wynik |
|---|---|---|---|
| 1. Punkty grupy | PASS | PASS | Czysta: funktor na przemiennych algebrach, równość po zanurzeniu ciała sprawdzana w wspólnym otwartym podschemacie afinicznym. |
| 2. Kolchin i realizacja | defekt → naprawiono | defekt → naprawiono | Doprecyzowano C_{LB}=B, jawne jednoznaczne przedłużenie, homomorfizm oraz iniekcję Aut_D(LB/KB) do Gal_Ω przez ograniczenie do LB. Zgodność z tw.3.21 i Notation 3.1, 3.22 potwierdzona. Kanoniczność wspólnej realizacji dla kilku ujęć pozostaje do sceptycznego odczytu. |
| 3. Niezmienniki | PASS | PASS | Czysta: typ F, A, H, przeciwobraz przez φ i stabilizator podgrupami. |
| 4. Własności niezmienników | PASS | PASS | Czysta: wszystkie działania zachowują ustalanie punktowe, D komutuje, zamiana kwantyfikatorów. |
| 5. Odpowiedniość | PASS | PASS | Czysta w zakresie cytowanego twierdzenia: L/F silnie normalne, odpowiedniość zamkniętych podgrup, kowymiar, normalność i iloraz schematowy. Zweryfikowano tw.3.23 Blázquez-Sanz–Morales-Ruiz i s.7–8 Kumbhakar–Srinivasan. |
| 6. Ograniczenia | PASS | PASS | Czysta: normalność stabilizatora, τσ(a)=σ(a), obie inkluzje F, jądro. |
| 7. Wymiar | PASS | PASS | Czysta: F=L, H={e}, baza przestępności w wieży, rozłączność S,T i algebraiczność kolejnych rozszerzeń. |
| 8. PV implikuje SN | PASS | PASS | Czysta: DM=0, odwracalność M i obie inkluzje kompozytów, brak nowych stałych. |
| 9. Afiniczność i PV | PASS | PASS | Czysta w zakresie cytowanego wyniku o afiniczności i zgodności z klasyczną grupą PV, linearyzacja ALG-20. |
| 10. Przeszkoda abelowa | PASS | PASS | Czysta: dodatni wymiar wyklucza Spec C; globalne funkcje stałe. |
| 11. Pochodna logarytmiczna | PASS | PASS | Czysta: zmiana skalarów przestrzeni stycznej, homomorfizmy liczb dualnych, redukcja do e. |
| 12. Dg, translacja, Ad | PASS | PASS | Czysta: derywacja względem ewaluacji na A⊗F, nie derywacja współczynników z F; prawa translacja i sprzężenie. |
| 13. Reguła iloczynu i jądro | PASS | PASS | Czysta: iloczyn w jądrze i działanie Ad, redukcja jedynego punktu Spec F_ε, współrzędne w C_F. |
| 14. Rozwiązania logarytmiczne | PASS | PASS | Czysta: h=gc, odwracalność Ad, zbiór gH(C_F). |
| 15. GL_n | PASS | defekt → naprawiono | Jawnie zdefiniowano M_n(F), I_n i pochodną macierzy DY w lokalnym kontekście. |
| 16. Ciało K(g) | PASS | PASS | Czysta: niezależność otwartego podschematu afinicznego, lokalizacja główna, zstępowanie g, skończony układ generatorów. |
| 17. Rozszerzenie logarytmiczne | defekt → naprawiono | defekt → naprawiono | Uzasadniono K(q)⊆N poprzez faktoryzację punktu i surjekcję widm ciał; ten sam obraz topologiczny g i σ(g), jawne ewaluacje. Zastąpiono „pola współrzędnych” przez „ciała współrzędnych”, wyeliminowano zabronione „karta/karcie” przez precyzyjny termin otwarty podschemat afiniczny. |
| 18. Torsory | PASS | PASS | Czysta: nie zakładamy trywialności torsora nad bazą. |
| 19. Geometria Weierstrassa | defekt → naprawiono | defekt → naprawiono | Jawny moduł różniczek Kählera i uniwersalna derywacja d względem C; regularność i nieznikanie w każdym punkcie domkniętym implikuje własność globalną przez otwartość locus i własność Jacobsona. Równość form po zmianie bazy do algebraicznego domknięcia F zstępuje dzięki iniekcji po tensorowaniu. Terminologia otwartych podschematów afinicznych zamiast „karta”. |
| 20. Rozszerzenia Weierstrassa | PASS | defekt → naprawiono | Jawne g_2,g_3 i wyróżnik w tezie, zapis ω_O(dlog(p))=b zamiast zrównania wektora z elementem ciała; identyfikacja a∈T_OE⊗K przez ω_O. Przypadek Du=0 nadal trywialny. |

## Rozliczenie
15/20 czystych w tej partii, 5 zmienionych (2,15,17,19,20), łącznie druga stabilizacja 32/37. Wszystkie 37 odczytano drugi raz, nie zaliczamy jeszcze pięciu zmienionych jednostek. 12 zamian tekstowych; 1483 wiersze, 24 etykiety, 13 bloków proof, zagnieżdżenie środowisk PASS. Sekcje 1–3 identyczne bajtowo. Naprawy nie zmieniają tez pozostałych 32 grup; wymagają lokalnego odbioru przed domknięciem drugiej stabilizacji.

Standard terminologiczny 4a03c6c7db8f207aebe266e76f1f2d302bec9669: zakaz „karta” w znaczeniu chart. W schematach użyto precyzyjnego „otwarty podschemat afiniczny”, zamiast mechanicznego podstawienia „mapa” w miejscu, w którym chodzi o podschemat, nie odwzorowanie współrzędnych. Statyczny skan całego źródła po zmianach: 0 wystąpień form karta/karty/karcie/kartę/kartą/kart/kartami/kartach. Nie uruchomiono repozytoryjnego check_chart_terminology.py.

Zależności 7/7 zgodne: DA-01 c0d502ae1e1295121ed1b18bbe9ee745d37f6886; DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539; DA-05 727df7ec9ed0345022bdb511849dd683b7688179; AA-18 e7569717f17b0b5c40307406b5f783a444989aa4; ALG-19 cf28b282a59d8fd69a521ee7f6c4c79951541b5b; ALG-20 fc65b9d0f923fb72920b8bca571918910ebe99da; ALG-04 ae439f8c70f08db07b339bf94118b71202a7ca52.

Źródła bezpośrednio odczytane w tej rundzie: https://arxiv.org/pdf/1512.05998, obrazy s.5,13,14; https://arxiv.org/pdf/2507.16435, obrazy s.7–8; https://arxiv.org/pdf/0901.4480, obraz s.15. Silverman III.3.6 potwierdzone w indeksowanym fragmencie https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf#page=82; otwarcie pełnego PDF zwróciło błąd, nie zaliczono pełnego odczytu. Oryginał Kolchina nieodczytany.

Następnie lokalny odczyt 5 zmienionych grup, potem sceptyczny odbiór całej teorii (w szczególności identyfikacja realizacji Kolchina i zgodność odsyłaczy). Formalne R3/S3, DK-01, E3/DG-01, resolver, pełny grep archiwów, CI/PDF otwarte. Bez aktywacji i nowych przykładów; DA-16 odbiór techniczny odrębny.
