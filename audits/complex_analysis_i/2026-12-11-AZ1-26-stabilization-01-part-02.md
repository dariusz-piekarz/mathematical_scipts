# AZ1-26 — pierwsza stabilizacja, partia 2/3 (lokalna naprawa)

11.12.2026. Wejście ebaaff46ef93a70b31a3a0dff8256673b1e5f83f, blob f9832ecccabbd729c6cd0f473efa73ba0836d395. Odczyt w. 480–1007, 528 wierszy, 10 grup, sześć dowodów. Przed poprawką sekcja identyczna z wersją po naprawie 2/3. Wykryto jeden defekt R3 w sformułowaniu tekstowym: brak ustalenia chwili przejścia przez zero dla pełnej radialnej geodezyjnej. Formuła tanh(t/2) eta zawsze przyjmuje zero dla t=0, lecz jej przesunięcie t→t−t0 również jest pełną jednostkową geodezyjną przez zero. Doprecyzowano w. 896: „przechodzące przez zero w chwili $t=0$”. Jedna zmieniona linia, bez zmiany dowodów i etykiet. Blob po poprawce 39f3eac7553a2c262bbd8e58e89503203e320c42.

| Wiersze | Jednostka | R3 | S3 | DG-01 / decyzja |
|---|---|---|---|---|
| 480–542 | Przypomnienie DG | PASS | PASS | typ tensora, dodatnia określoność, gładkość, skończony podział, spójność, krzywizna Gaussa |
| 543–568 | Definicje metryk | PASS | PASS | niezerowy mianownik z wcześniejszej sekcji, zakres artanh |
| 570–615 | Identyfikacja odległości | PASS | PASS | poprawne 1-r² i cosh, identyczność tensorów DG/AZ, różnowartościowość cosh na dodatniej półosi wraz z zerem |
| 617–664 | Metryka pseudohiperboliczna | PASS | PASS | monotoniczność, dodawanie tanh, mianownik >=1, równoważność kul |
| 666–730 | Zupełność | PASS | PASS | N=1, ograniczenie promienia <1, zwartość, Cauchy, granica przy brzegu |
| 732–791 | Kontraktywność | PASS | PASS | Schwarz–Pick, przypadek równości, rzeczywista różniczka i całkowanie na podziale |
| 793–881 | Izometrie | PASS | PASS | normalizacja, zachowanie iloczynu skalarnego, baza wyznaczona w dysku, postać liniowa/antyliniowa i bijektywność jako wniosek |
| 882–915 | Geodezyjne i ich obrazy | R3-01: naprawiono | PASS | brak chwili t=0 w twierdzeniu tekstowym; pozostałe twierdzenia, dane eta/2, jednoznaczność i geometria poprawne; ponowny odczyt wymagany |
| 917–993 | Parametryzacja | PASS | PASS | dowód poprawny: równość norm, polaryzacja, koneksja, wzór różnicy tanh, dane początkowe. Zachowano dowód; ostrożnościowo rewalidacja styku z poprawionym sformułowaniem przed zaliczeniem grupy |
| 994–1007 | Odcinek minimalny | PASS | PASS | dodatnie T, dobrze określona eta, odległość i długość, a=b |

Zachowano 8/10 czystych grup sekcji 4 i 5/6 czystych dowodów; grupa geodezyjnych i bezpośredni styk parametryzacji otwarte do lokalnej rewalidacji. Nie jest to czysta partia w całości. Sekcje 1–3 bez zmian, ich 21 grup i 5 dowodów pozostają odebrane w pierwszej rundzie. Narastająco 29 czystych grup, 10/13 dowodów z pierwszym czystym odczytem; odczytano 11/13 dowodów oraz 1007/1213 wierszy. Pełne rundy 0/2.

## Zależności i statyka

6/6 bezpośrednich blobów zgodnych z raportami naprawczymi:
- AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- AZ1-04 059e3ade09bfe6f1c89a98e166491d271a61fd65
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559
- DG-11 e7bc28c89740e9e183277abbfdd16862397def6c
- DG-13 b4b63a78e859a905f7fb728a2bc930c16c8afc87
- DG-14 733cfb374101c82466412d60486491dfbe409581

6/6 lokalnych i 15/15 kwalifikowanych wystąpień (14 celów) rozpoznanych na odczytanych źródłach. 8 etykiet sekcji; zachowano wszystkie 21 etykiet i 13 dowodów rozdziału. Jedna zamiana tekstowa nie zmienia odsyłaczy i środowisk. Standardy i cztery rejestry zgodne blobami z poprzednim etapem. Bez aktywacji, nowych przykładów, awansów formalnych, CI/PDF i ITER6. Pełne archiwa, centralne rejestry i produkcyjny resolver pozostają otwarte. Następnie lokalna rewalidacja w. 882–993 i pierwsza stabilizacja 3/3 — sekcja 5, dwa dowody.
