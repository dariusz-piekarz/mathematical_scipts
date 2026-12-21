# DG4-15 — jeden audyt naprawczy

- Data: 21.12.2026.
- Baza odczytu: `3f807857e3b1cf26e440d290dbc02a59acaceea5`; przygotowanie: `01c86e6f01ef09cacadee5f45b6909f7f58f9c41`.
- Źródło: `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-15-geometria-symplektyczna-krzywe-i-minimalnosc.tex`.
- Stary blob: `33bf361adf57454bdf30c5abae2daae7abab66d5`; nowy blob: `b69dbf79f0574bfb0a8a58661e01499ae22a0481`.
- Przydział: kontynuacja DG/TD, wyłącznie DG4-15. Odczyt wszystkich 17 jednostek, 11 dowodów, tekstu ciągłego 6 sekcji.
- Runda naprawcza zakończona na zmienionym źródle; E3/DG-01 i S3/R3 pozostają odrębnymi wymaganymi etapami.

## Kontrola jednostek

| Jednostka | Wynik odczytu i zakres naprawy |
|---|---|
| def:dg4-symp-jcurve | Obie implikacje równoważności i antyliniowość wykazane jawnie; zachowano typy różniczek. |
| st:dg4-symp-energy | Dowód punktowy, całkowanie, dodatniość, nietorsyjność sprawdzone; ujednoznaczniono zmianę współczynników i parowania. |
| cor:dg4-symp-embedded | Dwie implikacje, orientacje i całkowalność w wymiarze 2 sprawdzone; bez zmiany dowodu. |
| lem:dg4-symp-transverse | Izomorfizm zespolony i dodatni wyznacznik rzeczywisty; poprawne, bez zmiany dowodu. |
| thm:dg4-symp-positive-intersection | Uściślono lokalny stopień, niezależność wyborów i zgodność sumy lokalnej z globalną; potwierdzono dokładne twierdzenie i wniosek Wendla. |
| cor:dg4-symp-negative-class | Sprzeczność z dodatniością dotyczy różnych obrazów, nie parametryzacji; bez zmiany. |
| def:dg4-symp-exceptional | Reprezentowalność sferą symplektyczną, orientacja i samoprzecięcie; bez zmiany. |
| st:dg4-symp-exceptional-class | Adjunkcja, dodatnia powierzchnia, iloraz przez torsję, podzielność kwadratu; uściślono definicję pierwotności. |
| cor:dg4-symp-minimal-criterion | Torsyjna klasa paruje się na zero; wniosek K3; bez zmiany dowodu. |
| thm:dg4-symp-smooth-minimal | Kierunki implikacji i zakres zewnętrznego wyniku; uściślono odgraniczenie minimalności algebraicznej i struktury Spin-c. |
| st:dg4-symp-canonical-number | Sprawdzono p1, klasę Eulera i sygnaturę; konwencja kwadratu liczbowego. |
| thm:dg4-symp-sum-canonical-number | Rachunek 2(4g−4), przypadki g=0,1,≥2; klasy składników zdefiniowano przed ich użyciem. |
| st:dg4-symp-sum-restrictions | Jawne identyfikacje pełnowymiarowych wiązek stycznych, homotopia J, naturalność c1 i parowania; dopełniono argument Mayera–Vietorisa. |
| thm:dg4-symp-sum-minimality | Zachowano wszystkie trzy przypadki i g>0; opis przeżycia sfery ograniczono do realizacji z małymi otoczeniami. |
| cor:dg4-symp-sum-minimal-factors | Wykluczenie przypadku 1, przypadki 2–3; bez zmiany dowodu. |
| thm:dg4-symp-lefschetz-sum-minimal | Uzupełniono argument stopnia, sferycznej sekcji, relatywnej minimalności i przypadku produktu zgodnie z Usherem §4; nie zastępowano zewnętrznego twierdzenia fikcyjnym dowodem. |
| cor:dg4-symp-en-minimal | Sekcje E(1), relatywna minimalność, uzgodnienie pól i izotopia, przeniesienie minimalności na model Kählerowski. Uzupełniono rachunek klasy kanonicznej na sekcji. |

## Zmiany lokalne

1. typy klasy kanonicznej i parowania
2. dualność i współczynniki
3. parowanie rzeczywiste
4. antyliniowość
5. lokalny indeks przecięcia
6. literówka
7. lokalizacja perturbacji
8. pierwotność
9. minimalność algebraiczna
10. krzywa wymierna jako sfera
11. struktury Spin c
12. kontekst klas sumy
13. deklaracja w twierdzeniu
14. identyfikacja wiązek
15. Mayer-Vietoris
16. małe otoczenia
17. włókno F
18. relatywna minimalność i ściągalny cykl
19. argument Ushera
20. Moser w modelu E(n)
21. nietorsyjność włókna i parowanie

Kontrola zewnętrznych wyników w związku z naprawą: C. Wendl, arXiv:1706.05540v2, tw. 2.3 i wn. 2.4 (dodatniość i skończoność przecięć); M. Usher, arXiv:math/0606543v3, §4, dowód wn. 1.2 (stopień na wyjątkowej sferze, przypadek sekcji). Zachowano oznaczone w rozdziale wyniki zewnętrzne jako takie. Nie otwierano audytów matematycznych zależności.

## Świadectwo statyczne

- 1027 wierszy; 17 jednostek, 11 dowodów, 6 sekcji, 0 nowych formalnych przykładów.
- 18/18 unikatowych etykiet; 15/15 lokalnych i 29/29 kwalifikowanych wystąpień odsyłaczy rozpoznano źródłowo (25 różnych celów).
- Zgodne otwarcia/zamknięcia środowisk, bilans nawiasów klamrowych; kontrola statyczna, nie kompilacja.
- 8/8 bezpośrednich zależności po odczycie ich blobów bez zmian:
  - `685e70d3edf35c972a129a31fbe4c4a5295bf888` — `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/DG4-13-nierownosci-adjunkcji-i-klasy-podstawowe.tex`
  - `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` — `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`
  - `6ca2a0ebab41272f9fe760022f040f85057b8af4` — `chapters/pl/algebraic_geometry/06-powierzchnie-algebraiczne-przeciecia-rozdmuchania-i-szczegolne.tex`
  - `04fdfbdc561f5b62fb655e7a5232b9a4c36a213c` — `chapters/pl/algebraic_geometry/08-geometria-biwymierna-i-modele-minimalne-powierzchni.tex`
  - `4edbc7f58b2b2d771afdf9b682be867200d02c8d` — `chapters/pl/graph_and_knot_theory/32-niezmienniki-seiberga-wittena-i-egzotycznosc-rozmaitosci-parka.tex`
  - `21583003c5ade726c9691d1a839eb0f56e7788ce` — `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera.tex`
  - `cf2e1e33995582d9bf75c6709a02ac6291f3b0ef` — `chapters/pl/graph_and_knot_theory/26-wymierna-kontrakcja-od-grafow-plumbingowych-do-egzotycznych-cz.tex`
  - `b2014aa408023686a366762d3341bf56041bef65` — `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex`

Rozdział nieaktywny. Nie nadawano formalnych statusów ani nie uruchamiano CI/PDF/resolvera produkcyjnego. Następnie jeden wspólny E3/DG-01 całego DG4-15, później S3/R3, izolowany odbiór techniczny i wspólna aktywacja P0.
