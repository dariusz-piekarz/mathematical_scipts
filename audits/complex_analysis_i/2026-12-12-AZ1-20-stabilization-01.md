# AZ1-20 — pierwsza stabilizacja, odczyt 1 i poprawki punktowe

12.12.2026. Wejście 67abb0c681da8f702f332f46aa19bdd86c58ddfa, blob 96c1c73161ce2a5ceb757f38deafb3057966bebe → f6d5020713482d22259fcfd315407d11f3017ddf. Odczyt wszystkich 1271 wierszy wejściowych, 15 dowodów, wszystkie definicje i tekst ciągły. Wyniki R3/S3 oddzielnie, według zakresów wejściowych. Cztery dowody dotknięte zmianami nie mają jeszcze czystej stabilizacji; nie jest to pełny czysty odczyt 1/2.

| Jednostka (wiersze wejściowe) | R3 | S3 | Wynik i kontrola |
|---|---|---|---|
| 1–58 kontekst | PASS | PASS | normalizacja m, przestrzenie O i H, miara dopełniona, całki zespolone |
| 59–76 definicje P/S | PASS | PASS | dziedziny, dodatniość, niezerowy mianownik |
| 78–144 własności i dowód | PASS | PASS | część rzeczywista, ograniczenia i masa 1 z PDE-03 |
| 146–158 zapis biegunowy | PASS | PASS | r=0, różnica kątów, HA-03 |
| 160–208 reprezentacja i dowód | PASS | PASS | R>0, dane ciągłe, skalowanie, jednoznaczność |
| 210–216 użycie wewnętrzne | PASS | PASS | domknięcie w U |
| 221–256 klasy i norma | PASS | PASS | argument infimum, pełny nośnik m, reprezentanci |
| 257–288 definicje całek | PASS | PASS | typy operatorów, mierzalność, niezależność reprezentanta |
| 290–370 regularność i dowód | PASS | PASS | dokładny iloraz różnicowy, reszta O(h), liniowość, masa |
| 372–430 granice i dowód | PASS | PASS | podział A, ogon, B=0, dowolne podejście |
| 432–435 uwaga | PASS | PASS | brak kanonicznej wartości punktowej |
| 437–499 Dirichlet i dowód | PASS | PASS | ciągłość na brzegu, jednoznaczność, maksimum różnicy |
| 501–561 Schwarz i dowód | PASS | PASS | CR, H'=0 na obszarze, stała zerowa |
| 563–565 uwaga | PASS | PASS | przedłużenie tylko części rzeczywistej |
| 567–629 Fourier i dowód | PASS | defekt | typ klasy f na grupie i reprezentanci, zastosowanie wyniku HA do f zamiast g; ogony i r=0 poprawne; punktowy odczyt |
| 631–645 kontekst | PASS | defekt | jawnie przeniesiono konwencję reprezentantów i argument o normie z sekcji 2 |
| 647–677 definicja Q | PASS | PASS | HA-20 d=1, normalizacja i całkowalność |
| 679–781 Cayley i dowód | PASS | PASS | znak t=-cot(theta/2), pochodna i gęstość, h dobrze określona, przeliczenie P; uzupełniono brak stabilnego odsyłacza ME-13 i jego hipotezy (DG-01), punktowy odczyt |
| 783–840 granica i dowód | PASS | PASS | ogon 4y/(πδ), zwykłe supremum i dowolne podejście |
| 842–904 Dirichlet i dowód | PASS | PASS | ograniczoność, pominięcie punktu 1, dominacja na okręgach wewnętrznych |
| 906–928 konwencje | PASS | PASS | kwantyfikatory, wielowskaźnik, rząd 0 |
| 930–995 granice i dowód | PASS | defekt | definicja odległości od K przed pierwszym użyciem; średnie i stała (2m/s)^m poprawne; punktowy odczyt |
| 997–1101 zwartość i dowód | PASS | defekt | jawny całkowity indeks j, tytuł względna zwartość (granica nie musi należeć do rodziny); gradient, diagonalizacja i wyczerpanie poprawne; punktowy odczyt |
| 1106–1140 Harnack i dowód | PASS | PASS | r=0, rho<R, granica, u(a)=0 |
| 1142–1168 ostrość | PASS | PASS | obie funkcje osiągają stałe, translacja i skala |
| 1170–1190 Harnack na K | PASS | PASS | spójność U, K niepusty, stała niezależna od u |
| 1192–1271 alternatywa i dowód | PASS | PASS | różnice nieujemne, Cauchy, dolne oszacowanie, rozłączność |

Nie znaleziono defektu R3. Cztery grupy defektów S3 oraz uzupełnienie DG-01 w dowodzie Cayleya. Cztery zmienione dowody (Fourier, Cayley, granice, zwartość) oraz zmieniony kontekst półpłaszczyzny wymagają punktowego czystego odczytu. Pozostałe 11 dowodów bez zmian i czyste w tym odczycie; nie ponawiać ich w ramach domknięcia 1/2. Sprawdzić również styk normy/reprezentantów z definicją Q i granicą półpłaszczyznową. Bez nowych twierdzeń ani przykładów.

## Zależności i technika
Dziewięć bezpośrednich blobów zgodnych z oboma raportami naprawczymi: AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0; AZ1-04 059e3ade09bfe6f1c89a98e166491d271a61fd65; AZ1-19 e64f9d0384b4c5d2e0fa493a7ce65878dfd1c5e5; PDE-03 2312e3e42efd784285c58712f17341ed886f5893; PDE-14 52e83d128c67c3d18228f7ffaff226cb6e81b941; HA-03 1a7fa377890d71689fdbe270fa29398d9e6c90a8; HA-20 af64cebbbf17b0c57e9efbcbd895cf5086bcf9aa; ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b; AM2-19 bce44feeb5fff3640a7fc6fd72257a80d284d540. Odczytano 22/22 cele kwalifikowane na źródłach, brak jawnych odsyłaczy zwrotnych AZ1-20 w tych dziewięciu plikach. Nowy jawny cel ME-13::thm:change-variables-13 na blobie 29a2ddd208d01b7a28d6fb8083b9cc0426d092c4; d=1 i dyfeomorfizm klasy C^1. Nie wykonano nowego porównania z ITER6 ani pełnego skanu archiwów. 

Statyka po korekcie: 1283 wierszy, 15 dowodów, 24 zachowanych etykiet, 16/16 lokalnych wystąpień z celem, 28 kwalifikowanych wystąpień (23 celów), jedno nowe odesłanie, stos środowisk zbilansowany. Brak checkoutu, wykonawczego resolvera, CLI i CI/PDF. Formalne DK-01/E3/DG-01 i aktywacja otwarte. Następnie punktowe domknięcie pierwszej stabilizacji czterech dowodów oraz kontekstu i rzeczywistych styków, potem pełna druga stabilizacja.
