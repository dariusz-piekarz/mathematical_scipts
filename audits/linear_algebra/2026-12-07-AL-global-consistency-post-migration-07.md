# AL — globalny audyt spójności po migracji, etap 7 (07.12.2026)

Migawka 63230165b8d0d920b58e3f47d07a3349891341b8. Odczytano wszystkie 28 źródeł TeX z artefaktu 16087505408 i porównano ich rzeczywiste SHA-1 blobów z katalogiem źródeł na tej migawce: 28/28 zgodnych. Wykorzystano wcześniejsze E3/DG-01 oraz CI/PDF 47878875022; nie powtarzano audytów.

## Zależności i spójność wewnętrzna
962 unikalne etykiety, 759 zwykłych odsyłaczy (462 w 359 środowiskach proof), 37 atlasref; zero braków lokalnych, zero późniejszych celów zwykłych odsyłaczy w dowodach. 91 różnych skierowanych par rozdziałów dla zwykłych odsyłaczy, 76 dla odsyłaczy w dowodach. Jedyny cykl całego grafu AL-08/10 dotyczy zapowiedzi konstrukcji iloczynu tensorowego (AL-08, wiersz 19) i wykorzystania definicji odwzorowania wieloliniowego (AL-10); graf jawnych odsyłaczy w dowodach acykliczny. AL-18: 4 dowody, 15 odsyłaczy, 8 w dowodach; zależności AL-03/06/07/15/17 oraz wcześniejszy wynik własny. Nie utożsamiać kontroli jawnych odsyłaczy z pełnym audytem niejawnych zależności. Wśród 703 środowisk definicji, twierdzeń, stwierdzeń, lematów, wniosków, przykładów i uwag nie znaleziono identycznych znormalizowanych treści długości >80 znaków między rozdziałami AL. Normalizacja usuwa etykiety, białe znaki i zastępuje ref/eqref znacznikiem. Wybrane zakazane formy terminologiczne (projektyw-, włożeni-, wkładani-, seskwilini-, sesquilin-, immersj-, samodzielne dual, tensorowani-, tensorować, tensoruje-) poza argumentami odsyłaczy i etykiet: 0. Nie jest to pełna kontrola notacji.

## Powtórzenia z DG
DG-04 blob 0610a87079855dc2ee98070e5cc27778c5e28ded. Porównanie tych samych typów środowisk (również bez etykiet) i osobno środowisk proof, ta sama normalizacja, długość >80:
| AL | Identyczne środowiska | W tym etykietowane | Identyczne dowody |
|---|---:|---:|---:|
| 25 | 7 | 3 | 3 |
| 26 | 4 | 3 | 3 |
| 27 | 21 | 17 | 4 |
| Razem | 32 | 23 | 10 |

Wśród 32 środowisk: 6 definicji, 5 twierdzeń, 3 stwierdzenia, 1 wniosek, 12 przykładów, 5 uwag. Są też wspólne tytuły o nieidentycznej treści, m.in. mapy wykresowe, wiązka tautologiczna, odwzorowanie Gaussa, znaki na potrójnych przecięciach. DG-03 blob 206cda331f391b2ae8f46fe23e27796c3f6ac14d: AL-10 i AL-11 mają 2 i 7 wspólnych tytułów, bez identycznych treści w porównanych środowiskach.

Proponowany podział właścicieli, do weryfikacji zależności na poziomie wyników przed zmianą: AL-10/11 konstrukcje liniowo-algebraiczne; AA-18 ogólna teoria modułów; AL-25/26/27 konstrukcje liniowo-algebraiczne grassmannianów, algebr Clifforda, grup Pin/Spin i modułów spinorowych; DG-03/04 zastosowania do rozmaitości, wiązki, struktury i pola spinorowe. Nie usuwać automatycznie rozdziałów ani przykładów, nie zmieniać etykiet bez mapy odsyłaczy. Sprawdzić dowody wspólnych wyników i ich zależności, potem lokalne migracje i ponowny odbiór wyłącznie zmienionego zakresu.

## Stan
TeX niezmieniony. Globalny resolver po ostatniej migracji nadal niepotwierdzony: 47881100262 anulowany, 47883752612 oczekuje. E3/DG-01 28/28 lokalnie; globalny audyt pozostaje otwarty (powtórzenia między książkami, niejawne zależności, pełna notacja, resolver).
