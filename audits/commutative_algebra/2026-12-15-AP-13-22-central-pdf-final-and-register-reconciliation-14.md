# AP-13–22 — odbiór końcowy PDF i uzgodnienie świadectw 14

Przebieg 49521957261/job 152463513608 SUCCESS, artefakt 16870106141, validated-revision.txt = 2a8a5bd2dea7117db1c6a48f49b00b3c25c1a208. PDF 193 strony, SHA256 c965fb3ee086c15337005300fe88189dccc982e1d18b2a5e50948f531f776acd. Porównanie z 16865194551: wyodrębniony tekst i piksele renderowania MuPDF 72 dpi identyczne na stronach 2–193 (192/192); jedyna różnica strona 1. Odczyt i oględziny okładki potwierdzają «22 rozdziały». Spis zakładek PDF 22/22, brak Overfull/LaTeX Warning/Undefined w logu. Odbiór PDF AP-13–22 na podstawie przeglądu stron 106–193 w raporcie 13 oraz dowodu identyczności po korekcie. Nie powtarzano matematyki, kompilacji ALG ani resolvera. Wcześniejszy zakresowy CI 49514291880 i resolver pozostają przypięte do 281d7c22.

| AP | Strony fizyczne | Proof | Przykłady jawne | Blob |
|---|---|---:|---:|---|
| 13 |106–111|6|1|6f94b4be566c2eaeb61267d2771c7e36b4518936|
| 14 |112–119|10|3|8cd0d8359d7af5abfa8d8a4205bf11b3764311ad|
| 15 |120–127|9|0|6aa78bbf8663d3b1d268a2cdd07e81ff22e24cbd|
| 16 |128–132|7|1|eab702623bbbccf8cfc44bb1176edddf3ad44682|
| 17 |133–137|4|0|c60d76b445b6ad3a4b8a89c4a4307237311e01c7|
| 18 |138–147|13|2|735c46f0a0d30337e7c52c828a2038d6b824b0b3|
| 19 |148–156|12|2|375b10e105562a02b8cd399865608b28253b379b|
| 20 |157–166|8|3|1b075613cf49d00bfc651f7e3590c2affc2f6d46|
| 21 |167–183|15|4|a2e859fd8491d0930bce16740064dd8f4d81270d|
| 22 |184–193|14|2|9056bcfa587175f75a1a0d3e67db81a580462ee6|

10/10 rzeczywistych blobów zgodnych z czterema rejestrami, 98 środowisk proof i 18 jawnych przykładów. AP-15 różni się od szkicu dokładnie w wierszu 311: \\Frac → \\operatorname{Frac}; bez zmiany matematyki. Zachować wcześniejsze pokrycie.

## E3 AP-22

Odczyt dwóch zakresowych pierwszych stabilizacji 01 sekcje 1–3 i 4–5 (drugi raport rozlicza oba przykłady), dwóch drugich stabilizacji 02 i sceptycznego 03: ten sam blob 9056bcfa, 2/2 przykłady ap:ex:kahler-conormal-not-injective i ap:ex:zero-differentials-not-formally-smooth, wiersze 379 i 912. Historyczna wzmianka o przykładzie KAT-09 (wiersz 69) jest odsyłaczem, nie nowym rachunkiem w AP. Fizyczne bloby AA-16 a814f9d6, AA-18 5bf65800, AP-02 8e3db610, KAT-09 ba29509a zgodne z planem i odczytami. ALG-12 ea04fef3: odsyłacz informacyjny do geometrycznej charakteryzacji poza dowodami i przykładami AP-22 (raport 06); nie jest zależnością przykładów. E3 AP-22 formalizujemy na podstawie istniejących 1+1 w ramach 2+1, aktualnych CI i PDF. Nie wykonano ponownego rachunku. Nie nadajemy DG-01 całemu AP-22 automatycznie: raport 06 dokumentuje tożsamość 5 bloków donorów, pozostaje precyzyjnie rozliczyć zmienione sformułowania i dwa historyczne dowody w AP oraz zakresy zależności. Pozostałe E/M: liczności środowisk i zgodność 10/10 blobów nie zastępują odczytu dokumentacji historycznej niezależnego odbioru i zależności. Nie nadawano innych E3/DG-01 na podstawie liczności. Inwentarz zachowuje status do pełnego odbioru M. Cztery rejestry zawierają dowód techniczny; PDF PASS 10/10. #58 pozostaje otwarte; ITER6 bez zmian.
