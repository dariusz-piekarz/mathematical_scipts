# GRF-03 — grafy skierowane, kondensacja i turnieje

Źródła: GW-03 `bf258a2948d48898ebc13b7434cc6e427a57dcdf`, GW-45 `5a6f1194452899bb8208cbd7cd77fb64b5faaea1`. Zgodne rejestry historyczne, zachowane źródła aktywne. Kandydat GRF-03 `4d806bd3da30e6a5499675908f43802cb37bc845`; reszta GW-03 przygotowana do GRF-04 `158aed38b45fcdfd95a98046653dc5b5e9c3d97d`.

| Zakres | Dowody | Przykłady | TikZ | Etykiety |
|---|---:|---:|---:|---:|
| Bazowe GW-03 + GW-45 | 26 | 15 | 6 | 45 |
| GRF-03 | 20 | 12 | 4 | 36 |
| Fragment GRF-04 | 6 | 3 | 2 | 10 |

Jedna nowa etykieta organizacyjna `sec:grf-directed-euler`, wszystkie 45 starych etykiet zachowane. Zachowano też identyczne 9 definicji, 13 twierdzeń, 8 stwierdzeń, 4 lematy i 1 wniosek. Przeniesienie GW-03: l.270–336 i 344–402 przed dawnym GW-45, l.555–koniec (Robbins) po turniejach; l.1–269, l.337–343 oraz l.403–554 zebrano jako fragment GRF-04. Żaden dowód ani przykład nie został zmieniony.

## Odczyty matematyczne, DG-01, R3/S3/E3

Pierwszy odczyt delty: definicje grafu skierowanego, orientacji, multigrafu, stopni wejściowych i wyjściowych, spacerów i słabej/silnej spójności poprzedzają zastosowania. Bilans przecięcia i równowaga stopni nie wymagają jeszcze teorii Eulera; ich przeniesienie przed kondensację jest logicznie poprawne. Definicję skierowanego szlaku Eulera zachowano z konwencją pustego zbioru łuków w następnym rozdziale, gdzie znajdują się już definicje nieskierowane. Zachowano istniejący pełny dowód twierdzenia Robbinsa (twierdzenie o silnej orientacji) po teorii mostów z GRF-02.

Drugi odczyt delty: nowe przejścia z grafów skierowanych do kondensacji i DAG nie odwołują się już do przyszłego rozdziału. Definicja grafu skierowanego prostego i warunek dwóch przeciwnych łuków pozostają rozróżnione od orientacji grafu prostego. Definicje skierowanej drogi Hamiltona i cyklu Hamiltona są własnością turniejów i mogą zostać wprowadzone przed ogólną hamiltonowskością. Dowody twierdzeń Rédeia, Camiona, Landaua, redukcji przechodniej oraz Robbinsa pozostają w źródłach w całości. Pseudokody algorytmów SCC, DAG i ich złożoność pozostają w przyszłym AGRF-02, właściciel teorii to GRF-03. R3/S3: brak nowych twierdzeń lub hipotez; wszystkie przesłanki i konteksty zachowane. E3: wszystkie 15 przykładów zachowane tekstowo, w tym 12 w GRF-03; nie przeniesiono ilustracji w przypadkowe miejsca.

## Odbiór techniczny kandydata

Test `grf/test_grf03_split.py`: 100% powyższych środowisk zachowane, wszystkie etykiety, trzy kotwice HTML (gw_45_tournament_path.html do GRF-03; gw_03_euler_hamilton.html i gw_03_hierholzer.html do GRF-04). 93/93 etykiet w całym aktywnym podglądzie GRF-01–03 jednoznacznych; lokalne odsyłacze rozwiązane. Kontrole terminologiczne typu mapy i najwyższej wagi 0 naruszeń.

Podgląd 45 stron, SHA-256 `675d494b230d18f55ab5a57553f8aba37975d09c8b574d4ce74c8c7ea866fe08`, log bez przepełnień, niezdefiniowanych odsyłaczy i powtórzonych kotwic. Spis treści (2 strony) oraz nowe strony 33–45 przejrzane wizualnie. Formalny odbiór produkcyjny po integracji. Wynik: merytoryczny i izolowany techniczny odbiór GRF-03 PASS. GRF-04 jest przygotowanym fragmentem, wymaga własnego odbioru.
