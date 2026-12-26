# Blok spektralny AL — audyt naprawczy sekcji 1–4

07.12.2026. Wejście: 5b09c55295af00014c6354e7276ed9cd74775549; źródło robocze: drafts/pl/linear_algebra/wartosci-wlasne-i-nierownosci-macierzowe.tex. Zakres: cztery sekcje, pięć dowodów, wszystkie definicje i rachunki w tym zakresie. Odczyt naprawczy, nie czysta stabilizacja.

| Jednostka | Wynik kontroli i korekty |
|---|---|
| Kompresja i Courant–Fischer | Doprecyzowano liniowość T, konwencję iloczynu skalarnego, krotność, dobrze określoność i liniowość kompresji, ograniczenie iloczynu skalarnego, pełne hipotezy twierdzenia, niezerowość przestrzeni przy ekstremach wewnętrznych i rozwinięcie ilorazu. Zweryfikowano oba przecięcia wymiarowe i osiąganie ekstremów na E_k,F_k także przy k=1,n i krotnościach. |
| Weyl | Właściwe indeksy obu nierówności i niezależne bazy własne; poprawne wymiary przecięć. Uzupełniono hipotezy twierdzenia i wniosku oraz definicję dodatniej półokreśloności. |
| Cauchy | Poprawny kierunek obu ekstremów przy ograniczeniu rodziny podprzestrzeni; indeks k+n-m, m=0,n. Jawne hipotezy przestrzeni i hermitowskość podmacierzy. |
| Gerszgorin | Maksymalna współrzędna jest niezerowa; podział prawidłowy, także dla macierzy niediagonalizowalnej; promienie kolumnowe jawne, ścisły odsyłacz do wyznacznika transpozycji, jednostkowa i kryterium widma. |

Nie wykryto fałszywych tez w pięciu dowodach. Korekty definicyjne i szczegółowości wymagają ponownego odczytu. Sekcje 5–7 identyczne. Wszystkie 20 etykiet zachowane, zagnieżdżenie środowisk PASS, 24 różnych celów odsyłaczy sekcji 1–4 istnieje.

Zależności na odczytanym drzewie:
- chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex: 8a6f013ac7452532378293eb6fc01029806e424b
- chapters/pl/linear_algebra/02-wymiar-sumy-proste-i-przestrzenie-ilorazowe.tex: 1c73ece0e8677c04b029b49effb15c2ee9608454
- chapters/pl/linear_algebra/04-macierze-odwzorowan-liniowych-i-zmiana-bazy.tex: c075855bcf6add675869b2af83c5b8c16e26f6ca
- chapters/pl/linear_algebra/06-wyznaczniki-macierzy.tex: c6d7e6cb8f07f6a3fdd8c2fd1310571d5d73e508
- chapters/pl/linear_algebra/12-przestrzenie-euklidesowe-i-unitarne.tex: 171edf2ced4448e5c4c00f9c111edaaa930e51bc
- chapters/pl/linear_algebra/13-ortogonalnosc-i-rzuty.tex: 8b0a14c39af9aa5c87cdf5ec69f453d8257bbef2
- chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex: bee81195df7b4f31eac0b4a1c75628bf0e68d3d7

Dodatkowa kontrola NumPy z ziarnem 20261207: 1920 nierówności Weyla (obie postacie), 288 kompresji ortonormalnych, 576 sprawdzeń przynależności wartości własnej do sumy kół w obu kierunkach, dla wymiarów 1–8 i 8 losowań w każdym wymiarze, macierze zespolone. Wszystkie PASS (tolerancja 1e-10). To kontrola pomocnicza, nie dowód ani pełne CI.

Nie dodano przykładów: osobno proponuje się po jednym przykładzie ilustrującym pośrednią wartość własną, nieprzemienne sumy hermitowskie, kompresję i macierz nienormalną z kołami Gerszgorina. Wymaga decyzji użytkownika. Nie uruchomiono kompilacji, nie nadano statusów. Globalna inwentaryzacja i audyt pozostałych sekcji otwarte.
