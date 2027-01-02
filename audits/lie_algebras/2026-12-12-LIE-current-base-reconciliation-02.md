# LIE — trójstronne uzgodnienie kandydata z ITER6 (12.12.2026)

LIE-owner; bez zapisu na ITER6. Wspólna baza 1c74e97a5e805e5a8a5e6ae8f71213610872b6c0; ITER6 c83af5bc21d0cfdda787f9046409b0329f0faf57; dotychczasowy kandydat 805716b6bc590c04f0373f5293ecdeef026aea79. 50 commitów po stronie ITER6 i 18 po stronie kandydata. Porównanie 48 ścieżek zmienionych po stronie ITER6 i 47 po stronie LIE; dokładnie cztery wspólne ścieżki.

## Rejestry

Porównano całe trzy JSON-y dla każdego rejestru według identyfikatora książki. W czterech rejestrach ITER6 nie zmienił wpisu LIE względem wspólnej bazy, a kandydat nie zmienił wpisów innych książek. Zachowano wszystkie 34 wpisy pozostałych książek dokładnie jak w ITER6 i przeniesiono 27 wpisów rozdziałów LIE dokładnie jak w kandydacie. E3: catalog_blob zgodny z przeniesionym catalog/books.json. DG-01: usunięto wyłącznie dziesięć wpisów dawnych szkiców LIE-18–27, aktywowanych w katalogu; pozostałych pięć wpisów szkiców zachowano. Fizyczne szkice pozostają w drzewie. Nie zmieniano statusów ani dowodów odbiorów.

| Plik | Blob uzgodniony |
|---|---|
| catalog/audit_registry.json | d5b5924100fe615b5a27cc4361f50536516cb4c0 |
| catalog/example_detail_audit.json | d3193684cf0a615c427c150ecd5312e6761659c3 |
| catalog/global_detail_audit.json | 5818a614f6a459b299089925e375d4e34b76a6e9 |
| catalog/global_library_inventory.json | b16b0b488065dda780a3db732e2bfae1abe9e701 |

## Zależności i technika

Odczytano pełne drzewa Git (8108 i 8106 wpisów, nietrunkowane). Wszystkie 27/27 blobów LIE zgodne z inwentaryzacją kandydata. Zależności dependency_blobs w rejestrach M/E: 120 rozbieżnych wpisów (60 różnych par rozdział–ścieżka, 19 par stary–aktualny blob, 21 rozdziałów LIE). Wszystkie 120 występowały już w kandydacie; brak nowej rozbieżności wynikającej z aktualizacji ITER6, brak nieistniejącej ścieżki. Część pochodzi z historycznych odbiorów LIE-02–09, część z ostatnich korekt LIE-01/11/18/25. Nie przepisywać mechanicznie dependency_blobs; uzgodnić materiał dowodowy i zachować stare rekordy. Nie nadawano nowego PASS. Wykryte poprzednio dziewięć rozbieżności ewidencyjnych spoza LIE oraz globalne bramki pozostają do centralnego uzgodnienia.

Kandydat oparty na drzewie bieżącego ITER6 z przeniesionymi rozłącznymi ścieżkami LIE, czterema uzgodnionymi rejestrami, raportem i planem. Zachowano istniejące zmiany routingu i preambuły z dotychczasowego kandydata, bez nowych zmian infrastruktury. Wymaga aktualnego dedykowanego CI/PDF LIE i produkcyjnego resolvera. Nie utożsamiać uzgodnienia Git z odbiorem technicznym ani scaleniem produkcyjnym.
