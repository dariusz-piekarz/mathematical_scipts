# TWZ — globalny odbiór kandydata i bilans pięciu tomów

TWZ-01–20: 20/20 przyjętych merytorycznie kandydatów,
ze sprawozdaniami i zweryfikowanymi blobami każdego
rozdziału. 105 sekcji, 99 definicji, 218 dowodów,
85 przykładów, 31 rysunków TikZ, 388 etykiet
(286 historycznych, 102 nowych), 339 lokalnych
i 34 kwalifikowane odsyłacze, 50 całek.
Pełny podgląd: 189 stron A4, 1378216 bajtów,
SHA256 52da3ec9068d9243eed1e21e8b0597387cfc1815e5d1480e81f75658257eb893.
Zatwierdzony jako pełny tom kandydacki, nie
jako tom już aktywowany w produkcji.

Globalny M: sprawdzono zależności i kolejność:
izotopie → diagramy → splecenie i grupy →
macierze Seiferta i wielomiany → Tait, wielomiany,
warkocze i rozkład → peryferia, chirurgia,
hiperboliczność → krzywizna, Khovanov, Floer,
kontakt → konkordancja → wyższy wymiar.
Rozróżniono wyniki udowodnione, przyjęte
z literatury oraz wyniki testów numerycznych.
Murasugi wspomniany wcześniej w TWZ06 ma
dowód uzupełniający w TWZ19; definicja g4sm
z TWZ05 obowiązuje w dalszych rozdziałach,
tau w TWZ17, własności konkordancyjne TWZ19.
Teoria węzłów sferycznych i grafów przestrzennych
nie powiela topologii 3/4-rozmaitości.
Audyty per-chapter 2M, 2DG-01, R3/S3/E3
rozliczone z dokładnymi blobami.
Wszystkie 20 dedykowanych programów testowych
uruchomiono ponownie (w tym dodatkowy test
hiperboliczny); PASS. Log SHA256
755692c8de6fab9d973ff5c26e967081633275695c39db8d52731a7e7466facd.

Globalny DG-01: 50 całek z pełnymi granicami
lub określoną rozmaitością całkowania,
zmiennymi i miarą/różniczką lub całkowaną
formą, osobno przegląd inwentarza. 339
lokalnych odsyłaczy domkniętych; 34
kwalifikowane: 18 do wcześniejszych nowych
tomów, 11 do tej samej TWZ, 4 do fragmentów
oczekujących na właścicieli TD/DG, 1 do AT.
Właściciele i bloby sprawdzeni. Brak
przyklejonych poleceń quad/qquad.
Globalny R/S/E: konsekwencja znaku
orientacji, normalizacji wielomianu Jonesa
i Alexandera, gradacji i różnicy g4sm/g4top.
Przejrzano rendery każdego rozdziału przy
odbiorze, usunięto przepełnienia i niewidoczne
kolory O/X w siatce. Ostatni pełny podgląd
bez błędów, ostrzeżeń i overfull.

## Bilans migracji (pre-activation)
TWZ map blob cddcfeb1e8bb1218a594073e12fd84f318fa5db9.
Globalna mapa blob 56ba53530b260c08d8d7b2bb7dde0108baf8665d.
Sprawdzone 87 rozdziałów GRF/AGRF/TGRF/DGR/TWZ,
1857 różnych etykiet, wszystkie 1642 historyczne
etykiety rozliczone: 1388 przeniesione do
nowych tomów, 87 w dokładnych fragmentach
TD3/TD4/DG3/DG4 jeszcze nieaktywowanych,
167 w pełnych nieprzeniesionych rozdziałach
GW-28–33,65,66. Nie usuwano tych źródeł.
Zachować routing pozostałości aż do potwierdzenia
docelowych właścicieli, bez dublowania aktywnych
etykiet. Mapy przypisują 70/70 historycznych
HTML: 69 do nowych tomów, 1 do pozostałości
GW-22. Dodatkowo rozliczone trzy kotwice
środowiskowe, a nie etykietowe:
gw_18_torus_knots_links_archive.html → TWZ-01,
gw_19_tait_duality_archive.html → TWZ-08,
gw_23_plumbing_chain_archive.html → TGRF-16.
Każdy cel występuje dokładnie raz w źródle,
sprawdzone bloby wszystkich 70 zasobów.
Nie zmieniono jeszcze rzeczywistego
preview.js ani rejestracji produkcyjnej.

## Dalszy etap wymagany przed ME
Aktywacja produkcyjna pięciu tomów i pozostałości,
regeneracja manifestów, rejestr audytów, aliasy
GW i przychodzące odsyłacze, przypisania 70 HTML
z zachowaniem nazw, weryfikacja rzeczywistego
renderera oraz dedykowane CI/PDF. Ten odbiór
kandydacki nie jest zastępstwem dla tego etapu.
