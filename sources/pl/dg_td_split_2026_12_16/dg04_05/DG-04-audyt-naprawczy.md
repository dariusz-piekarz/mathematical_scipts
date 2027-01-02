# DG-04 — odczyt naprawczy (31.12.2026)

Zakres: cały **jeden istniejący rozdział**, pięć sekcji, bez tworzenia
nowego kursu. Kandydat pozostaje nieaktywny. Właściciel: podstawowe DG.
Odczyt: `5251584f40b2fc7f9350cc528fd2623a7f4c7088`; baza zapisu: `58479f5203df32f642030a3fc2c3a7d9eb90c8b8`.
Na pierwszej bazie zapisu sprawdzono 32/32 wejścia — identyczne bloby.
Po równoległym commicie ponownie sprawdzono 32 ścieżki: 31 zgodnych,
jedyny zmieniony plan nadrzędny zawiera wyłącznie dopisany etap 95
TD4/GW23 (odczytano rzeczywistą deltę), niezależny od DG04. Wszystkie
źródła, lokalny plan, rejestry, standardy i zależności nadal zgodne.
Blob przed: `dd6efa99b734ffe849be4fce62fc561854699beb`, po: `b3ddd8267b89ccdd4ac15ab3df10164e2277badc`.

## Pokrycie odczytu naprawczego

| Sekcja | Jednostki | Dowody | Przykłady | TikZ | Rozstrzygnięcie |
|---|---:|---:|---:|---:|---|
| Tensory w punkcie rozmaitości | 6 | 1 | 3 | 1 | Jawna dualność, ewaluacja, kontrakcja, typy i kocykl; zmiana map, normalizacja |
| Różniczkowanie pól tensorowych: pochodna Liego | 8 | 2 | 3 | 1 | Cofnięcie i mnożenie tensorów; brzegi, znaki i współczynniki pochodnej Liego |
| Czym jest forma różniczkowa? | 2 | 0 | 1 | 1 | Zgodna normalizacja, gładkość potęg zewnętrznych, stopnie ujemne |
| Iloczyn zewnętrzny, cofnięcie i różniczka | 7 | 4 | 2 | 0 | Cofnięcie i Cartan zgodne z normalizacją; zachowany dowód lokalności i różniczki zewnętrznej |
| Formy zamknięte i dokładne oraz funkcje pierwotne | 5 | 3 | 2 | 0 | Rozróżnienie stopnia zero, lokalnej i globalnej dokładności; poprawione wskazanie definicji jednospójności |
| Razem | 28 | 10 | 11 | 3 | Odczyt naprawczy zakończony |

Przeczytano również tekst ciągły, podpisy i odsyłacze. Lista jednostek
na nowym blobie (wiersz początkowy; oddzielne formalne audyty pozostają otwarte):

| # | Wiersz | Jednostka |
|---:|---:|---|
| 1 | 76 | stwierdzenie: Iloczyn tensorowy wiązek |
| 2 | 121 | definicja: Pole tensorowe |
| 3 | 208 | przyklad: Tensor identycznościowy |
| 4 | 223 | przyklad: Tensor jako iloczyn skalarny |
| 5 | 251 | przyklad: Metryka euklidesowa we współrzędnych biegunowych |
| 6 | 326 | uwaga: Cztery sposoby widzenia tej samej konstrukcji |
| 7 | 379 | definicja: Cofnięcie pola tensorowego |
| 8 | 447 | definicja: Pochodna Liego dowolnego pola tensorowego |
| 9 | 485 | twierdzenie: Reguła Leibniza i zgodność z kontrakcją |
| 10 | 539 | twierdzenie: Wzór we współrzędnych |
| 11 | 613 | przyklad: Sprawdzenie znaków na przepływie |
| 12 | 633 | przyklad: Znoszenie się znaków w tensorze mieszanym |
| 13 | 663 | przyklad: Jak zmienia się tensor metryczny |
| 14 | 682 | uwaga: Jaką pochodną zdefiniowaliśmy? |
| 15 | 700 | definicja: Formy i ich wartości |
| 16 | 781 | przyklad: Dwie formy na płaszczyźnie |
| 17 | 830 | stwierdzenie: Działania punkt po punkcie |
| 18 | 909 | lemat: Lokalna funkcja odcinająca |
| 19 | 974 | twierdzenie: Różniczka zewnętrzna |
| 20 | 1103 | przyklad: Rachunek na $\R^3$ |
| 21 | 1147 | definicja: Kontrakcja i pochodna Liego |
| 22 | 1204 | twierdzenie: Wzór Cartana |
| 23 | 1319 | przyklad: Pochodna Liego formy |
| 24 | 1352 | lemat: Homotopia form |
| 25 | 1461 | twierdzenie: Lemat Poincarégo |
| 26 | 1517 | przyklad: Obliczenie funkcji pierwotnej |
| 27 | 1568 | twierdzenie: Kryterium istnienia globalnej funkcji pierwotnej |
| 28 | 1737 | przyklad: Niezerowy okres wykrywa globalną przeszkodę |

