# AM1 — końcowa rewalidacja wpływu R3 i odbiór spójności S (11.12.2026)

Właściciel AM1-DK01-R3S3-2026-12-09. Migawka odczytu 39a44ced75d2b666c4541067711f7da1fefbe8d8; porównanie przed zapisem z 374889bb75fe912d845cec6460fdb3277af606fa. Podstawa: historyczny odbiór S z 05.12, raporty 01–09 oraz AGENTS.md §5.1 i §7. Nie ponawiano E3/DG-01 ani pełnych dowodów. Odbiór dotyczy przyrostowej rewalidacji AM1 po 770/770 naprawach S3 (w tym 11 R3) i korektach technicznych.

## Wpływ R3

Odczyt raportów napraw ośmiu rozdziałów z R3; skan 37/37 bieżących plików AM1 pod kątem dziewięciu jawnych etykiet: def:peano, thm:extended-complete, thm:limit-composition, def:derivative, thm:higher-composition, def:landau, thm:jordan-elementary, thm:area-between-graphs, thm:lamina-moments (prefiks ma1). Skan ref/atlasref/eqref/autoref, następnie odczyt trafień i celowanych fragmentów bez własnych etykiet. Nie jest to ekstrakcja wszystkich zależności logicznych.

| Naprawa | Ocena dalszego zastosowania |
|---|---|
| AM1-01, rekursja Peana | Dowód dla arbitralnej struktury Peana wymaga pełnej indukcji, iniekcji następnika i 0 poza obrazem. Definicje dodawania i mnożenia w.28–35 stosują rekursję z samoodwzorowaniem N; konstrukcje liczb korzystają z tych działań, nie z nowego ograniczenia. |
| AM1-04, kresy | AM1-08 w.18,32: niepuste zbiory wyrazów w rozszerzonej prostej, wyraźnie rozdzielone przypadki kresu nieskończonego i skończonego. Konwencja kresów pustego zbioru nie zmienia zastosowań. |
| AM1-14, granica złożenia | Naprawa pozwala traktować f jako mapę do przestrzeni otaczającej Y z obrazem w B; nie wzmacnia dawnych hipotez. AM1-19 w.1019: rachunek granic elementarnych, rzeczywiste funkcje z określonymi dziedzinami; przejścia przez ciągłe funkcje lub niezerowe argumenty ilorazów. |
| AM1-21, pochodne jednostronne | AM1-22 w.28,209,215: a<b i odpowiednia skończona pochodna. AM1-23 w.15: ciągłe przedłużenia pochodnych z wnętrza, a<b. AM1-24,28,29,30,37: odcinki niedegenerowane albo odrębna konwencja zerowej całki; AM1-26 w.87 punkt wewnętrzny przedziału. |
| AM1-23, wzory złożenia | w.88,108: dwa/trzy rzędy różniczkowalności, a w dowodzie klasy funkcji odwrotnej C^k i niezerowa pochodna. AM1-24 stosuje własne hipotezy odpowiednich rzędów, AM1-37 klasy C^1/C^2/C^4; brak sprzeczności z naprawą. |
| AM1-23, interpretacja mechaniczna | w.557–558: otwarty przedział czasu z 0, dwukrotna różniczkowalność dla stałego przyspieszenia, trzykrotna tylko dla szybkości zmian przyspieszenia. Wynik oparty na twierdzeniu o funkcji o zerowej pochodnej; przykład/rysunek s=t^2 spełnia hipotezy. Nie jest przesłanką dalszych twierdzeń. |
| AM1-27, punkty skupienia | w.21,35,52,115,182 zachowano wspólny dopuszczalny kierunek, AM1-28 w.160 jawnie przywołuje definicję i x^x dla x>0; w.93 rozdziela strony punktu wewnętrznego. AM1-25 w.58 bada tylko strony z punktem skupienia. |
| AM1-30, długość Jordana | AM1-36 w.380–394 wywołuje elementarne kryterium na a<b i rozlicza a=b osobno. AM2-28 w.937–1025: uogólnienie na R^n, własna siatka i zerowe brzegi; nie zakłada błędnej addytywności nakładających się komórek. |
| AM1-30, niezupełność ilorazu | w.715–739: izometria przez afiniczne skalowanie sum Riemanna i seminormy, bez twierdzenia o podstawieniu; wynik dla a<b. Brak etykiety, końcowy przykład, nie jest podstawą kryterium Darboux ani ME-08. Nie utożsamiać niezupełności z niezupełnością L^1. |
| AM1-34, addytywność Jordana | w.8–30,123,201,259–281: skończone unie i przecięcia zerowej zawartości; przybliżenia o rozłącznych wnętrzach, brzegi zerowe. AM1-34 nie używa ogólnego Fubiniego. |
| AM1-34, niezależność ważonych przybliżeń | w.259–291: ograniczona ciągła waga na zwartym prostokącie, jednoczesna małość średnicy i brakującego pola. Przykład trójkąta w.294, Pappus w.306 i torus w.329 mają dodatnie pole i ciągłe uporządkowane wykresy. AM2-33 w.500–532 używa własnego dowodu Tonellego i zamiany zmiennych, jako uogólnienia, nie jako przesłanki AM1. |

