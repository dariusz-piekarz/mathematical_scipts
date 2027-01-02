# AT-00–14 — aktualna mapa jawnych zależności, 15.12.2026

Kontynuacja raportu 2026-12-15-AT-00-14-dependency-reconciliation.md (9273cd0b816aefd349d00ef05653db3e60f5e678). Odczyt plików z ITER6 przez GitHub, bez checkoutu wykonawczego. Nie uruchamiano kompilacji, resolvera ani ponownego audytu matematycznego/E3/DG-01.

## Zgodność bieżących źródeł i rejestrów

Wszystkie 15 aktualnych blobów źródłowych zgodne z reviewed_blob CI i PDF (status pass w obu), oraz z source_blob inwentarza. M/E linked 30/30, historyczne verified/E3 15/15 w każdym wymiarze. W obu rejestrach M/E wszystkie 15 reviewed_blob różnią się od aktualnych źródeł; główne pole blob inwentarza również różne dla 15/15. Nie podmieniano identyfikatorów bez dowodu zakresowej rewalidacji.

## Jawne odsyłacze

Zliczono różne argumenty ref, eqref, autoref, atlasref w każdym rozdziale osobno (prosty odczyt literalnych poleceń, nie parser TeX): AT-00–14 kolejno 0, 4, 14, 39, 31, 44, 52, 25, 31, 78, 31, 65, 31, 33, 24. Suma 502 par rozdział–argument. Wszystkie argumenty bez prefiksu mają etykietę w AT-00–14 z jednym wyjątkiem, rozliczonym w AT-30: thm:xviii-ml, blob 276b912e0a1b2f2693592d518af9a097fb3b5dc3. Nie jest to brakująca etykieta.

Sprawdzono literalną obecność każdej z 62 różnych kwalifikowanych etykiet (37 rozdziałów docelowych). Wynik 62/62, brak nieodnalezionych etykiet. Poniżej skróty blobów i liczby różnych etykiet w danym celu:

| Cel | Blob (prefiks) | Etykiety |
|---|---|---:|
| GT-04 | 412f4b1c1da6 | 1 |
| GT-03 | 0a54f9566d13 | 1 |
| GT-24 | 7cad3b8337db | 1 |
| KAT-07 | 274f99947ab1 | 1 |
| KAT-03 | e0042d9d2feb | 2 |
| KAT-04 | b5619456944e | 1 |
| KAT-01 | 251c6d931219 | 1 |
| KAT-08 | f67f1ae94143 | 1 |
| KAT-33 | 68f0c4ec35ce | 2 |
| AA-02 | add7183ff44a | 1 |
| AA-03 | 11b4178f0c6a | 3 |
| AA-07 | e1bb008181a6 | 3 |
| AA-09 | 8942c64cfaeb | 1 |
| AA-16 | a814f9d6e56f | 5 |
| AA-18 | 5bf65800d31d | 2 |
| TOP-08 | b804bb787655 | 3 |
| DG-06 | 759c102c9293 | 1 |
| DG-01 | 8a02c2470918 | 3 |
| DG-07 | 856152c1bd0b | 1 |
| DG-08 | f141c671deb7 | 1 |
| DG-20 | 388db05e7e5f | 2 |
| DG-09 | d040695ee872 | 1 |
| DG-03 | 206cda331f39 | 1 |
| DG-02 | 022574d4c9f8 | 1 |
| DG-10 | fd6563b1969c | 2 |
| DG-16 | 91f9761129cc | 2 |
| DG-17 | 11e21d144866 | 1 |
| DG-15 | cbcc2adeaaa4 | 1 |
| DG-04 | 0610a8707985 | 3 |
| LA-11 | 569958d13750 | 1 |
| LA-25 | 09ede1d6fa6c | 2 |
| LA-27 | a9707a48758a | 1 |
| AM2-30 | 2d81b6fe775c | 2 |
| AM1-30 | 18657333469c | 2 |
| AM2-38 | 4bd914b69646 | 1 |
| AM2-39 | 01d2c5c8e7e4 | 3 |
| AM2-40 | 273a00c2d55f | 1 |

## Granice wyniku

To statyczne sprawdzenie istnienia jawnych celów w aktualnie odczytanych blobach, nie ponowny wykonawczy resolver. Nie weryfikuje semantycznej zgodności zmienionych hipotez, niejawnych zależności, unikalności etykiet w całej bibliotece ani zgodności każdego celu z historycznym blobem odbioru. Odczyty wykonano z nazwanej gałęzi, nie z jednego przypiętego commitu; przed atomową formalizacją wymagana kontrola, czy istotne bloby się nie zmieniły. Nie nadawano globalnego PASS i nie aktualizowano czterech rejestrów. Następnie: uzupełnić wyłącznie dowody rewalidacji zmienionych celów i zależności niejawnych, sprawdzić zgodność końcowych blobów i sformalizować cztery rejestry atomowo.
