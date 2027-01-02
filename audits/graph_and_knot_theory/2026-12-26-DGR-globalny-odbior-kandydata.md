# Dyskretna geometria różniczkowa i topologia obliczeniowa — globalny odbiór

Stan: 12/12 rozdziałów odebranych, raporty rozdziałowe
dotyczą dokładnych blobów. Kompletny kandydat w
sources/pl/gw_split_2026_12_25/dgr. Historyczny GW
pozostaje aktywny; pełny odbiór produkcyjny
pięciu tomów nastąpi po TWZ i migracji.

## M — spójność matematyczna
- DGR01–03: metryki sympleksów, kryterium Grama,
  przestrzeń metryczna, geodezyjność i stożki,
  Gauss–Bonnet z brzegiem, miara defektów i
  holonomia, Delaunay/Voronoi (także przypadki
  zdegenerowane i dane ważone). Warunek geometrycznego
  podziału i ostrokątności odróżniony od samej
  incydencji. Nie podmieniamy metryki kompleksu
  na metrykę jego jednowymiarowego szkieletu.
- DGR04–06: dodatnia półokreśloność całej
  energii kotangensowej a nieujemność wag,
  dokładna i diagonalna masa, jądro i problem
  Dirichleta, jawny kontrprzykład maksimum,
  rozkład Hodge'a z poprawnym sprzężeniem dla
  macierzy Grama, operator Greena, parowanie widm,
  ślad cieplny, właściwe znaki komórek dualnych,
  pozytywność modelu ostrokątnego, rekonstrukcja
  Whitneya w każdym stopniu, komutacja z różniczką,
  dodatnie masy niezależnie od ostrokątności.
  Porównania mas i zbieżność lokalna nie są
  obietnicą zbieżności operatorów bez dodatkowych
  hipotez. DGR06 kontrola kształtu zasila DGR12.
- DGR07: trzy niezależne definicje krzywizny
  grafów, różne normalizacje jawnie rozróżnione,
  skończona dualność transportowa w ścisłym
  zakresie zweryfikowanego twierdzenia PRMO05,
  kontrakcja transportowa, CD produktów.
- DGR08–10: grafy Reeba dla powierzchni oraz
  wszystkich dodatnich wymiarów, surjekcja pi1
  i ograniczenia rekonstrukcji, CP2 jako konkretny
  przykład odmienności homologii przy tym samym
  grafie, całkowitoliczbowe redukcje Morse'a,
  rozróżnienie kolapsu i ogólnego parowania,
  redukcja zgodna z filtracją, graf połączeń
  i znaki incydencji dyskretnej również na
  nieorientowalnych powierzchniach, odróżnienie
  mod2 od danych całkowitych.
- DGR11–12: ogólny rozkład przedziałowy
  przez redukcję kolumn bez przyjmowania
  klasyfikacji modułów jako dowodu, filtracje
  Cech/Rips z jawną normalizacją, algebraiczne
  twierdzenie izometryczne jako jawny zewnętrzny
  wynik, a nie wniosek z samych rang;
  kontrola kształtu i kontrprzykład chudego
  trójkąta, konforemna aproksymacja H0^1
  na ustalonym płaskim obszarze, zbieżność
  widm exact/lumped na podstawie PDE18
  i form z DGR04, brak nieuprawnionego
  uogólnienia na zmienne rozmaitości.
- Wszystkie 12 dedykowanych testów kandydatów
  ponownie wykonano — PASS. Testy są kontrolami
  modeli i nie zastępują dowodów, a przypadki
  z literatury są jawnie oznaczone.

## DG-01, E3/R3/S3
62 sekcje i podsekcje, 38 definicji, 113
dowodów, 42 przykłady, 17 TikZ, 219 etykiet.
Każdy z 12 rozdziałów ma dwa audyty matematyczne
i dwa przejścia DG01 oraz E3/R3/S3 w raporcie.
Sprawdzono 164/164 lokalnych referencji i
48/48 kwalifikowanych, w tym 34 do wcześniej
odebranych kandydatów GRF/AGRF/TGRF zachowujących
stare cele, 7 wewnątrz DGR z zachowaną
kwalifikacją oraz 7 aktywnych zewnętrznych.
Nie traktujemy planowanych adresów jako aktywnych.
26 całek: DGR02 2, DGR04 12, DGR06 10,
DGR12 2. Wszystkie mają jawne zakresy,
zmienną i różniczkę albo miarę. Wzorzec
inwentaryzacji uwzględnia makra przed podkreśleniem.
Globalna delta R3: 3 wystąpienia injektywności
w DGR11 poprawiono na iniektywność, 1
matematyczne „tożsamość” w DGR12 na
„zgodność”. Dokładne nowe i dawne SHA
w raportach. Nie powtarzano dwóch audytów
matematycznych przy zmianach czysto językowych.
Brak sklejonych makr quad/qquad/enspace,
niewyrodzony, „indukcja po” itd.

## Migracja
dgr-migration-map.json: 138 starych i 81
nowych etykiet, 3 aktywa HTML z dokładnymi
kotwicami i blobami, bez kolizji z trzema
poprzednimi tomami. 14 etykiet wcześniej
oznaczonych jako przygotowane fragmenty DGR
zostało w pełni rozliczonych tutaj
(GW13 4, GW16 10). Pozostaje 77 odrębnych
etykiet we fragmentach TD/DG czekających
na potwierdzenie aktywnych właścicieli.
W czterech tomach łącznie 1469 etykiet
(w tym 1102 stare) i 52 stare ilustracje HTML.
GW14,15,51,54,55,56 w całości rozliczone;
GW13 i GW16 rozliczone wspólnie z TGRF.
Dawne źródła mają zgodne SHA z inwentaryzacją
bazową. Delta DGR08 kieruje odsyłacz o
stabilności do właściwego działu GW56/DGR11.
Nadal nie usuwamy historycznego routingu
przed odbiorem TWZ i właścicieli TD/DG.

## Kompletny PDF
110 stron, 930385 B, SHA256
`cae56f22e01820f7282bb151c4805b706356169759c25270ed6ad45b8e62c951`.
Wszystkie 110 stron mają tekst oraz niepusty
raster; 12 zakładek rozdziałowych, 238
odnośników wewnętrznych do istniejących
nazwanych celów. W kolejnych odbiorach
oględziny obejmowały cały tom, finalnie
sprawdzono również tytuł i strony po
korekcie językowej. 4 łagodne underfull;
brak overfull i ostrzeżeń LaTeX o referencjach.
Komunikaty lokalnych map fontów jak w TGRF,
nie wpływają na czytelność finalnego PDF.
