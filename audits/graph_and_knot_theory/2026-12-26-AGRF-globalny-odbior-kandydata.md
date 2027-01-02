# AGRF — globalny odbiór nieaktywnego kandydata

14 rozdziałów, 110 sekcji i podsekcji, 154 dowody,
65 przykładów, 23 TikZ, 39 definicji, 351 etykiet
(296 historycznych, 55 nowych), 182 lokalne
odwołania, 41 kwalifikowanych, 16 HTML. Brak całek.
GRF i AGRF mają rozłączne zbiory historycznych
właścicieli etykiet; łącznie zachowują 723 stare
etykiety. Sprawdzono kompletność wszystkich etykiet
historycznych GW02,37,38,39,40,44,46,47,48,49,53
między tymi dwoma tomami.

## Globalne przejścia

1. M/DG-01: 14/14 rozdziałów z dokładnymi blobami
i raportami. Nowe twierdzenia/dowody/narzędzia
poddane dwóm przejściom; zachowane historyczne
bloki mają udokumentowane uprzednie pełne audyty.
Sprawdzono kolejność zależności: model RAM→
przeszukiwania→BST→RB→AVL/B/B+→kopce→
najkrótsze drogi i A*→MST/DSU→skojarzenia→
przepływ→minimalny koszt→zachłanne/DP→parametryzacja.
Przydział węgierski w AGRF10 nie wymaga teorii
przepływów, a redukcja ważonych skojarzeń do
przepływu pozostaje w AGRF12.
2. E3/R3/S3: odrębne testy wszystkich nowych
algorytmów i ilustracji oraz ponowione modele
historyczne w rozdziałach. Wszystkie 10 nowych
skryptów Python i 1 skrypt JS ponownie PASS
w globalnym przebiegu (w tym 54 871 zapytań A*,
6392 sieci Dinica, 1739 grafów Dijkstry,
6505 wyczerpujących par graf/budżet).
Kontrola notacji/komend odstępu: 0 zlepionych
qquad/quad, 0 „tożsamość”, 0 „niesmooth”,
0 „indukujemy po”. Jedna minimalna korekta
leksykalna w AGRF05 („pozostawić stary liść
jako lewy”), rewalidacja balanced.py PASS.
3. Spójność techniczna: dokładna mapa w
`sources/pl/gw_split_2026_12_25/agrf-migration-map.json`
wygenerowana przez `agrf/audit_candidate.py`.
Weryfikacja 182 lokalnych odsyłaczy i 41
kwalifikowanych (37 do GRF, 2 wewnątrz
kandydata przez stare ID, 2 do PRMO-40).
8 odsyłaczy z PRMO-40 ma dokładnie wyznaczonych
właścicieli AGRF; 16 ilustracji ma istniejący
plik, blob i kotwicę. Stare źródła GW i ich
bloby nienaruszone; nie aktywowano nowych ID.
Skład izolowany 133 strony A4, SHA256
`d23d0c2d8a02b0d5352a2367fd2925d9d21e76e9502242bb6196bb734f9c93c0`.
14 rozdziałów w spisie, każda strona niepusta,
bez niezdefiniowanych odsyłaczy i przepełnień;
dziewięć łagodnych underfull ze starej treści,
wizualny przegląd przy każdym rozdziale oraz
finalny spis i delta. Lokalny skład używa
tymczasowej konfiguracji fontów/babel.
Nie utożsamiamy odbioru kandydata z produkcją:
aktywne katalogi, aliasy, Reader, dedykowany
CI i PDF zostaną przełączone po pełnej
walidacji wszystkich pięciu tomów.

Kandydat merytorycznie i technicznie odebrany.
Następny tom TGRF, w szczególności luki
grafowe zależne od wymiaru rozmaitości.
