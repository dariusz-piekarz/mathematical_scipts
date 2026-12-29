# DG-02 — jeden pełny odczyt naprawczy, 29.12.2026

Zakres: cały kandydat Wiązki wektorowe i przekroje, bez aktywacji; odczyt wejściowy `dfc7b209b8cde9bafe1e1b9d170611fd541d078e`, zapis względem `4e2e923cdf65c1d243fc3e2b96b54fdbe1a9ff39`. Nie powtarzano DG-01 ani prac DG4/TD4. Wejście `df1c798366110e49f131a1e5435436bb095569f5`, wyjście `81059bfeaa1588510bfc5521f9a12db1fe092bfa`.

## Rozliczenie matematyczne

| Zakres | Naprawy i sprawdzone argumenty |
|---|---|
| Definicje i trywializacje | Zakres rzeczywisty, stały rząd (w tym zero), surjekcja, włókno, ograniczenie, sekcje ciągłe i gładkie, ramka i dualna. |
| Möbius | Relacja, lokalne reprezentanty, topologia ilorazowa, H i drugi aksjomat, ciągłość współczynnika, antyperiodyczność i niemożność globalnego przekroju nigdzie niezerowego. Model rysunkowy ograniczony do pasa; wszystkie dotychczasowe rysunki bez zmian. |
| Tautologiczna RP1 | Wykresy i trywializacje, znak g21 z normalizacji, dyfeomorfizm baz z lokalnym wzorem, izomorfizm i jego odwrotność, nietrywialność; naprawiono literówkę we wzorze współczynnika. |
| TM i T*M | Topologia określona przez lokalne współrzędne, kolejność sprawdzenia aksjomatów, atlas maksymalny, transformacja Jacobiego i odwrotnej transpozycji, rzutowania. |
| Ramki | Uporządkowana baza, lokalny wyznacznik i odwrotność, współrzędne dualne, kryterium trywialności, przykład na R². |
| Kocykl i sklejanie | Gładkość kolumn, relacja równoważności, zgodność lokalnych bijekcji, topologia, H, drugi aksjomat, struktura gładka, zgodność topologii ilorazowej i jednoznaczność przy ustalonych trywializacjach. |
| Sekcje lokalne, grupa strukturalna i operacje | Warunki zgodności w obu kierunkach, gładkość przez zgodne pochodne na końcach, gładki iloczyn skalarny i Gram–Schmidt, suma na wspólnym pokryciu, dualna z zachowania parowania. |
| Ograniczenie, podwiązka, iloraz, cofnięcie | Cztery jawne definicje z typami i dowodami gładkości; dostosowana ramka, blokowy kocykl, ciąg dokładny, cofnięcie jako podrozmaitość produktu, funkcje przejścia przez złożenie. |
| Normalna | Kanoniczny iloraz TM|S/TS; lokalne współrzędne w mapach plasterkowych, dokładność, rozszczepienie metryczne przez macierz Grama, przypadki skrajne, przykłady normalnej środkowego okręgu Möbiusa i przekątnej. |
| Zastosowania Grassmannianu | Gauss przez niezerowy minor, identyfikacje cofnięć w modelu ilorazowym, parabola (pochodna 2, normalna), zanurzenie wiązki na zwartej bazie przez funkcje odcinające i lokalne ramki; przypadek rzędu 0 i baza pusta. |

## Granice własności

- DG16, w. 769–902, blob `91f9761129cc03d5553ecd130059071df873f3a0`: sześć etykiet (sekcja, definicja, ciąg dokładny, rozszczepienie, dwa przykłady) ma teraz cel w kandydacie DG-02. Powtórzenie blokowego dowodu zredukowano do zastosowania ogólnej konstrukcji ilorazu; zachowano jego rachunek. Rozszczepienie i oba przykłady zmigrowano wraz z uzupełnieniami. Otoczenie tubularne, obramowania, kolnierz, Whitney, chirurgia i węzły nie zostały przeniesione. Przy aktywacji należy usunąć powtórzenie i przebudować odsyłacze w starym DG16, nie wcześniej.
- DG04-u14–16, blob `0610a87079855dc2ee98070e5cc27778c5e28ded`: Gauss, parabola, zanurzenie wiązki. Użyto nowszej, pełniejszej wersji LA-25, blob `09ede1d6fa6c79768fb38419d2c4c4c8edf57e26`, dostosowując normalną do ilorazu i jawnego cofnięcia. Historyczna etykieta thm:grass-gauss w DG-02. Cztery kwalifikowane odsyłacze do istniejących etykiet LA-25 sprawdzono źródłowo; liniowa teoria (atlas, styczna, tautologiczna, Plücker) pozostaje w LA-25. AT13 zachowuje klasyfikację homotopijną. Fizyczne usunięcie powtórzonych zastosowań z LA-25 i starych rozdziałów wymaga uzgodnionego centralnego przełączenia; w tym commicie wszystkie aktywne źródła bez zmian.
- DG-01, blob `8903ab26a5e4b474c284344ea41f1a7b850bcde7`: zwykłe odsyłacze do rozmaitości, różniczek, reguł transformacji, podrozmaitości i funkcji odcinającej mają istniejący cel. Nie zmieniano DG-01.

## Kontrole

- Pełny odczyt naprawczy 4/4 sekcji, pierwotne 20 jednostek w środowiskach i tekst ciągły; na wyjściu 31 jednostek, 5 bloków dowodów (3 historyczne oraz 2 przeniesione), 11 przykładów (8 historycznych, 3 przeniesione).
- Etykiety: 15/15 pierwotnych zachowanych, 7 przeniesionych, 4 nowe; 26 łącznie, bez duplikatów wewnątrz kandydata. 6/6 TikZ identyczne tekstowo. Środowiska zbilansowane. Odsyłacze zwykłe lokalnie/na DG-01 mają cel, 4/4 kwalifikowane mają wskazaną etykietę LA-25 (nie jest to produkcyjny resolver).
- 53 pomocnicze kontrole numeryczne znaku ramki, normalnej paraboli, różnicy i normy na przekątnej oraz rzutu w metryce dodatnio określonej; maksymalny błąd bezwzględny 1.7763568394002505e-15. Nie zastępują dowodów, a przy dalszych audytach nie ponawiamy niezmienionych rachunków bez konkretnej wątpliwości.
- Modyfikacje: 50 grup zmian (plus lokalne końcowe uściślenia).
- Rozdział pozostaje nieaktywny. E3/DG-01, R3/S3 z DK-01, odbiór techniczny i CI/PDF otwarte. Następna iteracja: jeden wspólny E3/DG-01 pełnego DG-02, potem S3/R3 zgodnie z procedurą.

## Zakresy na aktualnym blobie

- 18–1563: \section{Wiązki wektorowe}\label{sec:wiazki-wektorowe}
- 1564–2070: \section{Funkcje przejścia i operacje na wiązkach}
- 2071–2256: \section{Wiązka normalna podrozmaitości}
- 2257–2416: \section{Zastosowania grassmannianów do wiązek}
