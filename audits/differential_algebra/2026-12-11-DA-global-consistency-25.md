# DA — globalny audyt spójności, partia 25 (11.12.2026)

DA-owner. Migawka odczytu 6757d6ac13d2cefe047f43fb3accb39f6506f023; podstawa zapisu 85c94c78b70774e29859435991a63fae9c1bda39. Porównanie 86 rozdziałów zewnętrznych, aktywnych źródeł DA i konfiguracji aliasów z podstawą zapisu: zero zmienionych blobów. Bez zmian TeX, bez powtarzania odebranych E3/DG-01.

## CAT-23/24

ALG-14 (15 wystąpień) i ALG-17 (8) używają 23 kwalifikowanych odsyłaczy CAT-23/24 do 14 różnych etykiet. Wszystkie 14/14 mają dokładne mapowania w application/config/ALIASY_PO_SCALENIACH.json (blob 34106c0b3626abc4658534b90c8f21454671bfa6) na identyczne etykiety KAT-23/24. Wszystkie 14 istnieją w źródłach: KAT-23 de7fcd06f5b70959f6e1a20e8a56da4feb2bf598, KAT-24 9cde627131db132316eaf3b358343638bbdfbed8. Nie ma potrzeby naprawy historycznych identyfikatorów w tym zakresie; wykonawczy resolver jest osobną bramką. DG-02 AA-57::aa:def:lie-algebra mapuje się na LIE-02::aa:def:lie-algebra, nie DA.

## Dodatkowe 46 źródeł zewnętrznych

- AA-08/10/13/14/19/20; TG-02/03;
- KAT-04/06/07/11/13/15/23/24/49;
- ALG-00/02/03/05/11;
- MOD-20/21/22/23/24/25/28/29/31/33;
- LST-26/29; DG-02/05/06; LA-11/19/20/22/24; TOP-24/26; TR-01/02.

Odczyt tekstów i skan słownika oraz rodzin odsyłaczy jak w partiach 22–23: zero trafień zwrotnych w tym zakresie. To zbiór dalszych celów z kwalifikowanych odsyłaczy i rozpoznanych niekwalifikowanych właścicieli, nie kompletne domknięcie przechodnie.

## Rozszerzony test aliasów DA

Konfiguracja zawiera 364 różne pary (old_document, old_label) z target_document DA-*, 182 różne nazwy starych i docelowych etykiet w tych wpisach. Historyczne dokumenty AA-44–50 oraz DA-02–08. Zastosowano porównanie dokładnych kluczy kwalifikowanych, prefiksu DA-nn:: oraz niekwalifikowanych nazw tych etykiet niezadeklarowanych lokalnie. Podstawowe usunięcie komentarzy; wzorzec atlasref/ref/eqref/autoref/cref/Cref/pageref/nameref, argumenty wieloetykietowe rozdzielone przecinkiem.

| Grupa | Źródła | Wystąpienia | Trafienia |
|---|---:|---:|---:|
| Pierwsza warstwa | 18 | 1099 | 0 |
| Druga kwalifikowana | 22 | 1004 | 0 |
| Dalsze cele | 46 | 1243 | 0 |
| Razem | 86 | 3346 | 0 |

Pełne źródła odczytano do skanu, nie przeprowadzano ponownego audytu wszystkich dowodów. Test nie obejmuje wszystkich możliwych poleceń, wszystkich etykiet DA poza zbiorem aliasów ani pośrednich aliasów wielokrokowych. Nie jest podstawą do globalnego PASS acykliczności. Należy wykorzystać aktualny produkcyjny graf i jego artefakty do kontroli osiągalności w obu kierunkach zamiast bez końca rozszerzać ręcznie warstwy; ewentualne ścieżki powrotne sprawdzać semantycznie. Nadal otwarte: niejawne zależności wykraczające poza badany słownik, aktualny resolver, rejestry i CI/PDF na DA-02, pełna aplikacja. AP po DA.
