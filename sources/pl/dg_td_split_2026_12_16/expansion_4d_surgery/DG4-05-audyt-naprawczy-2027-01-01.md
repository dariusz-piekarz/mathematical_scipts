# DG4-05 — etap 111: audyt naprawczy operatora Diraca i teorii indeksu (01.01.2027)

Wejście `18bee682e2337b0a4970dd981c15b013e1a7c8fe` (etap 106); wyjście `63121610afb9e393eec5f8a6ce5f7064919f1629` (829 wierszy). Migawka odczytu `617ab0b143900278d30c394e146aa9c5b5e2f5f5`. Podstawa zapisu po sprawdzeniu rozłącznej delty: `9d4236fd140961b207f506231abf3a4025edf3f2` (zmiany poza odczytanymi wejściami i plikami zapisu).
Właściciel: kontynuacja DG/TD, wyłącznie DG4-05. Odczyt całości: 27 grup napraw i końcowe ujednolicenia terminologii/odsyłacza. Nie powtarzano zgodnych rachunków współczynników z etapu 105. Zachowano 15 etykiet, wszystkie 5 dowodów, 13 wystąpień lokalnych, 9 kwalifikowanych, 1 historyczny TikZ (identyczny). Nie dodano przykładów ani nowych wyników niezwiązanych z dokładnym zakresem. Dwa poprzednie raporty pozostają świadectwami przygotowania i podziału.

## Rozliczenie napraw

| Zakres (wejściowe wiersze) | Defekt i naprawa |
|---|---|
| 1–57 | Rozwinięcie ASD, faktycznie używane wyniki zewnętrzne, precyzyjny Fredholm z dziedziną Sobolewa, domknięty obraz, identyfikacja kojądra z jądrem formalnego sprzężenia przez regularność. Dyskretność widma i skończona **krotność**, nie skończone widmo. Iloczyn dla form jednego stopnia. |
| 59–120 | Jądra dla samosprzężonych realizacji i ślad; klasa śladowa wymaga rachunku eliptycznego, nie samej zwartości. Dziedzina pełnego operatora i ta sama identyczność McKeana–Singera. |
| 122–200 | Gradacja przed definicją operatora, koneksja tensorowa, symbol pełny i chiralny, integracja przez części uzasadniająca sprzężenie; formy a klasy charakterystyczne. Formalne korzenie Pontriagina z kompleksyfikacji, normalizacja Cherna–Weila, orientowana forma objętości i jądro kwadratu Diraca. |
| 201–335 | Jawna konwencja R, stopień reszty radialnej i znikanie nawiasów ramy w punkcie, jednolita krzywizna skalarna; wyższe rzędy skalowania z oszacowaniami na zbiorach zwartych, reskalowanie jądra o stałym źródle z czynnikiem objętości. Zachowano znaki i czynniki rozwinięć. |
| 337–415 | Mehler: dla symetrycznej dodatniej macierzy potencjału rozkład na osie; następnie analityczny szereg w B = Ω²/16, nie diagonalizacja macierzy nad pierścieniem form. Funkcja f(v)=√v/sinh√v jest rozumiana jako szereg w v; uzgodniono jądro współczynnikowo i skończone podstawienie nilpotentne. Nie dzielimy przez macierz dwusform. |
| 417–465 | Zewnętrzną lokalizację krótkoczasową odróżniono od twierdzenia Getzlera na R^{2m}; wprost ograniczono zakres do geometrycznego Diraca, wskazano oszacowanie reszty na jądrze modelowym (6), A.1 i twierdzenie główne na s. 113–115 pracy Getzlera. Sama zbieżność lokalna operatorów nie implikuje zbieżności jąder. Jawne przyjęcie jednolitej wersji oszacowań dla danych na zbiorze zwartym. Nie deklarujemy niezależnego dowodu tego kroku analitycznego. |
| 466–534 | Normalizacja przez pary formalnych korzeni krzywizny, rozróżnienie znaku i formy A-daszek; typy danych przeszkody dodatniej krzywizny skalarnej. |
| 536–649 | Operator sygnatury: jawny wymiar 4k, d i δ, samosprzężona gradacja, utożsamienie indeksu ze śladem na harmonicznych; dowód w dowolnym wymiarze 4k poprzez formę przecięcia. Wyprowadzono charakter dualnych spinorów przez komutujące inwolucje i przełączanie znaków, z rozróżnieniem lokalnych form od globalnej wiązki na rozmaitości niespinowej. |
| 651–koniec | Doprecyzowano orientację spinową, metrykę i dodatnią część nieskręconego operatora w wymiarze 8. Liczby 5760, 896 i wzór sygnaturowy bez zmian. |

