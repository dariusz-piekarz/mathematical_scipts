# GW — lokalna integracja produkcyjna pięciu tomów

Źródłowy commit odbioru kandydatów:
4200735b99d6dfe91027c4b514e0a2468d74f653.
Aktywne ścieżki przygotowano na podstawie
pełnej mapy migracji. 87 źródeł nowych tomów
skopiowano bajt w bajt z odebranych kandydatów;
wszystkie 65 pierwotnych jednostek i pierwotny
skład/katalog zachowano w archiwalnym drzewie
sources/pl/gw_split_2026_12_25/legacy.
Rejestry źródłowe sprzed migracji zachowano
w historii Git oraz w archiwalnej kopii.
Nie usunięto żadnej historycznej etykiety.

16 jednostek GW pozostałości topologicznych
zachowuje dotychczasowe identyfikatory,
w tym 8 kompletnych oraz 8 składanych z
dokładnych fragmentów. Ich 254 etykiety
pozostają dostępne do potwierdzenia docelowych
właścicieli TD/DG. 34 odsyłacze do
przeniesionych labeli zmieniono na odsyłacze
kwalifikowane z prawdziwymi numerami
w pełnych podglądach nowych tomów.
Każdy z nich ma rzeczywisty cel.
Nie wykonano ponownego pełnego audytu
merytorycznego tych fragmentów na nowym blobie;
to kontrolowana migracja, nie nowy materiał.
W rejestrze dla zmienionych pozostałości
statusy wymagają rewalidacji, historyczne
dowody pozostają przypisane do starych blobów.
Cały routing zapisany w activation-routing.json.

Lokalny Reader:
- przed migracją 1111 dokumentów, 24983 etykiety,
  36053 odsyłacze, braki 0, niejednoznaczne 0,
  konflikty 371;
- po migracji 1149 dokumentów, 25452 etykiety,
  36409 odsyłacze, braki 0, niejednoznaczne 0,
  parse warnings 0, konflikty 371 (identyczny
  zbiór konfliktów, żadnej nowej kolizji);
- alias_resolved 161 → 375. Dodano 1388
  kwalifikowanych aliasów historycznych GW,
  oraz potwierdzone aliasy AT→TOP dla nowych
  odsyłaczy. Sprawdzono rzeczywiste ID przez
  parser, a nie tylko nazwy katalogów.
- Test integracyjny: 103 aktywne rozdziały
  GW/GRF/AGRF/TGRF/DGR/TWZ, 2111 etykiet,
  poprawne archiwalne bloby, wszystkie
  kwalifikowane aliasy, 70 unikalnych aktywnych
  rejestracji HTML i dokładnych kotwic PASS.
- Test przenośnych preambuł i testy PRMO, w tym
  bezpośrednio odsyłacze PRMO-40, PASS.
- Stare testy matematyczne skierowano do
  niezmienionych źródeł i katalogu archiwalnego;
  nowe testy sprawdzają rzeczywiste aktywne
  bloby zamiast zamiany treści testów.
- Lokalna kompilacja wszystkich sześciu PDF
  z kanonicznych źródeł, bez błędów, ostrzeżeń
  o odsyłaczach i overfull: GRF 196 stron,
  AGRF 133, TGRF 216, DGR 110, TWZ 189,
  pozostałość GW 147 stron. Lokalna instalacja
  TeX używała tymczasowej konfiguracji babel
  i fontów; źródła produkcyjne pozostają
  w poprawnej polskiej konfiguracji.
- Manifesty i formalny odbiór zdalnego CI/PDF
  wymagają jeszcze dokładnej walidacji na
  opublikowanym commicie. Nie przyznano
  PASS produkcyjnemu CI na podstawie podglądów.

Wykresy: umieszczono 70 nazw zasobów pod
rzeczywistymi identyfikatorami w obu mapach
preview.js. 69 w nowych tomach, 1 Hopf
w pozostałości GW-22. Źródła i pliki
interaktywne sprawdzono według globalnej
mapy, zachowując istniejące kotwice i dane.
Test przeglądarkowy rzeczywistych iframe
jest osobnym etapem technicznym.

## Odbiór lokalny interakcji i manifestów
Pierwsze sprawdzenie przeglądarkowe wykazało rzeczywistą
usterkę: 19 archiwalnych HTML korzystało z zewnętrznego
CDN Plotly. W tych plikach zmieniono wyłącznie URL
skryptu na już obecny w repozytorium loader Plotly
3.3.1. Zachowano oryginalne wersje wszystkich 19
plików w legacy/plots; plot-transport-migration.json
podaje oba bloby. Osobny test porównuje każdą taką
zmianę bajt po bajcie z jedyną dozwoloną zamianą
URL. Nie zmieniono współrzędnych, danych, algorytmów
ani opisu żadnego wykresu.

W rzeczywistej aplikacji uruchomionej przeciw
nowemu pełnemu indeksowi, Chromium:
**70/70 hostów, 70/70 załadowanych i narysowanych
ramek, zero błędów testu**.
Sprawdzono dokładne moduły i kotwice, jeden
host na zasób, załadowanie i widoczną grafikę ramki.
Raport browser_graph_knot_split.py SHA256
285da334acd56292815fded0c1e7932e22445984b91ee1cdd4c9cf228f9f4756.
Renderowanie osobnych PNG TikZ w lokalnym API
jest ograniczone konfiguracją TeX tej maszyny;
pełne składy lokalne przechodzą, a dedykowany
job zdalny ma pełne pakiety polskiej typografii.
Nie zaliczamy lokalnego testu PNG na podstawie
testu ramek HTML.

Zregenerowano 6 manifestów z kanonicznego
commitu (GRF, AGRF, TGRF, DGR, TWZ, GW),
każdy --check PASS. Stary test globalny
na 65 archiwalnych jednostkach strict PASS.
Stare modele GW00 i podstawy grafów PASS.
Routing CI: wszystkie zmienione ścieżki
rozpoznane, kompilacje dotyczą wyłącznie
tych sześciu tomów; inne książki mogą
podlegać kontroli odsyłaczy, nie kompilacji.
Nowy workflow uruchamia testy kandydatów,
historyczne regresje, dedykowane PDF,
Reader/aliasy i test przeglądarkowy 70 zasobów.
Formalny zdalny odbiór pozostaje w toku.
