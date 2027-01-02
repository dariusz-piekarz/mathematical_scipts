# AZ1-29 — audyt naprawczy, partia 5: sekcja 4

13.12.2026. Przydział AZ I i gałąź az1-29-boundary-2026-12-13. Wznowienie z c09b0337db14b71ad10350f0fbfa2b841138c48c; AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, aktualny plan, bloby standardów, inwentaryzacji i rejestrów zgodne z poprzednim odczytem. Źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex: przed 813030a1d60725758a7b84d5f2408c5685454b70, po df469f9697c6a7382d9fc585c9242e26faa6117f, commit c54d590919a837e0ac8cd48845ae366c532fa415. Zakres wiersze 2099–2564 przed, 2099–2670 po, cała sekcja 4. 7 jednostek, 5 dowodów, tekst ciągły. 34 lokalne zamiany.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| az1:def:caratheodory-kernel | uzupełniono dobre określenie | poprawiono | Otwartość składowej G, warunek wszystkich podciągów, typ K i ustalony punkt bazowy. |
| az1:lem:kernel-compact-characterization | doprecyzowano kontekst | poprawiono | Kwantyfikatory progów, przywołanie G, skończone podpokrycie, przypadek pusty, maksymalność i degeneracja. |
| az1:def:kernel-normalized-maps | uzupełniono istnienie i jednoznaczność | poprawiono | Hipotezy Riemanna, normalizacja w obu kierunkach, typ odwrotności. |
| az1:lem:kernel-normality-omitted | uzupełniono dowód | poprawiono | Lokalna normalność i podciąg przekątniowy, sferyczna granica holomorficzna, Zalcman, wykluczenie biegunów przez Hurwitza i inwersję, jednostajna równoważność metryk na dyskach wartości, różnowartościowość, pomijanie b, klasyfikacja osobliwości w nieskończoności, Liouville; bez Koebego. |
| az1:lem:kernel-limit-image | uzupełniono dowód | poprawiono | Jawne K, pochodne i Schwarz przy jądrze niezdegenerowanym, otwartość obrazu przed zastosowaniem charakterystyki biholomorfizmów, właściwość obrazu, hipotezy Rouchégo i liczby zer, wyczerpanie K, Montel również dla niespójnych U_m, podciąg przekątniowy i maksimum modułu, przejście do granicy złożenia. |
| az1:thm:caratheodory-kernel-convergence | uzupełniono dowód | poprawiono | Typy ciągów, dodatniość d_n i inkluzja dysku, ograniczone wartości pomijane, wszystkie podciągi, jednoznaczność normalizacji, wykluczenie braku zbieżności, przypadek całej płaszczyzny w obu kierunkach, Schwarz i Weierstrass. |
| az1:cor:kernel-inverse-convergence | uzupełniono dowód | poprawiono | Dziedziny ruchome i ostateczne określenie, Montel i maksimum modułu, zbieżność złożeń, jednoznaczność granicy, oszacowanie Schwarza dla całej płaszczyzny, przypadek pusty. |

23 wystąpienia atlasref do 16 różnych celów w 9 źródłach sprawdzonych na przypiętej bazie c09b0337db14b71ad10350f0fbfa2b841138c48c:
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559: identity-principle.
- AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c: liouville, open-mapping, maximum-modulus.
- AZ1-11 d65646d3192f9a5a5396e7f7d8767c84af357ffe: hurwitz-zero-free, hurwitz-injective, weierstrass-holomorphic-limit.
- AZ1-14 83e42709cd35b5bf7ae58f3d12383da12ad61dbe: casorati-weierstrass.
- AZ1-17 aa153a8726c57a1bdf4af6525a0ca5960f13293b: rouche.
- AZ1-25 8e0d4ffef53e6a087cfc66c2c046a9a17f108344: biholomorphism-characterization.
- AZ1-26 39f3eac7553a2c262bbd8e58e89503203e320c42: schwarz.
- AZ1-27 36f80c73dc9607692892084528bd825f78ac022e: spherical-normal-family, spherical-holomorphic-limit, zalcman, montel-holomorphic.
- AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271: riemann-mapping.

Bez nowych jednostek i przykładów. Zachowano wszystkie 50 etykiet, unikatowość, stos środowisk i istnienie lokalnych ref/eqref; poza zakresem partii treść niezmieniona bajtowo z konstrukcji aktualizacji. Ręczny odczyt przez API, nie produkcyjny resolver, bez checkoutu i kompilacji.

## Punkt wznowienia
Audyt naprawczy 37/44 jednostek, 29/35 dowodów, 4/5 pełnych sekcji. Następnie sekcja 5 — odwzorowania Schwarza–Christoffela, 7 jednostek, 6 dowodów; potem stabilizacja nowego materiału 2+1. Kwerenda archiwalna, właściciel Jordana–Schoenfliesa, CI/PDF, DK-01, E3/DG-01 i aktywacja pozostają otwarte. Bez zmian ITER6 i ponawiania AZ1-01–28.