Źródło użyte do kontroli zakresu kroku analitycznego: [E. Getzler, A Short Proof of the Local Atiyah–Singer Index Theorem, Topology 25 (1986), 111–117](https://www.maths.ed.ac.uk/~v1ranick/papers/getzler.pdf), s. 113–115 oraz dodatek A. Wskazany tekst omawia zbieżność jądra reskalowanego i stosuje A.1 wraz z oszacowaniem (6); raport nie przypisuje samemu A.1 wniosku o dowolnych operatorach. Nie zmieniono rozdziałów DG-14–16, DG4-01, DG4-08 ani archiwów R27/28.

## Kontrole i zależności

- Izolowane skanery bieżących blobów: matematyczny i chart self-test PASS; standardy 0 kandydatów/0 nierozstrzygniętych; terminologia 0 i mapy 0. Bloby: matematyczny `c5ad8265c6a759780b7f42447ea257a9c890bf1f`, chart `01add403cf2cdfbd85a7cd8e2ff2c37638a65fef`, terminologia `12e51cec5a3c92ce2e97c7751606dbd6dde02162`.
- Kontrola statyczna etykiet i odsyłaczy (z kolejnością i wielokrotnością), środowisk, rysunku: PASS. 272 przypadki znaków mnożenia objętościowego Clifforda na klinach w wymiarach 4 i 8; symboliczny test szeregu Mehlera po podstawieniu dwuwymiarowego bloku skośnego i sum charakterów spinorowych dla 2 i 4 płaszczyzn PASS. Testy są pomocnicze, nie zastępują dowodu.
- Pięć blobów zależności zgodnych z poprzednim rozliczeniem; 9/9 fizycznie w podanych źródłach, w tym 4 cele archiwalne (DG-14 ×2, DG-15, DG-16).

| Cel | Blob | Stan / liczba etykiet |
|---|---|---|
| `DG4-08::thm:hodge-asd-index` | `b0a59202372a419ed869e2b4fe341b055310c229` | fizyczny, 1 |
| `DG-15::prop:hodge-symbol` | `1e39f9c86340a5aa8259f8a8635ee278db8bf2cc` | archiwum, 1 |
| `LA-27::ch:lin31-spinory` | `a9707a48758aed713e8fb96018e9d0701cd6ee62` | fizyczny, 1 |
| `LA-27::prop:lin31-spin-chiral` | `a9707a48758aed713e8fb96018e9d0701cd6ee62` | fizyczny, 1 |
| `DG-14::prz:euler-p1-CW-26` | `e4685386ab2ad555ad4c175cb2ab6d864d59296d` | archiwum, 1 |
| `LA-27::prz:lin31-spin2` | `a9707a48758aed713e8fb96018e9d0701cd6ee62` | fizyczny, 1 |
| `DG-14::ch:chern-weil` | `e4685386ab2ad555ad4c175cb2ab6d864d59296d` | archiwum, 1 |
| `DG-16::cor:dirac-dodatni-scalar` | `1e39f9c86340a5aa8259f8a8635ee278db8bf2cc` | archiwum, 1 |
| `DG4-01::eq:hodge-signature` | `2dec6bac83201eb9cbf8d5266a86d445d6e88f27` | fizyczny, 1 |

Nie uruchomiono formalnego E3/DG-01, S3/R3, produkcyjnego resolvera ani CI/PDF; kandydat pozostaje nieaktywny. Mapa etapu 98 i rejestry produkcyjne bez zmian. Weryfikacja analityczna ma jawne zewnętrzne wejście, nie dowód pełnego twierdzenia indeksowego dla dowolnego symbolu.

**Następnie:** Etap 112 — wspólny E3/DG-01 DG4-05 (cały kandydat, szczególnie dowody i rzeczywiste jednostki przykładowe), potem S3/R3 i odbiór techniczny; DG4-07/08 indywidualnie.
