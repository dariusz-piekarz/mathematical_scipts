# ANI4 — globalna spójność 56 rozdziałów

Bazowy ITER6 `72b655b661b6747bb7ccba49f6bc291669fd8944`.
56/56 lokalnych odbiorów. Przed korektami porównano bloby
źródeł i bezpośrednich zależności ze wszystkimi 56 historycznymi
macierzami: zero rozbieżności. Bieżące źródła, ich bloby,
liczniki i właściciele odsyłaczy są zapisani w globalnej macierzy.

## Korekty i spójność

- Zmieniono sformułowania w 53 rozdziałach (365 wierszy):
  zanurzenia, rzutowe obiekty i iloczyny tensorowe, granice
  odwrotne, sumy mnogościowe, identyczności, iniekcje,
  odwzorowania poza kontekstem map współrzędnych. Odczytano
  kontekst i poprawiono odmianę. Zachowano etykiety, wzory,
  hipotezy i logiczną treść dowodów. Kontekstowa kontrola PASS.
- 992 jednostki, 605 dowodów, 155 przykładów. 1303/1303
  odsyłaczy (1127 wewnętrznych, 176 kwalifikowanych, 52
  zewnętrznych właścicieli). Sprawdzono rzeczywiste pliki,
  etykiety i numery rozdziałów; 108 różnych ścieżek celów.
- Rozróżnienia algebr Tate'a, przestrzeni sztywnych,
  Berkovicha i adycznych oraz analityki w wyższej randze
  są zachowane: nie przenosimy bezwarunkowo twierdzeń
  nad kompletnym ciałem o normowaniu rzeczywistym do ciał
  z wartościowaniem Krulla dowolnej rangi. ANI4-56 określa
  warunki f-adyczności i podaje kontrprzykłady.
- 56/56 regresji PASS: 8 716 268 dokładnych asercji.
  Regresje skończone nie zastępują dowodów.
- Test struktury 2/2; Reader ANI4 3/3 oraz ANI1–3 9/9;
  routing 23/23, terminologia PASS, synchronizacja stylu
  kodu (144 preambuły) PASS, manifest ANI4 zgodny.
- Audyty DG-01, E3, S3, R3 stanowią autorski krytyczny
  odczyt, nie niezależną recenzję ludzką. Nie powtarzano
  pełnych audytów niezmienionych dowodów. Nie nadano
  jeszcze statusów formalnego odbioru tomu.

## Aktywacja

57 źródeł (00–56) zgodnych bajtowo z aktualnymi szkicami;
odrębny master, preambuła Reader, katalog, identyfikator
ANI4, manifest, dedykowany workflow, test źródeł i resolvera.
Nie zmieniono kanonicznych źródeł innych tomów.
Formalny odbiór i cztery rejestry dopiero po produkcyjnym
CI i wizualnej kontroli pełnego PDF. Lokalna kompilacja
pdflatex nie była możliwa z powodu brakującego formatu
LaTeX; diagnostyka innego silnika nie jest produkcyjnym PDF.

## Dodatkowa korekta terminologii map

Pierwszy przebieg bramki Chart (53174294888) na 69147e1
wykrył 62 naruszenia w kopiach kanonicznych i szkicach.
Przejrzano wszystkie użycia odmienionego słowa „karta”
w ANI4, ujednolicono 186 rzeczywistych wystąpień w 24
rozdziałach (372 z kopiami szkiców). Zachowano „kartezjański”.
Zmiana dotyczy map lokalnych, afinicznych, afinoidalnych
i współrzędnych, bez zmiany matematyki lub identyfikatorów.
Odtworzono bieżące bloby i zależności w macierzy, zachowano
historyczne raporty. Lokalna bramka Chart: 115 źródeł,
0 naruszeń; struktura 2/2, Reader 3/3, terminologia PASS.
Przy okazji odczytu zastąpiono siedem anglicyzmów
„kompaktowy/kompaktowość” przez „zwarty/zwartość”
oraz „mapy projektowe” przez „mapy rzutowe”.

## Korekta składu po pierwszym pełnym PDF

Na 7db958b wszystkie siedem wywołanych bramek i algebraiczny
manifest z niezmienionych wejść zakończyły się SUCCESS.
Artefakt 18415182592 (422 strony) ma prawidłowe odsyłacze,
położenie tekstu oraz czysty log, lecz samotny wiersz na
końcu spisu i dwa wiersze treści na końcu ANI4-23.
Zastosowano czytelny stopień 10 pt tylko w spisie i zwięźle
przeredagowano ograniczenie GAGA, pozostawiając odwołanie,
wszystkie trzy ograniczenia i sens matematyczny bez zmian.
Zaktualizowano bieżącą macierz, manifest i zlecono ponowną
kompilację. Ostateczny odbiór po sprawdzeniu nowego PDF.
