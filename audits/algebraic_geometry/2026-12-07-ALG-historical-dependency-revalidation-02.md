# ALG — rewalidacja historycznych zależności, partia 02 (07.12.2026)

Migawka fff2b79f2b10079033f8df7de7c60831730d1443. Kontynuacja wykazu ALG-dependency-snapshot-reconciliation.json i historical-dependency-revalidation-01. Zakres: ALG-05/12/16/17, AA-17, LIE-02. Wszystkie aktualne bloby sześciu źródeł zgodne z wykazem. Bez ponawiania całych E3/DG-01.

Porównano całe bloki deklaracji oraz następujące bezpośrednio bloki proof, normalizując białe znaki i pomijając komentarze. 36/39 porównań identycznych. Trzy różnice to dwa porównania ga:lem:affine-flat i jedno ga:thm:flat-stability — zmiany językowe, sprawdzone przez odczyt obu pełnych wersji. Hipotezy, tezy, formuły, odsyłacze i argumenty bez zmian.

| Źródło | Stary blob | Aktualny blob | Odbiorcy ALG | Cele | Identyczne |
|---|---|---|---|---:|---:|
| algebraic_geometry/12 | 7169351caa4cf73b17920bc909b0e9f07e80fc1e | 4c9b9f130002c6e953c67ecc10573cfe143dc91c | 13 | 5 | 4 |
| algebraic_geometry/05 | 31c01e9178116a826a6de1d2e0eb320848a69197 | c275ddf97b469e7d9f60eec379bd8939d68a80e7 | 14 | 1 | 1 |
| algebraic_geometry/12 | af684ec0835a528e895e07805d4a25257a7bdb53 | 4c9b9f130002c6e953c67ecc10573cfe143dc91c | 14,18,20,21,22,23 | 16 | 14 |
| abstract_algebra/17 | b15987f20c458a3c1ac64ba62edd548f10af2563 | ea0c015f718cf24c16e274f8177226a16aabf2b4 | 20,21 | 2 | 2 |
| algebraic_geometry/16 | be2c6dc74a77c5958f813b2b8f46c142f45676f7 | 9a550408185710ac8361c158683d2cd7cbcfe3c4 | 20,21,23,24 | 12 | 12 |
| algebraic_geometry/17 | 99497485480622f6a5ba2af3eb9146d916bb6eb6 | 6def4b4e114f9f66318fe819943bca4063ad07af | 20,21 | 2 | 2 |
| lie_algebras/02 | 15839b6ae12f38bbd0ea6b0423f058d08915d0a0 | 98ad29e456a50565615d318245de4735151ca760 | 20 | 1 | 1 |

## Rozliczenie zastosowań

- ALG-05: st:ga5-proj-charts identyczny. ALG-14 stosuje afiniczność standardowych otwartych przestrzeni rzutowej i ich skończonych przecięć w rachunku kohomologii.
- ALG-12: ga:lem:affine-flat — zastąpiono formy „tensorowanie” opisem funktora iloczynu tensorowego. Izomorfizmy lokalizacji, zbilansowanie nad R_p, wykrywanie niezerowego modułu przez lokalizację w ideale maksymalnym i prawostronna dokładność bez zmian. Ga:thm:flat-stability — zmiana językowa w zdaniu o złożeniu dwóch funktorów dokładnych; izomorfizm dla dowolnej zmiany bazy i argument pokryć afinicznych bez zmian. ALG-13 stosuje kryterium w płaskiej zmianie bazy; ALG-14 w porównaniu kohomologii po płaskim rozszerzeniu skalarów i zmianie bazy wyższych obrazów prostych; ALG-18 po wykazaniu płaskości modułu oraz przy zmianie bazy rodzin. Pozostałe 18 porównań deklaracji i bezpośrednich dowodów w obu historycznych parach ALG-12 identyczne (4+14). Właściwość, skończony typ, rozdzieloność, iloczyny włókniste i kryterium Jacobiego zachowują poprzedni zakres.
- ALG-16: wszystkie 12 bloków cytowanych przez ALG-20/21/23/24 identyczne, w tym definicje obfitości, lematy Segre'a i Veronese'a, kryteria obfitości, rachunek Hilberta–Eulera i pierścień sekcji. ALG-23 odróżnia indywidualny próg generowania od wspólnego progu dla rodziny ilorazów; ALG-24 używa skończonego generowania pierścienia sekcji i identyfikacji Proj dla obfitej wiązki. Uzupełnienia w niższych lemmatach ALG-16 z partii C nie zmieniają tez cytowanych bloków; ich własny odbiór i sprawdzenie przechodnich zależności pozostają w kolejce rewalidacji zmienionych jednostek.
- ALG-17: definicja wymiaru zanurzenia i twierdzenie o pierścieniu stopniowanym regularnego pierścienia lokalnego identyczne. ALG-20 stosuje wniosek o dziedzinie dla regularnych pierścieni lokalnych, ALG-21 używa wymiaru zanurzenia przy kryterium gładkości. Zmiany terminologiczne w odrębnych sekcjach Koszula i Gorensteina nie zmieniają tych cytowanych jednostek.
- AA-17: twierdzenie o podmodule wolnego modułu skończonej rangi nad PID oraz wniosek o strukturze skończenie generowanych grup abelowych identyczne. ALG-20 rozkłada skończenie generowaną grupę charakterów; ALG-21 stosuje do podgrup krat nad Z oraz skończenie generowanych grup beztorsyjnych. Nie wnioskujemy wolności z samej beztorsyjności bez skończonego generowania w zastosowaniach nad Z.
- LIE-02: aa:def:lie-algebra identyczna. ALG-20 korzysta z abstrakcyjnej definicji, natomiast konstruuje strukturę algebry Liego z morfizmów schematów.

Odczytano aktualne źródła odbiorców ALG-13/14/18/20/21/22/23/24; 81 wystąpień kwalifikowanych odsyłaczy z badanych list celów, sprawdzono konteksty zastosowań zmienionych jednostek i kluczowych niezmienionych wyników. Jest to rewalidacja różnic, nie audyt wszystkich dowodów odbiorców. Jednostki cytowane jako wyniki zewnętrzne pozostają cytowane.

## Wynik

W tej partii 7/7 par źródłowych, 17/17 wpisów odbiorca–zależność–dawny blob i 39/39 pozycji etykiet w sprawdzonym zakresie. Łącznie z partią 01: 13/19 par źródłowych (68,42%), 25/32 wpisów zależności (78,125%), 57 porównań pozycji etykiet. Brak nowych usterek integracyjnych w badanych zastosowaniach. Nie zmieniano aktywnego TeX, rejestrów ani historycznych map.

Pozostało sześć par źródłowych, siedem wpisów odbiorca–zależność–dawny blob: ALG-01/06/19/20/22/23. ALG-22→ALG-23 nie ma jawnego celu w historycznej mapie; sprawdzić, czy to niejawna przesłanka czy zachowawczo wpisana zależność. Następnie aliasy/resolver, kontrola przechodnich przesłanek i rewalidacja zmienionych własnych jednostek, synchronizacja monolitów/manifestów, CI i PDF. Nie nadawać globalnego PASS przed tymi kontrolami.
