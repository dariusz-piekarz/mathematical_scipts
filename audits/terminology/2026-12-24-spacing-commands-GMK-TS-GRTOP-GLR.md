# Kontrola poleceń odstępów LaTeX — GMK, TS, GRTOP, GLR (2026-12-24)

Baza skanowania: `29cec42b25d92f7305675ca4449619b516cf9634`.
Zakres: 118 kanonicznych rozdziałów i 4 pliki wejściowe
(62 GMK, 28 TS, 14 GRTOP, 14 GLR).
Sprawdzono nazwy poleceń i bezpośrednio przylegające
litery ASCII/Unicode, również typowe przekręcenia
quad/qquad/quand/qquand, oraz nieucieczone nazwy
w treści wzorów, z ręcznym rozstrzyganiem kandydatów.

| Skrypt | Pliki | Poprawne polecenia słowne | Polecenia symboliczne | Zlepione | Brak ukośnika |
|---|---:|---:|---:|---:|---:|
| GMK | 63 | 744 | 773 | 0 | 0 |
| TS | 29 | 594 | 385 | 0 | 9 |
| GRTOP | 15 | 54 | 230 | 0 | 0 |
| GLR | 15 | 66 | 85 | 0 | 0 |

Łącznie 1458 poprawnych słownych (940 qquad,
510 quad, 8 innych) i 1473 symboliczne przed
poprawkami. Skan rodzin hspace/vspace, hfill/vfill,
enspace/enskip, thinspace/medspace/thickspace,
ujemnych odstępów, kern/mkern, phantom, linebreak itd.
nie wykazał innych nieucieczonych ani zlepionych nazw.
Dwa trafienia w GMK-39 są częścią identyfikatora
etykiety i odsyłacza gmk:thm:hip-quad-wpisany;
nie są poleceniami i pozostają bez zmian.

## Naprawy TS — wyłącznie notacja

- TS-05:258 — qquad, rozdziela całki transformaty.
- TS-08:643 — qquad, rozdziela nierówność od c.
- TS-11:328 — trzy quad, rozdzielają współczynniki.
- TS-17:583 — qquad, rozdziela estymaty warunkowe.
- TS-19:25 — qquad, rozdziela typ odwzorowania od typu kosztu.
- TS-21:115 — quad, rozdziela rozwinięcia dwóch przepływów.
- TS-22:304 — qquad, rozdziela dynamikę od wyjścia.

Każda zmiana to wyłącznie wstawienie brakującego ukośnika.
Zweryfikowano znaczenie oddzielonych wyrażeń oraz
brak innych zmian treści. Nie ponawiano niezależnych
audytów matematycznych niezmienionych dowodów.
Ponowny parser Reader TS: 742/742 (683 lokalne, 59
zewnętrznych); zero błędów, ostrzeżeń, duplikatów
etykiet i niezdefiniowanych odsyłaczy.
Manifest TS PASS, samodzielny skład 271 stron
bez ostrzeżeń i przepełnień.
Porównanie ekstrakcji tekstu PDF względem poprzedniego
wydania wykazało zmianę dokładnie 7 stron:
62, 102, 122, 184, 198, 218, 228.
Wszystkie siedem ponownie obejrzano graficznie.
SHA256 skorygowanego lokalnego PDF:
`a3b216b4c54ac96b9bfd7513106cb043dc24aa8c459e53935c1a9e931f5972c6`.
GMK, GRTOP i GLR bez potrzeby zmian lub ponownego składu.

## Odbiór hostowany i rejestry

Commit delty: `28e94cd337f363279b312357784c0a69cc2d5e3e`, 9/9 odczytanych blobów.
Dedykowany Control theory book 51608117623 PASS,
artefakt TS-PDF 17778000041; oddzielny job TS manifest
159513274298 PASS (zastany AL pozostaje poza zakresem).
Canonical 51608117814 PASS, scope router 51608117929 PASS,
notacja 51608117646 PASS, język 51608117617 PASS.
Zaktualizowano wyłącznie rekordy siedmiu zmienionych
rozdziałów TS w czterech rejestrach, zachowując wyniki
wcześniejszych audytów matematycznych; rewalidacja
tylko delty zapisu. Pozostałe źródła i rejestry bez zmian.
