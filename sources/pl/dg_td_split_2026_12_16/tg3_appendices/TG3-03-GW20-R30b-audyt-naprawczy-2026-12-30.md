# Etap 88 — TG3-03: audyt naprawczy (30.12.2026)

- Odczyt źródła: `3a30f3bc5f8a73acc83b8eb6ddb267fb48a2c4ea`; podstawa zapisu: `c8c53e65f193fb7565fb9e25f11930cb029d0166`.
- Kandydat: [TG3-03](TG3-03-kandydat-wypelnienia-dehna-i-forma-splecenia.tex), blob przed `ff905e68d213f35fd03adb74024c2a4d4c229e2e`, po `cd4faf976cb601b83cbf86c4f2aed4144632230d`.
- Geneza: GW-20 i R30b, etap 87; bez nowych przykładów, twierdzeń ani rysunków.
- Zakres: całość 14 jednostek, 5 dowodów (w tym idea dowodu zewnętrznego), 2 przykłady; odczyt naprawczy, nie formalne E3/DG-01 ani DK-01.

## Naprawy

1. kategoria i orientacje
2. nachylenie
3. sklejenie
4. van Kampen
5. abelianizacja
6. p=0
7. wymierna sfera
8. typ i przecięcie
9. niezdegenerowanie
10. wspólny mianownik
11. symetria
12. PD i Bockstein
13. naturalność
14. macierz i trywialny przypadek
15. homologia i r=0
16. para W,M
17. restrykcja klas
18. Bockstein W
19. parowanie
20. znak w orientacji brzegu
21. p=0 i ±1
22. twierdzenie zewnętrzne
23. sklejanie i g=0
24. ruchy Kirby
25. orientowane rozmaitości
26. det P
27. forma algebraiczna
28. czterorozmaitość

### Najważniejsze rozliczenia matematyczne

- Wypełnienie: znak bazy nie musi być dodatni, rozstrzyga orientacja obu torusów. Przedłużenie różnicy sklejeń i identyczność na N dają homeomorfizm względny. Van Kampen działa również bez iniektywności peryferyjnej.
- Forma splecenia: wspólny mianownik, zmiany cykli przez brzeg, symetria z przecięcia, homomorfizm łączący z ciągu współczynników i dualność z kierunkiem zgodnym z AT-11. Dla orientowanego brzegu znak ujemny pochodzi z odjęcia kobrzegu przedłużonego kołańcucha; stopień dwa w formule kapowej daje dodatni znak naturalności względem brzegu. Parowanie po przestawieniu czynników ma znak dodatni (stopnie 1 i 2). Nie utożsamiamy samej macierzy z pełnym niezmiennikiem topologicznym.
- Przykłady historyczne: p=0, p=±1 i nachylenie meridianu; obliczenie -1/p; dla p=±3 automorfizmy Z/3 mają kwadrat 1, formy różne. Nie rozszerzono listy przykładów.
- Lickorish–Wallace: przyjęte zewnętrznie generowanie grupy klas odwzorowań i realizacja skrętu chirurgią; wskazany przypadek g=0. Kirby: twierdzenie zewnętrzne, rachunek kongruencji i stabilizacji dowodzi niezmienniczości algebraicznej, nie zupełności. Pusta i osobliwa macierz rozróżnione; rozdzielny blow-up zmienia ślad 4D, nie brzeg 3D.

## Pokrycie jednostek

| Wiersze po naprawie | Jednostka | Zakres |
| --- | --- | --- |
| 18–63 | Wypełnienie Dehna (definicja) | odczyt naprawczy |
| 64–109 | Grupa fundamentalna po wypełnieniu (stwierdzenie) | odczyt naprawczy |
| 110–147 | Homologia wypełnienia zewnętrza węzła (przyklad) | odczyt naprawczy |
| 148–167 | Wymierna sfera homologiczna (definicja) | odczyt naprawczy |
| 168–193 | Forma splecenia torsyjnego (definicja) | odczyt naprawczy |
| 194–295 | Dobra określoność formy splecenia (stwierdzenie) | odczyt naprawczy |
| 296–433 | Forma splecenia z macierzy chirurgii (twierdzenie) | odczyt naprawczy |
| 434–459 | Chirurgia na pojedynczej składowej (przyklad) | odczyt naprawczy |
| 460–503 | Twierdzenie Lickorisha--Wallace'a o prezentacji chirurgicznej (twierdzenie) | odczyt naprawczy |
| 504–520 | Ruchy Kirby'ego dla splotów z ramowaniem (definicja) | odczyt naprawczy |
| 521–530 | Twierdzenie Kirby'ego dla chirurgii integralnej (twierdzenie) | odczyt naprawczy |
| 531–538 | Uwaga (uwaga) | odczyt naprawczy |
| 539–613 | Algebraiczna niezmienniczość macierzy chirurgii (stwierdzenie) | odczyt naprawczy |
| 614–641 | Uwaga (uwaga) | odczyt naprawczy |

## Kontrola źródłowa

- 641 wierszy, 6/6 etykiet zachowanych w tej samej kolejności, 1/1 odsyłacz lokalny, 18/18 odsyłaczy kwalifikowanych, 14 różnych celów, każdy dokładnie raz w pliku właściciela.
- Stos środowisk pusty, bilans nawiasów 0, brak nowych ilustracji. Nie wykonywano CI ani PDF.
- Zależności: źródła GW-20 i R30b oraz TWZ-13, AT-04, AT-11, GW-22, TGRF-14 i TGRF-16 sprawdzone na konkretnych blobach.

- `chapters/pl/knot_theory/13-uzupelnienia-wezlow-i-chirurgia-dehna.tex` — `e02dab2b5b3193803cdce9cfd89577d7117fbb56`
- `chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex` — `2f9c415001ae94d1a5b61d542f3aa7733f178f40`
- `chapters/pl/graph_and_knot_theory/22-wezly-i-rozmaitosci-czterowymiarowe.tex` — `36f84b6cf5c4899a46ccb144aeb070837fb90db3`
- `chapters/pl/topological_graph_theory/14-diagramy-heegaarda-grafy-przeciec.tex` — `1e19853af4db83f549ffde5d5b5d3fd8900d7d0e`
- `chapters/pl/topological_graph_theory/16-grafy-wazone-plumbing-i-operacje.tex` — `f6e1e7b7e80907c011abcd62cc1772bf16de8ca2`
- `chapters/pl/graph_and_knot_theory/20-uzupelnienia-wezlow-geometria-i-chirurgia-dehna.tex` — `7ea7070d1c71fdce3c04de9d7d749f2e989ea7a9`
- `sources/pl/differential_geometry_review_2026_12_16/tex/rozdzialy/30b-geometrizacja-thurstona.tex` — `3e64d75b941d217cdcd01e933cbe499059d6539a`
- `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex` — `86ce39eb155ae126f3da4c4a03d806e0618a2f0a`

Trzy odsyłacze GW-22 pozostają przy historycznym aktywnym właścicielu do migracji TD4-02/03. Kotwica TGRF-16→GW-20 jest fizycznie obecna w nieaktywnym TG3-03; nie aktywowano aliasu. GW-25 nadal otwarty.

**Następnie:** Etap 89 — TG3-03: wspólny bezpośredni odczyt E3/DG-01 całości kandydata GW-20/R30b, oddzielnie teoria/dowody/przykłady. Następnie S3/R3 z DK-01 i odbiór techniczny; potem GW-22/25.
