# Topologiczna teoria grafów — globalny odbiór kandydata

Stan: 20/20 rozdziałów odebranych, wszystkie rozdziałowe
raporty dotyczą dokładnych blobów źródłowych.
Kandydat znajduje się w sources/pl/gw_split_2026_12_25/tgrf;
historyczny GW pozostaje aktywny. Nie deklarujemy jeszcze
produkcyjnej aktywacji ani globalnego CI pięciu tomów.
Odbiór obejmuje kompletny tom, nie PDF częściowy.

## M — spójność matematyczna tomu
- Rozdziały 1–3: realizacja i warunek lokalnego wymiaru,
  CW i grupa fundamentalna, nakrycia, metryki grafowe.
  Graf rozgałęziony nie jest rozmaitością jednowymiarową.
- 4–8: planarność, Euler, przejście od abstrakcyjnego grafu
  do zanurzenia komórkowego i pełnej danej sklejania,
  rodzaje powierzchni, nieorientowalność, dualność
  i homologia z odpowiednimi współczynnikami.
- 9–12: graf z (n+1) kolorami jako dane n-sympleksów,
  reszty, ogniwa i rozróżnienie pseudorozmaitości od
  rozmaitości PL, warunki dozwolonych dipoli. Przykłady
  4-kolorowanych kodów S3 i przestrzeni soczewkowych
  nie zakładają, że sam graf nierozróżniający kolorów
  określa przestrzeń. Graf przestrzenny wymaga osadzenia.
- 13–17: grafy JSJ, diagramy Heegaarda, pięciokolorowane
  kody 4-rozmaitości i trisekcje, grafy plumbingowe,
  dualne komórki i ruchy Pachnera w wyższych wymiarach.
  Opis kodu i dane niezbędne do rekonstrukcji są
  odróżniane od niezmiennika i pełnej klasyfikacji;
  kategorie topologiczna, PL i gładka są jawne.
  Wyniki dotyczące właściwych chirurgii, cechowania
  i klasyfikacji pozostają w rzeczywistych starych
  właścicielach do potwierdzenia docelowego TD/DG.
- 18–20: grafy Cayleya i Bass–Serre opierają się na
  wczesnych pojęciach nakrycia i metryki; końce
  odróżniono od brzegu Gromowa. Konfiguracje punktów
  bazują na nakryciach i spójności drogowej, nie
  zakładają spójności konfiguracji uporządkowanych.
  Przykłady przedziału, okręgu i triody pokazują różnicę
  między topologią grafu a jego przestrzenią konfiguracji.
- Wszystkie 20 dedykowanych testów TGRF ponownie
  wykonano na odebranych źródłach/testach — PASS.
  Testy są kontrolą szczególnych modeli, a nie
  zamiennikiem uzasadnień 223 dowodów.

## DG-01 i E3/R3/S3 — spójność i kompletność
125 sekcji wraz z podsekcjami, 77 definicji, 223 dowody,
89 przykładów, 47 TikZ, 415 etykiet. Ponownie sprawdzono
rozliczenie wszystkich 20 raportów z rzeczywistymi
blobami. 328/328 lokalnych odsyłaczy i 98/98 odsyłaczy
kwalifikowanych rozwiązanych w obecnych źródłach
lub dokładnych kandydatach (14 aktywnych zewnętrznych,
29 do wcześniejszych tomów, 12 wewnątrz TGRF
z zachowaną starą kwalifikacją, 38 do przyszłych
właścicieli, 5 do dziś aktywnych GW, których właściwe
fragmenty TD są dopiero przygotowane).
Nie traktujemy planowanych adresów jako już aktywnych.
3 całki: TGRF13, h od 0 do 1 z różniczką dh;
TGRF19, zmienne u od 0 do r i theta od 0 do pi,
różniczki du,dtheta. Wszystkie mają jawne zakresy,
zmienne i różniczki. Inwentaryzacja używa poprawnego
wzorca makr całkowych, także przed znakiem podkreślenia.

## Migracja
tgrf-migration-map.json: 241 etykiet historycznych,
174 nowe, 12 zasobów HTML z zachowanymi kotwicami
i dokładnymi blobami. Brak kolizji z GRF i AGRF.
Wspólnie trzy tomy liczą 1250 unikatowych etykiet
(w tym 964 stare) oraz 49 starych zasobów HTML.
91 dodatkowych etykiet należy do dokładnych, nieaktywnych
fragmentów transferowych DGR/TD/DG; żadna z nich
nie jest dublowana w trzech tomach.
Wszystkie etykiety historyczne GW07,09,10,11,12,13,16,
17,21,23,24,25,26,27,34,50,57 rozliczone w trzech
tomach lub we wskazanych fragmentach.
Aktualne źródła tych jednostek mają identyczne SHA
z inwentaryzacją bazową. Pozostałe historyczne jednostki
rozliczymy wraz z DGR i TWZ oraz właścicielami TD/DG.
Nie usuwamy historycznego routingu przed potwierdzeniem
właścicieli, aliasów oraz odbiorem technicznym.

## Kompletny PDF
216 stron; 1547842 B; SHA256
`24cad28f68760e85a5454ca8e71eaec271a6017432e920413dcc9bf2191b5b82`.
Wszystkie strony mają tekst i niepusty raster;
20 zakładek rozdziałowych, 472 odsyłacze wewnętrzne
do istniejących nazwanych celów i 9 zewnętrznych URI.
Oględziny w kolejnych odbiorach pokrywają cały tom;
w finalnym przebiegu ponowiono kontrolę tytułu i zmian
w rozdziale 20. Nie ma przepełnień ani ostrzeżeń LaTeX
o odsyłaczach. 29 łagodnych underfull i 93 komunikaty
lokalnych map fontów (duplikaty ignorowane, brak
domyślnej mapy z zastępczymi mapami fontów).
Osadzone fonty są czytelne i wszystkie strony renderują się.
