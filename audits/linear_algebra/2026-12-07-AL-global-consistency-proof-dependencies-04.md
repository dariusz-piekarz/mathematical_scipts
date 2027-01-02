# AL — globalny audyt zależności dowodowych, partia AL-11–15 (07.12.2026)

Migawka fe4abdd5bc41ee6aaf5669f50647ebae36ed857a. Przed zapisem potwierdzono tożsamość blobów pięciu rozdziałów AL i czterech źródeł DG/FA/OP na 9413968311f8ff825b062d73847b2ca46c1384b8. Bez ponownego audytu matematycznego dowodów i przykładów.

| Rozdział | Dowody | Zwykłe odsyłacze w dowodach | Braki / do przodu |
|---|---:|---:|---:|
| AL-11 | 20 | 28 | 0 / 0 |
| AL-12 | 13 | 12 | 0 / 0 |
| AL-13 | 15 | 14 | 0 / 0 |
| AL-14 | 17 | 15 | 0 / 0 |
| AL-15 | 17 | 26 | 0 / 0 |
| Razem | 82 | 95 | 0 / 0 |

Skan środowisk proof bez komentarzy, z pozycjami etykiet w AL-01–15. Nie wykryto bezpośrednich samoodwołań do etykiet bezpośrednio przylegających twierdzeń ani atlasref wewnątrz dowodów. Kontrola nie obejmuje wszystkich zależności niejawnych.

## Zależności i rozgraniczenie zakresów
- AL-11: konstrukcja algebry tensorowej opiera się na łączności i wielokrotnym iloczynie z AL-10; symetryczny i zewnętrzny iloraz korzystają z wcześniejszej własności uniwersalnej. Wyznacznik AL-06 i formy naprzemienne AL-08 poprzedzają zastosowania w AL-11. Własność uniwersalna algebry zewnętrznej (thm:lin11-zew-uniwersalna oraz DG-03::thm:wedge-algebra-universal) jest rzeczywistym powtórzeniem; dopisać do listy do uzgodnienia z DG-03 z zachowaniem etykiet, zastosowań geometrycznych i charakterystyki ciała. Nie zmieniano DG.
- AL-09/12: twierdzenia Cauchy'ego–Schwarza i Grama–Schmidta w AL-09 są rzeczywiste, w AL-12 zespolone; zachować rozdzielenie. AL-09/13: rzut ortogonalny w AL-09 jest na rzeczywistej przestrzeni skończenie wymiarowej, AL-13 dopuszcza zespolony przypadek i dowolny wymiar przestrzeni otaczającej przy skończenie wymiarowej podprzestrzeni, a następnie rozwija sprzężenia i najmniejsze kwadraty. Jest to rozszerzenie z częściowym nakładaniem, nie identyczne twierdzenie.
- AL-12/FA-13: reprezentacja Riesza w skończonym wymiarze vs ciągłe funkcjonały na przestrzeni Hilberta. Konwencje iloczynu skalarnego są przeciwne (AL liniowy w drugim, FA w pierwszym argumencie); AL-12 wprost podaje różnicę w odsyłaczu do FA-13. Wzory F(v)=h(a,v) oraz F(v)=<v,a> są zgodne po zamianie konwencji. Nie ujednolicać mechanicznie. AL-13/FA-13: rzut na skończenie wymiarową podprzestrzeń vs rzut metryczny na domknięty wypukły podzbiór Hilberta; uogólnienie, nie duplikat.
- AL-14/OP-14: spektralna diagonalizacja skończenie wymiarowa vs miara spektralna i borelowski rachunek funkcyjny na Hilbercie. Dowód AL-14 wykorzystuje pierwiastek wielomianu charakterystycznego, własność normy operatora normalnego i indukcję po niezmienniczym dopełnieniu ortogonalnym. Nie korzysta z OP-14 ani SVD. Rozkład Schura poprzedza twierdzenie spektralne, lecz dowód spektralny ma własną indukcję.
- AL-15: SVD wynika z twierdzeń spektralnych AL-14 dla A*A oraz równości jąder AL-13. Rozkład Schmidta i wartości osobliwe Kroneckera korzystają z AL-10 i SVD. Dodatni pierwiastek jest zdefiniowany przed rozkładem biegunowym, którego dowód używa SVD; nie ma odwrócenia kierunku zależności. Pseudoodwrotność wykorzystuje wcześniej udowodnione własności SVD oraz najmniejsze kwadraty AL-13. OP-03::thm:op03-polar dotyczy ograniczonego operatora w Hilbercie z domknięciem obrazu, AL-15 także prostokątnych macierzy rzeczywistych i zespolonych; wzajemne odsyłacze tematyczne, dowody samodzielne.

TeX niezmieniony. Jawna kontrola dowodowa AL-01–15: 15/27, 247 środowisk proof, 270 zwykłych odsyłaczy. E3/DG-01 pozostają 27/27. Globalna kontrola niejawnych zależności i uzgodnienie właścicieli powtórzeń między skryptami otwarte. Pełnej aplikacji i PDF nie uruchamiano ponownie w tym kroku.
