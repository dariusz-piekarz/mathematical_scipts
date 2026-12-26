# GRF-01 — podstawy grafów: odbiór nieaktywnego kandydata

Stan bazowy GW-01: blob `19d8c901f7bec5a65ab02d202f5a669dba432836`, DG-01 i E3 zgodne ze źródłem. Kandydat `sources/pl/gw_split_2026_12_25/grf/01-podstawy-teorii-grafow.tex`, blob `ccf6964d0bb332774493f0b6461698541a1d0c0f`. Nie jest to aktywacja GRF ani wycofanie GW. Dokładna historia w inwentarzu migracji.

## Zakres matematyczny i kontrole

Zachowano wszystkie 19 bloków dowodów, 16 przykładów, 10 rysunków TikZ i wszystkie 33 etykiety, porównując identyczność tekstu każdego środowiska. Zmiany w istniejącym tekście to wprowadzenie tomu, nazwa definicji izomorfizmu grafów prostych, przypomnienie działania grup i orbit, rozróżnienie symetrii, sprecyzowanie sumy rozłącznej/topologii ilorazowej w realizacji oraz zapowiedzi innych tomów. Zachowano obie rejestracje HTML przy niezmienionych kotwicach `sec:tg-havel` i `sec:gw-graph-products`. Nie ponawiano odbioru niezmienionych dowodów.

Nowy materiał: dwa twierdzenia, dwie definicje, dwa przykłady, 7 etykiet. Pierwszy odczyt matematyczny i DG-01: w izomorfizmie multigrafów sprawdzono niezależność od kolejności końców, oddzielne bijekcje wierzchołków i krawędzi, równość liczności klas końców, przeciwdziedziny oraz jednoznaczność bijekcji krawędzi dla grafów prostych. W części symetrii sprawdzono działanie na uporządkowanych końcach, przesłanki spójności i istnienia krawędzi, przejścia między trzema rodzajami przechodniości oraz podział na dwie rozłączne orbity bez ukrytej regularności. Doprecyzowano definicję wielokrotności dla obu grafów i pętli oraz puste klasy krawędzi.

Drugi odczyt matematyczny i DG-01 na zmienionym zakresie: odwrotność bijekcji krawędzi wraz z iniektywnością odwzorowania wierzchołków uzasadnia surjektywność na każdej klasie; dla grafów pustych konstrukcja na pustej rodzinie zachowuje poprawność. W dowodzie o symetriach istnienie sąsiada wynika ze spójności i istnienia krawędzi, zatem nie dopuszczamy izolowanych wierzchołków. Dla każdej krawędzi z przechodniości krawędziowej końce leżą w orbitach ustalonej krawędzi, co wraz z brakiem wierzchołków izolowanych daje pokrycie. Rozłączność orbit wynika z istnienia odwrotności i składania automorfizmów. Dla realizacji wybrana kolejność końców określa sklejenie, jej zmiana jest odwracalną zmianą parametryzacji. Odsyłacze AA-03 sprawdzone w źródle: działania grup (`aa:def:dzialanie`) i orbita/stabilizator (`aa:def:orbita-stabilizator`).

R3: kompletne hipotezy i warunki poprawności obu konstrukcji i obu twierdzeń. S3: typy par, bijekcji, rodzin, orbit, uporządkowanych łuków, zbiory źródłowe i docelowe jawne przed użyciem; spójna notacja sumy rozłącznej. E3: oba nowe przykłady policzone bezpośrednio; 2 izomorfizmy multigrafów, K(2,3) krawędziowo ale nie wierzchołkowo przechodni, K(2,2) łukowo przechodni. Stare przykłady identyczne. Brak nowych całek.

## Odbiór techniczny kandydata
- Test `sources/pl/gw_split_2026_12_25/grf/test_grf01.py`: wszystkie stare środowiska zachowane i 40/40 etykiet jednoznacznych; lokalne odsyłacze rozwiązują się; 282 przypadki multigrafów na dwóch wierzchołkach z wielokrotnościami 0–2 (porównanie z enumeracją bijekcji krawędzi) i 771 spójnych grafów prostych do pięciu wierzchołków (enumeracja automorfizmów). W tym 22 grafy krawędziowo, lecz nie wierzchołkowo przechodnie, 19 łukowo przechodnich. Razem 1053 przypadki PASS.
- Bramki terminologiczne typu mapy i najwyższej wagi: 0 naruszeń.
- Izolowana kompilacja latexmk (lokalna konfiguracja map fontów, babel provide, wyłączona ekspansja microtype wyłącznie w kopii podglądowej): 19 stron. SHA-256 `5e24b608546b7db1427a82024f13763579d4834b4c74336cf33bde549311f55f`. Usunięto powtórzoną kotwicę strony tytułowej, log końcowy bez przepełnień, niezdefiniowanych odsyłaczy i powtórzonych kotwic. 19/19 stron przejrzanych w arkuszach renderów, kontrola identyczności po poprawce. Wszystkie 7 nowych etykiet w AUX.
- Próba nieaktywnego tomu nie jest dedykowanym produkcyjnym CI/PDF. Stare GW aktywne, nie zmieniono aliasów. Przejście do GRF-02; formalizacja produkcyjna i testy Reader/HTML po przygotowaniu właścicieli i integracji całego podziału.

W pliku końcowym usunięto jedynie pusty wiersz po ostatnim środowisku (bez wpływu na skład).

Wynik: odbiór merytoryczny i izolowany techniczny kandydata PASS.
