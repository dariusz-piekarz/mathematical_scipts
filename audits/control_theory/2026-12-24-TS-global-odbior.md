# TS-00–27 — trzy globalne audyty (2026-12-24)

Pierwsza baza audytu: `939507e28e87c5226b567e4862290fa00bbdcd5c`. Baza zapisu: `1c508da9c41f05511c5a6e67fd148bfad5d5190e` (równoległa zmiana wyłącznie application/frontend/preview.js; zachowana).
Porównano 28/28 blobów TS oraz 28/28 lokalnych źródeł LA
z dokładnym drzewem ITER6; zgodność 56/56.
Wszystkie 28 rozdziałów mają osobne raporty
matematyczne i DG-01 oraz testy; nie ponawiano pracy
na niezmienionych dowodach.

## 1. Spójność matematyczna i zależności

Odczytano układ, cele, podsumowania i przekrojowe
zależności: TS00–05 (model, Lapunow, sterowalność,
gramiany i realizacje), TS06–09 (Riccati,
uogólnienie hipotez, układ niestacjonarny,
sprzężenie i obserwacja), TS10–17 (stabilność,
charakterystyki, dyskretyzacja, ograniczenia i
filtracja/LQG), TS18–22 (zasada maksimum,
programowanie dynamiczne, MPC, nawiasy i
linearyzacja), TS23–27 (ISS/pasywność, małe
wzmocnienie, synteza H∞, redukcja i numerics).
Sprawdzono rozróżnienia: stabilność stanu
versus BIBO; stabilizowalność versus pełna
sterowalność; wykrywalność i minimalność,
skończony versus nieskończony horyzont,
ciągły versus dyskretny czas, realizacje
stabilne versus stabilne transmitancje,
warunki konieczne PMP versus wystarczające
warunki weryfikacji HJB. 
Normę maksimum z TS10 odróżniono
jawnie od euklidesowej normy wartości
sygnału w TS24, na skalarnych przykładach
są zgodne. TS25 i TS26 wykorzystują
wykazany w TS24 związek L² i H∞;
TS27 nie powtarza teorii istnienia CARE,
lecz daje nową metodę obliczeniową.
Zależności między rozdziałami: 254 wystąpienia,
88 różnych par przed doprecyzowaniem normy;
13 odsyłaczy do późniejszych rozdziałów
to wyłącznie zapowiedzi (TS00, TS03, TS06),
nie użycie jeszcze nieudowodnionych twierdzeń.

## 2. Notacja i odsyłacze

28 rozdziałów, 205 sekcji, 243 dowody,
129 przykładów, 133 twierdzenia, 32 lematy,
50 stwierdzeń, 28 wniosków, 84 definicje,
791 etykiet, 262 całki, 19 rysunków TikZ.
Kontrola 262 wystąpień całek: wszystkie
z jawnym obszarem lub granicami, zmienną
i różniczką lub miarą; dwa przypadki
automatycznie oflagowane z powodu przerwania
wiersza (TS07:804, TS19:621) ręcznie sprawdzone
jako poprawne. Nie zamieniano klasycznych
całek Riemanna na Lebesgue'a.
Potwierdzono nazwy i typy norm,
podprzestrzeni, operatorów i obiektów
probabilistycznych; matematyczne znaczenie
lokalnych map w TS21.
Przenieśliśmy 21 wystąpień dawnych
odsyłaczy z lokalnego ref do atlasref,
z dokładnymi celami LA-14,19,20,21,22,23,24
(weryfikacja 9 etykiet i ich nazw w rzeczywistych
źródłach); z książki TS usunięto zależność
od pliku linear_algebra.aux. Nie zmieniano LA,
nie kompilowano LA. Po zmianie 8 rozdziałów
(01,02,03,04,05,07,21,24) odbiór wyłącznie
delty, bez ponawiania obliczeń niezmienionych.

## 3. Język polski

Odrębna kontrola terminologii całego tomu:
pełne nazwy twierdzeń i metod, „identyczność”,
„odwzorowanie”, „niegładkie”, „zwartość ciągowa”,
„wartości osobliwe”, „niezdegenerowany”.
W TS03 i TS21 ujednolicono wszystkie użycia
„ranga” do „rząd”, z prawidłowym uzgodnieniem
gramatycznym. Odniesienia do nazw własnych
twierdzeń pozostają pełne. Angielskie nazwy
w nawiasach przy definicjach (ISS, MPC, LMI,
bounded real lemma) są wyjaśnieniami terminów,
nie zastępują polskich nazw.

## Odbiór techniczny

Oddzielono krok manifestu TS od wcześniej
blokującego go manifestu AL w istniejącej bramce.
Dodano wąski workflow składający jedynie TS,
bez plików pomocniczych AL, z kontrolą 28 rozdziałów,
niezdefiniowanych odsyłaczy, duplikatów i przepełnień.
Odbiór hostowany i formalizacja rejestrów
w odrębnym raporcie po ukończeniu CI.