### Naprawy zakresu geometrycznego z DG03 (14 jednostek)

- Wyjaśniono dziedzinę i przeciwdziedzinę ewaluacji, jej liniowe
  przedłużenie i odwracalność przez bazy, kontrakcję z własności
  uniwersalnej, puste iloczyny i przypadki rzędu/wymiaru zero.
- W iloczynie wiązek użyto wspólnego zagęszczenia pokryć; sprawdzono
  identyczności, odwrotności, kocykl i wiązkę zerową. Jawne typy
  pól, zakresy indeksów, macierze A i B zmiany map, kolejność
  czynników przy mnożeniu pól mieszanych, definicja przestrzeni przekrojów.
- Uściślono dziedziny dawnych przykładów, bazę dualną, mapy biegunowe
  i zgodność rzędu najwyższej potęgi zewnętrznej z wyznacznikiem.
  Zapisano zgodne utożsamienia j_k i E_k, wzór wyznacznika i stopień 0.
- Cofnięcie tensorów zachowuje sparowanie także dla dowolnych miejsc;
  doprecyzowano dziedziny funkcji i lokalność konstrukcji.
  W definicji i obu twierdzeniach o pochodnej Liego jawny warunek
  styczności X do brzegu, a Y może być dowolnym gładkim polem.
  Wzór na nawias przy brzegu przenosi się z gęstego wnętrza.
  Sprawdzono przytoczony lokalny przepływ z DG03 wraz z uwagą o brzegu,
  zastosowanie reguły Leibniza do lokalnych baz i zakres kontrakcji.
- Rachunki dotychczasowych przykładów z przepływem: e^t i e^{-t}
  wynikają z różniczki i jej odwrotności; pochodne w zerze
  odpowiednio +1 i -1; dla mieszanego tensora wszystkie poza
  S^x_x składowe pozostają zerowe, a dla metryki współczynnik e^{2t}
  daje 2. Dopisano uzasadnienia istniejących rachunków, nie nowy przykład.
- Zgodność słownictwa: mapa, identyczność, rząd, inkluzja.

### 11 odpowiedników dawnego DG10 i dodatkowe 3 jednostki AT09

Użyto dokładniejszego AT09: `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a`.
Formalne E3 / verified z `audits/algebraic_topology/2026-12-15-AT-08-12-formal-acceptance.md`
dotyczy tego samego bloba (odczyt rejestrów na przypiętej podstawie);
nie wykonano ponownego pełnego audytu niezmienionych dowodów.
Porównanie historyczne DG10 w. 21–445 z AT09 i kandydatem:

| Dawna jednostka | Rozstrzygnięcie delty |
|---|---|
| u01 | AT09: pełna definicja, wiązka, stopnie i brzeg; jawny most E_k i kocykl potęg |
| u02 | Zachowane ewaluacje xv-yu i wyznacznik; AT09 wyjaśnia zależną parę; bez zmian rachunku |
| u03 | Te same działanie, znaki i naturalność cofnięcia; usunięto nieaktualne „z DG-03”, wskazano E_k |
| u04 | Te same trzy aksjomaty i wzór lokalny; AT09 ma samodzielny lemat odcinający i dowód zgodności na mapach, również przy brzegu |
| u05 | Szczegółowe rozwinięcia dα i dβ z DG10 zachowane; kolejność par i trójek daje znaki jak w AT09 |
| u06 | AT09 rozdziela kontrakcję dla każdego X od przepływu dla X stycznego do brzegu; doprecyzowano zgodność z tensorową pochodną Liego |
| u07 | Ten sam wzór i dwie własności Cartana; AT09 ma dowód znaków, również w stopniu 0; jawna konwencja iloczynu z czynnikiem zerowym stopnia ujemnego |
| u08 | Ten sam przepływ i rachunek pochodnej formy; zachowany |
| u09 | Ten sam operator K i znaki, AT09 uzasadnia gładkość przy narożach bez kołowego odwołania do podziału jedności |
| u10 | Identyczna homotopia promieniowa i wzór pierwotnej, AT09 uwzględnia przypadek k=1 przy t=0 i otoczenia przy brzegu |
| u11 | Szczegółowe obliczenie pierwotnej x²y z DG10 zachowane; zgodne z AT09 |
| AT09 dodatkowe | Lokalna funkcja odcinająca, kryterium okresów z homotopią ciągłą i przykład niezerowego okresu pozostają; wskazano rzeczywistą definicję jednospójności, rozszerzenie złączenia dróg na ciągłe oraz tytuł sekcji 5 odpowiadający zakresowi |

