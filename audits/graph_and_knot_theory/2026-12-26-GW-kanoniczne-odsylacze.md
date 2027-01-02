# GW — kontrola odsyłaczy po aktywacji podziału

Polecenie z 26 XII 2026: przejrzeć odsyłacze do GW we
wszystkich aktywnych polskich tomach Atlasu.

Przed korektą: d12ca3a4e03934652ecc5dac24e898134dc6c233.
Korekta: aa75ffa94c0a2f2145829360fdf4bf7cc8aa6353.

| Tom | Odsyłacze kwalifikowane zmienione | Rozdziały zmienione |
|---|---:|---:|
| GRF | 20 | 8 |
| AGRF | 39 | 11 |
| TGRF | 68 | 9 |
| DGR | 40 | 10 |
| TWZ | 28 | 8 |
| PRMO | 13 | 1 |
| Razem | 208 | 47 |

W PRMO-40 poprawiono także jedno zwykłe odwołanie
tekstowe do GRF-09. Właścicielem twierdzenia o całkowitej
unimodularności macierzy incydencji jest GRF-09, etykieta
`thm:tg-incidence-tu`. Drugie argumenty poleceń atlasref
zmieniono tylko wtedy, gdy zawierały dawny identyfikator
GW, na dokładny identyfikator aktualnego właściciela.
Mapowanie rozstrzygano według pary dokument–etykieta,
nie według samego numeru starego rozdziału. To ważne
dla rozdziałów, które podzielono pomiędzy kilka tomów.

W 20 przypadkach bieżący właściciel pozostaje w części
residualnej GW (chirurgie, uchwyty, Seifert, Kirby,
rozwłóknienia Lefschetza, otwarte księgi). Tych odsyłaczy
nie wolno mechanicznie przekierować do innego twierdzenia.
Nie wycofano także 1388 historycznych aliasów, które
zapewniają działanie starych linków zewnętrznych.
Nie zmieniono etykiet, treści twierdzeń, dowodów,
przykładów, warunków ani ilustracji.

Dokładne 209 zamian, wcześniejsze i nowe bloby,
właściciele fizycznych etykiet i lista 20 zachowanych
odsyłaczy: `sources/pl/gw_split_2026_12_25/canonical-reference-migration.json`.
Test produkcyjny odtwarza poprzednie bloby znak po
znaku, porównuje źródła z niezmienionymi kandydatami,
sprawdza każdy cel z rzeczywistym indeksem etykiet,
a następnie kontroluje wszystkie aktywne polskie tomy
na brak odsyłaczy do zmigrowanych identyfikatorów GW.
Dowody poprzedniego audytu zachowują ważność wyłącznie
w zakresie identycznej treści matematycznej i tego samego
wskazywanego twierdzenia; korekta R/S/J oraz ponowna
walidacja techniczna są oddzielnie udokumentowane.

## Bramka lokalna

- 208 zmienionych odsyłaczy, jedno odwołanie tekstowe,
  20 poprawnych residualnych. Test integracji PASS.
- 47 testów przenośnych preambuł i PRMO PASS.
- Generator manifestów sześciu zmienionych tomów
  oraz sprawdzenie siedmiu (w tym niezmienionego GW) PASS.
- Kontrola terminologii: 0 nierozstrzygniętych na 337.
- Pełny indeks: 1149 dokumentów, 25452 etykiety, 36409
  odsyłaczy, braki 0, niejednoznaczne 0, parse warnings 0.
  Lista 371 historycznych konfliktów identyczna.
  Liczba odsyłaczy aliasowych 375 → 167, zewnętrznych
  rozwiązanych bezpośrednio 5427 → 5635; dokładnie 208
  migracji bez zmiany liczby odsyłaczy.
- Globalny odbiór techniczny i nowe pełne PDF następują
  na rzeczywistym opublikowanym commicie; nie zastępowano
  ich poprzednim PDF, mimo identycznego materiału dowodowego.