Uzgodniono wpływ 11/11 rozpoznanych R3 w zakresie powyższych zastosowań; nie znaleziono nowego defektu AM1. W AM2-19, AM2-33 i AM2-35 historyczne numery rozdziałów AM I w tekście pozostają do korekty w kampanii AM2 (np. 22->23, 33->34); kwalifikowane cele mają historyczne aliasy. Nie modyfikowano AM2 ani innych skryptów. Skan szkiców i archiwalnych etykiet z raportu 03 oraz wcześniejsze migracje wykorzystano jako dowód zakresowy; nie wykonano nowego pełnego semantycznego przeszukania wszystkich archiwów całego Atlasu. Pełny graf niejawnych zależności całej biblioteki nie jest deklarowany.

## Technika i decyzja

- CI/PDF 48764025367, 461/461, 368 stron, zero overfull; raport 08, formalne CI/PDF 37/37.
- Aktualny wykonawczy odczyt rejestrów 48774351139, job 149946250331, commit 925e87e: 9/9 testów, odczyt CLI i git diff PASS. Pełny pilotaż ekstraktora 48103017682 jest dowodem historycznym; nie przypisuje się mu wykonania na dzisiejszych rejestrach.
- Resolver 48783499633, job 149977736684 na migawce odczytu: 735 rozdziałów, 18464 etykiet, zero nierozwiązanych i niejednoznacznych odsyłaczy, zero kolizji wewnątrz skryptu, 1784 kwalifikowanych odsyłaczy czytelniczych, zero niepoprawnych. Globalny FAIL z dwóch wystąpień terminologii kart poza odbiorem AM1. Nowsze zmiany AT/DA wymagają odrębnego globalnego CI; nie zmieniają sprawdzonych interfejsów AM1.
- Listingi 48732766848 PASS na uprzednio zgodnych wejściach; nowsza zmiana preambuły DA wywołała osobny globalny przebieg 48785159163. Pełna aplikacja 48773781929 FAIL (Windows/reader/terminologia), nie jest to dowód błędu źródeł AM1 ani odbiór pełnej aplikacji.
- S w zakresie AM1: historyczny odbiór S, raporty 01–09, rewalidacja wpływu 11 R3, uzgodnienie odsyłaczy, właścicieli, hipotez i techniki. Podstawa do aktualnego scoped PASS, nie twierdzenie o pełnej acykliczności matematycznej całego Atlasu. Zachować historyczne E3/DG-01 i ich bloby. Nie nadawać automatycznie nowego DG-01 ani E3.
