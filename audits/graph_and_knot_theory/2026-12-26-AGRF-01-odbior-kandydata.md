# AGRF-01 — odbiór kandydata: reprezentacje i model złożoności

Stan: kandydat nieaktywny, bez zmian aktywnych właścicieli etykiet GW.

- Źródło końcowe: `5ce6141f8213946a4c9f30c65cd4661d8c5fc0fc`.
- Historyczne GW-37: `c76d6472ea05ed56479555ee2b8f34828234839b`.
- Pozostała część GW-37 do AGRF-02: `7408e94f8bd76cd4849c2b0bcb7c06c93b6c74c0`.
- 3 dowody, 2 przykłady, 13 etykiet; historyczna etykieta modelu zachowana.

M1: porównano informację kodowaną w trzech reprezentacjach; sprawdzono jednoznaczność konwersji (warunek u<v), zakres indeksowania oraz koszt inicjalizacji i skanowania. CSR: suma stopni, rozłączne przedziały, niezmiennik pozycji i dokładne zapełnienie.

M2: odrębna kontrola grafu pustego, izolowanych wierzchołków, skierowanych łuków, równoległych krawędzi i pętli. Skorygowano oszacowanie m dla grafów skierowanych oraz jawnie wskazano jednostajność oszacowań zależnych od stopnia. Nie utożsamiamy kosztu RAM z kosztem dowolnych wielkich liczb całkowitych.

DG-01 (dwa przejścia): typy danych, zakresy indeksów, definicja O i Theta przed użyciem, złożoność pamięciowa całkowita a pomocnicza, założenia grafu prostego i numeracji. Doprecyzowano stopień i warunki identyfikacji krawędzi.

E3/R3/S3: sprawdzono język, pełne nazwy, notację, składnię poleceń, jedyną kwalifikowaną referencję do GW-01, zachowanie starej etykiety, rozdzielenie historycznego bloku modelu od następnego rozdziału. Rozdział bez całek. Nie powtarzamy teorii grafów z pierwszego tomu.

Test `test_agrf01_representations.py`: wszystkie 1100 prostych grafów nieskierowanych na 0–5 wierzchołkach, 70 prostych grafów skierowanych na 0–3 wierzchołkach, osobny przypadek pętli/krawędzi równoległych, 13 etykiet — PASS.

Lokalny podgląd rozdziału: 6 stron, SHA256 `0b7dead14297d503026d1427586f1f2642a13e5f17c7e27ff2581103274b3d6b`, przejrzano wszystkie strony, tabelę, spis treści; bez ostrzeżeń końcowego składu. Lokalna konfiguracja fontów i babel wyłącznie w tymczasowej kopii. Odbiór produkcyjny CI i aliasów dopiero podczas przełączenia wszystkich pięciu tomów.
