# TGRF-08 — triangulacje, grafy dualne, dane sklejania

Kandydat nieaktywny, blob `ad859aec400fb102eac7ae915e97304c60e5930a`.
Historyczne bloby GW-13 `1960ad259e95a070175128300e32b031a8d973ec`,
GW-16 `ec2514e8ba8ae464058cee9d8070df827b1bfcd3`.
Porównanie z wcześniejszymi audytami z 24 XII: jedyne
późniejsze różnice w obu źródłach to dodanie odsyłaczy
w częściach metrycznych, wydzielonych do DGR.
Fragmenty zachowane dokładnie:
- GW13 metryczne triangulacje → DGR-01: `c0ee2e35657744df19df84e30855d82ef821f4d0`;
- GW16 Hodge → DGR-04: `b869aff79a7060422f8b015524323bd377a90e4d`;
- GW16 laplasjan metryczny → DGR-05: `23f3f0fd087cf1a5c57cca516e9945e646b414bd`;
- GW16 granice rekonstrukcji → DGR-12: `fb4d93b3d69fae06b6cf6dd584d9ff6074a426f8`;
- GW16 mapa wymiarowa i literatura → TGRF-10: `bec4679189312e35a14ef8bd7307beafde8fd10a`.

Etykiety GW13 21/21 (17 TGRF08, 4 DGR01);
GW16 12/12 (1 TGRF08, 3 DGR04, 3 DGR05, 4 DGR12, 1 TGRF10).
Główna etykieta ch:tg-most-geometria pozostaje przy
części Hodge'a, bo późniejsze źródła odsyłają do metryki.
Zachowano wszystkie historyczne dowody obu rozdziałów
(w GW13 jeden odsyłacz kwalifikowany zamiast lokalnego).
Usunięto tylko powtórzenie przykładu sfery i torusa:
pełny przykład i dowód pozostają w przeniesionej sekcji GW16.
W nowym rozdziale 13 dowodów, 6 przykładów, 5 TikZ,
22 etykiety, w tym 4 nowe. Wszystkie cele lokalne istnieją,
GW-06::thm:tg-rank jest rzeczywistym celem historycznym.

M1 delty: częściowe parowanie boków nadal daje domkniętą
relację; wierzchołkowe ogniwo jest spójne, bo każde
utożsamienie naroży następuje przez wspólny koniec odcinka
ogniwa. Wierzchołki ogniwa mają stopnie 1/2, zatem
otrzymujemy okrąg lub przedział, co w stożku daje
dysk lub półdysk. Brzeg jest dokładnie obrazem wolnych
boków. Graf brzegu ma stopień dwa, także gdy jest pętla.
3t=2p+u i chi=v-p-u+t wynikają z liczenia wystąpień
i skończonej struktury CW, nie z wymagania prostoty
kompleksu symplicjalnego. Znaki sklejania odwracają
indukowane orientacje boków, warunek orientowalności
przenosi się z układu rotacji ze znakami. Orientacje
przedłużają się przez dyski i półdyski wierzchołkowe.

M2: odróżniono parowanie boków od dodatkowego
utożsamienia wierzchołków, które może rozspójnić ogniwo.
Weryfikacja rodzaju przez chi i liczbę składowych
brzegu wymaga spójnej powierzchni. Trzeci jawny
model theta (butelka Kleina) ma jedną klasę
wierzchołków, trzy pary boków, dwa trójkąty;
ujemny zestaw znaków wymusza nieorientowalność.
Diagram kwadratowy zachowuje zgodność strzałek
z parametryzacjami sklejeń. Wskazany algorytm
używa klas równoważności oraz składowych i drzewa.
Nie przenosimy kryterium ogniwa stopnia <=2
na wyższe wymiary.

DG-01 dwa przebiegi: typy ilorazu i struktur CW/Delta/PL,
dziedziny sklejanych homeomorfizmów, końce boków,
warunek skończoności i brak dodatkowych identyfikacji,
składowe i pętle, wzory klasyfikacji z brzegiem.
R3/S3/E3: zachowane historyczne dowody i schematy;
nowy schemat torus–butelka Kleina, usunięto zbędne
powtórzenie przykładu, brak całek. Źródła audytów
`2026-12-24-GW-13-rozbudowa-i-audyty.md`,
`2026-12-24-GW-16-rozbudowa-i-audyty.md`.

Test test_tgrf08_partial_pairings.py: 7 jawnych przykładów
(sfera, torus, butelka Kleina, pierścień, wstęga Möbiusa,
jeden i dwa dyski), 5000 losowych częściowych parowań.
Niezależna kontrola ogniw, składowych brzegu i
wyczerpujący test orientacji trójkątów — PASS.
GW13 regresje: 936 powierzchni, 288 podziałów, 250 flipów,
288 podziałów krawędzi, 600 trójkątów, 4800 odcinków,
10 równobocznych modeli — PASS.
GW16: 340 sklejeń, 754 ogniwa, 180 modeli metrycznych,
91 ujemnych wag oraz 101 ustawień zawiasów — PASS.

Skład kumulatywny 90 stron, SHA256
`2ade04fb012b1bd1cedbb3edcb22eee550ce0e00fd5805546513144d486104a9`.
Strony 76–90 sprawdzone wizualnie, 7 odziedziczonych
łagodnych underfull, brak ostrzeżeń i przepełnień.
Bez cząstkowej wysyłki PDF.
