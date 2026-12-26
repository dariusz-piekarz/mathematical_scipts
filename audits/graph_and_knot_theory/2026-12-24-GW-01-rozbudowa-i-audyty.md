# GW-01 — podstawy teorii grafów, rozbudowa i pełna kontrola

## Zakres rozdziału

Zachowano siedem sekcji, pierwotne etykiety, numerację sekcji
i dotychczasowe ilustracje. Rozszerzenia we właściwych miejscach:
automorfizmy i homomorfizmy, suma rozłączna i pełna,
grafy pełne wielodzielne, graf liniowy, iloczyn kartezjański,
bezpośredni i silny, macierz sąsiedztwa a izomorfizm,
automorfizmy ścieżek i cykli, odległość w iloczynie kartezjańskim.
Rozdział: 19 bloków proof (12 wcześniejszych, 7 nowych),
16 przykładów (10 wcześniejszych, 6 nowych),
33 etykiety, 10 rysunków TikZ (3 nowe) i 6 subsekcji.
Poprawiono kolor wyróżnienia wierzchołków nieparzystego stopnia
w zastanej ilustracji stopni. Dodano interaktywny graf iloczynów
ścieżek z lokalnym Plotly, trzema typami iloczynu, dwoma
parametrami i wyróżnianiem sąsiadów zaznaczonego wierzchołka;
rejestracja przy sec:gw-graph-products.

## M1 i M2

M1 obejmował wszystkie 12 wcześniejszych dowodów:
lemat o uściskach dłoni (pętla liczy się dwukrotnie),
parzystość i regularność, dopełnienie, potęgi macierzy
sąsiedztwa, trójkąty, usuwanie zamkniętego fragmentu
spaceru, klasy spójności, metrykę, nieparzysty spacer i
kryterium dwudzielności, kryterium Havla--Hakimiego oraz
dowód konieczności i wystarczalności kryterium Erdősa--Gallaia.
W szczególności sprawdzono wymianę dwóch krawędzi w
Havlu--Hakimim oraz niezależnie trzy kroki dowodu
Erdősa--Gallaia: maksymalizację stopnia r, parzystość
niedoboru, istnienie sąsiada spoza sąsiedztwa r i
zachowanie ograniczeń częściowej realizacji. Sprawdzono
przypadek u=w w ostatniej operacji oraz n=0 i n=1.

Dla nowych siedmiu dowodów M1 kontrolował definicje
morfizmów oraz skończoność w dowodzie bijektywnego
endomorfizmu, rozłączne klasy krawędzi sum i dopełnień,
sąsiedztwa w grafie liniowym (brak krawędzi równoległych
jest tu istotny), trzy iloczyny i zliczanie stopni,
prawidłową orientację indeksów permutacji macierzy,
automorfizmy P_n i C_n oraz nierówności w formule
metrycznej. M2 odtworzono przez alternatywne
zliczenia (krawędzie przez pary, stopnie przez sąsiedztwa,
odległości przez rzuty i BFS, automorfizmy przez
enumerację permutacji); ponownie prześledzono
argumenty wszystkich wcześniejszych dowodów.
Żadna z nowych konstrukcji nie wymaga dodatkowego
założenia o spójności poza twierdzeniem o odległości.
Stwierdzenia nie przenoszą wzorów dla grafów prostych
na multigrafy bez odpowiednich zmian.

## DG-01 w dwóch przejściach oraz E3/R3/S3

Pierwsze przejście obejmowało typy grafów, dziedziny
odwzorowań, przypadki puste, n=0, n=1, konwencję
macierzy pustej, rozróżnienie sąsiedztwa i incydencji,
niezależność realizacji od przecięcia rysunku,
definicje spaceru/szlaku/ścieżki i klas spójności.
Drugie sprawdzenie objęło kolejność definicji, wszystkie
kwantyfikatory i rzeczywiste kroki dowodów, w tym
rozłączność zbiorów w każdym zliczaniu, prawidłowe
indeksy macierzy permutacji oraz warunki zastosowania
lematu o usuwaniu powtórzeń. Nie utożsamiamy izomorfizmu
z bijektywnym homomorfizmem pomiędzy różnymi grafami.
Wszystkie 16 przykładów skontrolowano, 6 nowych
sprawdzono również modelami referencyjnymi. W rozdziale
nie występują całki. Zachowano pełne nazwy kryteriów i
ujednolicono język, typy i polską notację. Szersze
twierdzenia o klasach grafów oraz kolorowanie krawędzi
pozostają w odpowiednich późniejszych rozdziałach.

## Testy i odbiór lokalny

- Zastany niezależny model GW-01: 33868 grafów, 50070
  ciągów stopni; kryteria Erdősa--Gallaia, Havla--Hakimiego,
  ślad macierzy i graf pusty PASS.
- Nowe modele: 744 pary grafów, 1895 permutacji; rachunki
  sum, dopełnień, iloczynów, grafów liniowych, odległości
  i automorfizmów PASS. Rzeczywisty silnik nowej ilustracji:
  48 konfiguracji ścieżek PASS.
- Reader 42 źródła, 801 etykiet, 664/664 odsyłaczy,
  bez braków, niejednoznaczności, duplikacji etykiet
  i błędów parsowania. Etykieta nowego Plotly istnieje.
- Lokalna książka 431 stron, skontrolowane fizyczne
  strony 12–26; obejrzano wszystkie nowo dodane grafiki.
  Odbiór lokalny nie zastępuje produkcyjnego składu
  całej poszerzonej książki na koniec planu.
- Dedykowana bramka graph-and-knot-gw01: modele i
  przeglądarka, desktop i mobilnie; oczekujemy na CI
  po zapisaniu źródeł. Nie oznaczamy testu przeglądarkowego
  jako PASS przed jego faktycznym uruchomieniem.

## Odbiór po zapisie na ITER6

Commit źródłowy 240e4c641964beba559e6b661f11270c11002c7e,
blob 19d8c901f7bec5a65ab02d202f5a669dba432836.
Dedykowany workflow 51620001235: models 159553218387
i browser 159553218921 PASS, wykonano wszystkie trzy
testy modeli i Playwright na desktopie/mobilnie.
Bramka kanoniczna 51620001269 PASS, notacji 51620001222
PASS, język 51620001196 PASS. Końcowy lokalny przebieg
431 stron, bez ostrzeżeń LaTeX, underfull i overfull.
Zakresowo zweryfikowane źródło GW-01, ilustracja i odsyłacze;
produkcyjny PDF całego poszerzonego skryptu będzie wykonany
po realizacji planu. Nie przypisujemy wcześniejszego bazowego
PDF 426 stron do nowego bloba.
