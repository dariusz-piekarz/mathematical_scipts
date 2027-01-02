# AT-05–12 — odzyskanie lokalnych odbiorów i delta, 15.12.2026

Kontynuacja raportów AT-00–14. Odczyt AGENTS, wskazanych standardów i planu docs/pl/plan_rozszerzenia_topologii_algebraicznej.md (blob e2df85615c901e503c3750f37ab1ed5d96a27d7f). Zachowano historię E3/DG-01; nie ponawiano rachunków, stabilizacji, resolvera ani kompilacji.

## Dowody lokalnego R3/S3

Odzyskano końcowe wpisy planu dla 8/8 rozdziałów, wraz z udokumentowanym pokryciem. Poniżej bloby końca odbioru i bieżące źródła ITER6 odczytane w uzgodnieniu.

| AT | Sekcje | Wiersze odbioru | Blob odbioru | Blob aktualny |
|---|---:|---:|---|---|
| 05 | 8/8 | 2153/2153 | 8e5558ec03ae8327dd58ee6bb9735f5e85077370 | 48b0cbe63af983517b750df1fcc5d74f3963be95 |
| 06 | 7/7 | 3471/3471 | 39c91f05c6c841b0e85e7709ea35c574ad8b629c | ten sam |
| 07 | 6/6 | 1450/1450 | aa06b17f46414564f46c62af082f776de4fc95c6 | 219564f485aa8370427054f4be40b0207358a199 |
| 08 | 6/6 | 2717/2717 | b804bb787655339604ffc691a851e3fb10d7ae54 | ten sam |
| 09 | 10/10 | 4844/4844 | 192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a | ten sam |
| 10 | 8/8 | 1993/1993 | f51199297a4df4b70f936b48cd915af26b470f15 | a435e431c326dbfb45909d91c86e474ca650fc72 |
| 11 | 13/13 | 5900/5900 | 4c4a830b2bc41709e603cf265f570d8fad03b64f | 86ce39eb155ae126f3da4c4a03d806e0618a2f0a |
| 12 | 12/12 | 3122/3122 | 66fc5774640b0e98dd7d554b8dc5bb312d1ca092 | 95730bb12bdb14b252d32964bdc4dbc3aa5f0923 |

Dowody: plan, wiersze 660, 694, 709, 742, 799, 817, 864, 904 (numeracja 1-based). AT-11 i AT-12 wskazują raporty zbiorcze local-close z 11.12. Nie jest to nowy audyt DK-01. 

Porównanie pełnych starych i nowych blobów pięciu rozdziałów: AT-05 — jedna zamiana "tensorowaniu" na "wzięciu iloczynu tensorowego"; AT-07 — jedynie gathered i podział długiego ciągu w wierszach 1373–1380; AT-10 — jedna zamiana terminologii iloczynu tensorowego; AT-11 — sześć zamian terminologii i podział display ciągu krótkiego dokładnego; AT-12 — wydzielenie homomorfizmu łączącego do display i dwie grupy zmian terminologii. Żadna delta nie zmienia hipotez, typów strzałek, konkluzji, rachunków ani etykiet. Lokalne źródłowe odbiory mogą być zachowane w zakresie tych delt.

## Wybrane zmienione zależności

Odczytano stare i bieżące pełne sformułowania 17 etykiet w ośmiu zmienionych rozdziałach docelowych (AT-09: 5, AT-11: 1, AT-12: 2, AT-30: 1, AM2-30: 2, AM2-38: 1, AM2-39: 3, AM2-40: 2; łącznie 17). Nie powtarzano dowodów twierdzeń docelowych.
- AT-07 -> AT-12: thm:serre-general-v6, lem:serre-mappingpath-v6: jawna niepustość, zakres naturalności względem map komórkowych, filtracja szkieletowa, typy transportów i cofnięć. W AT-07 w. 1445–1449 jest wyłącznie zapowiedź dla skończeniewymiarowej podstawy CW i włókien o typie CW, nie użycie silniejszej wersji w dowodzie. Zachowana.
- AT-08 -> AT-09: formy, różniczka i oba kompleksy zachowują modele; thm:de-rham doprecyzowuje Hausdorffa i przeliczalną bazę oraz odwrotność izomorfizmu ograniczenia. AT-08 w. 2405–2450 zapowiada porównanie addytywne, nie używa go w swoich dowodach. Przed formalizacją potwierdzić dziedziczenie konwencji rozmaitości w zapowiedzi i zachować jawne warunki porównania multiplikatywnego.
- AT-10 -> AT-11: thm:alexander-v4 zachowuje n>=2, niepusty właściwy zwarty A, stałą grupę współczynników i stopnie; dopisano definicje redukcji i kierunek naturalności. Zgodne z odsyłaczem w. 1882. AT-10 -> AT-30: thm:xviii-ml zachowuje stabilizację obrazów w przeliczalnym ciągu grup abelowych i zanik lim^1; w. 1908 i 1981 mają charakter zapowiedzi. 
- AT-09 -> AM2-30: zmiana zmiennych i Fubini doprecyzowują mierzalność i zbiory wyjątkowe; AT-09 w. 1776 stosuje zmianę zmiennych na otwartych obrazach do funkcji całkowalnej, w. 2037 Fubiniego do ciągłej funkcji o zwartym nośniku, z osobnym m=1.
- AT-09 -> AM2-38/39: zachowano wzory normalnej, całki skierowanej i strumienia; jawne typy i całkowalność, dodatkowy zakres podzbiorów borelowskich. W AT-09 w. 2418, 2429–2430, 2466, 2533 odwołania dotyczą gładkiej zorientowanej powierzchni i jej brzegu oraz gładkiego pola.
- AT-09 -> AM2-40: definicja naroży zachowuje model lokalny i pełny rząd, Stokes ma ten sam wzór i zwarty nośnik, jawnie wskazane warstwy M0 i M1. AT-09 w. 3495 stosuje go do zwartego sympleksu w otoczce afinicznej i cofniętej formy C1; nie rozszerza na dowolną rozmaitość abstrakcyjną.

Nie jest to kompletna rewalidacja wszystkich niejawnych zależności ani wszystkich historycznych wersji tych celów. Pełne przypięcie grafu do końcowego kandydata pozostaje otwarte.

## AT-10 — korekta typograficzna

Na odrębnej gałęzi repair/at-10-cech-typography-2026-12-15, baza b41a2ccd805f5860d2db733cf5aa1bd7d1ab2929, zmieniono dokładnie dwa wystąpienia `\\mathrm{\\v{C}ech}` na `\\text{\\v{C}ech}` (wiersze 816–817). Odczyt diff commitu 2176e5a20bd315eaf99fe58a095b4bd49165edbd potwierdza wyłącznie te dwie linie. Nowy blob 004cafe54acbb1e3545535f8cd9b843ed12ea79a. Zachowano oba równania i ich znaczenie; nowy CI/PDF niepotwierdzony. ITER6 źródło AT-10 niezmienione; korektę włączyć do wspólnego kandydata, bez osobnego ręcznego zlecenia CI.

## Decyzja

Historyczne E3/DG-01 zachować, lokalne pokrycie 8/8 udokumentowane. W czterech rejestrach nie nadawano nowych statusów ani nie zmieniano reviewed_blob. Do końcowej formalizacji: pozostałe istotne zależności i konwencja rozmaitości AT-08, kompletna mapa AT-00–14 (w tym AT-14), włączenie punktowej korekty do centralnego kandydata i odbiór techniczny zmienionego wejścia. Nie ponawiać audytów zakończonych ani kompilacji niezmienionych wejść.