Nie zmieniono twierdzeń o różniczce zewnętrznej, homotopii i Poincarém
poza terminologią. W przypadku Cartana konwencja zerowa usuwa
niedopowiedzenie w iloczynach przy r=0/s=0 bez zmiany rachunku.
Zamknięte formy stopnia 0 są lokalnie stałe, nie wszystkie lokalnie
dokładne — ograniczono zdanie zapowiadające lemat do stopni dodatnich.
Żadne treści orientacji, całkowania czy kohomologii nie zostały
dopisane ani przeniesione w tej iteracji.

## LA10/11 — celowana kontrola historycznej delty

Przeczytano odpowiednie twierdzenia/definicje na dokładnych
reviewed_blob i aktualnych blobach; bez otwierania reszty LA.
LA10: `ef8d33f7f0434ce0daa74d8d07c01a9da19b6a9f` → `4914539f93225e5a5af56eb6e6d122787408a420`.
LA11: `ff1ca39cbd4b715c610635abe9ed8768206656d4` → `569958d13750da3a2c9b71d2fb2a898e44127988`.
12 różnych użytych celów, w tym 1 nowy odsyłacz do istniejącej bazy potęg.

| Cel | Delta i sprawdzenie zastosowania |
|---|---|
| def:lin10-tensorowy | doprecyzowanie ciała i czynników; ta sama własność uniwersalna nad R |
| thm:lin10-baza | jawne przestrzenie baz i tensora; oba włókna skończenie wymiarowe |
| thm:lin10-wielokrotny | k dodatnie całkowite, wspólne ciało i zakresy; osobna umowa dla zera |
| thm:lin10-hom-rzad | jawne typy argumentów, identyczne odwzorowanie; V skończenie wymiarowe |
| thm:lin10-kontrakcja | jawne argumenty i Theta, identyczne parowanie; wielokrotna kontrakcja przez własność uniwersalną |
| thm:lin10-odwzorowania | jawne typy v,w; identyczna reguła funktorialna i odwracalność |
| def:lin11-zewnetrzna | jawne ciało, stopnie i projekcje ilorazowe; ten sam iloraz |
| def:lin11-tensorowa | doprecyzowanie zanurzeń i mnożenia skończonych sum; bez zmiany konwencji |
| thm:lin11-minory | zakresy wierszy/kolumn i wymiary, k>0; n=0 rozliczony osobno |
| thm:lin11-zew-baza | nowy odsyłacz w DG04, k całkowite i dim V<∞; k=0 i k>n rozliczone |
| prop:lin11-projekcje-ilorazy | jawne ciało, k dodatnie i k! niezerowe; nad R spełnione |
| thm:lin11-formy-alt | jawne argumenty i k∈N₀; ten sam izomorfizm E_k dla skończonego wymiaru |

Brak zmiany logicznej dotyczącej użycia tych 12 wyników. To lokalna
kontrola zgodności sformułowań i stosowalności w DG04, nie nowy odbiór LA.
AT04: przeczytano definicję jednospójności i zachowano właściwy
odsyłacz do lematu o liczbie Lebesgue'a; trasy prowadzą do zgodnych blobów.
DG01–03: ich lokalny odbiór pozostaje zamrożony; nowe wskazanie
etykiety warunku kocyklu w DG02 nie zmienia jego treści.

## Kontrole i dalsza kolejność

- 43 etykiety, wszystkie zachowane w tej samej kolejności, w tym 37 historycznych;
  0 duplikatów, 3/3 bloki TikZ byte-identyczne. Środowiska poprawnie zagnieżdżone.
- 49 zwykłych wystąpień odsyłaczy (9 różnych zewnętrznych celów,
  wszystkie unikatowo znalezione w DG01–03), 22 kwalifikowane
  wystąpienia (18 różnych celów, wszystkie znalezione).
  Kontrola statyczna źródeł, nie centralny resolver.
- Skrypty check_math_standards i check_chart_terminology: oba self-testy
  PASS, na dokładnym nowym tekście 0 kandydatów i 0 naruszeń terminologii map.
- Nie utworzono nowych przykładów, twierdzeń ani ilustracji.
  Nie zmieniano aktywnych źródeł, rejestrów wspólnych, DG01–03, DG4/TD4, TD ani TG3.
- E3 / DG-01 nadal oczekują na wspólny odczyt na nowym blobie
  dla 14 jednostek geometrycznych i rzeczywistych delt, z wykorzystaniem
  istniejącego pokrycia AT09. Dalej S3/R3 z DK-01 i odbiór techniczny.
  Brak formalnego PASS dla nowego rozdziału, nie uruchamiano CI/PDF.
  DG05 dopiero po lokalnym domknięciu DG04.
