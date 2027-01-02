# LIE-18–27 — uzgodnienie istniejących odbiorów lokalnych (12.12.2026)

LIE-owner; przypięty kandydat 5f8aa6af012cef9218f8e7b67da9a0c98b97ba65. Bez nowych rund matematycznych; rozliczenie lokalne z historycznych raportów, aktualnych źródeł i zależności oraz istniejącego CI/PDF.

| LIE | Dowody | Przykłady | Historyczny blob → aktualny | Dowód pokrycia |
|---|---:|---:|---|---|
| 18 | 9 | 2 | 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a → 47ff1fb6b1085edadd1e1f0cb5ef1ef5d5632cc0 | audits/lie_algebras/2026-12-09-LIE-18-r3-s3-local-review.md |
| 19 | 9 | 0 | cd88310719b98fd2386f6784a38ce08e8b934d7b → cd88310719b98fd2386f6784a38ce08e8b934d7b | audits/lie_algebras/2026-12-09-LIE-19-skeptical-theory-review.md |
| 20 | 17 | 0 | 874dc9a53b47c5ff7da00e20798862e61823222a → 874dc9a53b47c5ff7da00e20798862e61823222a | audits/lie_algebras/2026-12-09-LIE-20-skeptical-theory-review.md |
| 21 | 12 | 0 | 30750381649f75e60a4021df88bd50b8494d25b1 → 30750381649f75e60a4021df88bd50b8494d25b1 | audits/lie_algebras/2026-12-09-LIE-21-skeptical-acceptance.md |
| 22 | 17 | 0 | 3581d3b675c49809f6590b6f228e3fc5ba1f09fe → 715e2df0f9589dd045259a56acb3d77c54d02b25 | audits/lie_algebras/2026-12-09-LIE-22-skeptical-acceptance.md |
| 23 | 18 | 0 | 6c246c658e8882623793daf84f165ef25b3be5c5 → cd8d99494c6eecad8f8e88a55a109be8aa9a9549 | audits/lie_algebras/2026-12-09-LIE-23-skeptical-acceptance.md |
| 24 | 19 | 0 | 3734c30e487ae00a694d1b50faf1248debc34ab4 → 4881ee9a2326691187f538cc4ced940da692f6b1 | audits/lie_algebras/2026-12-09-LIE-24-mathematical-closure.md |
| 25 | 30 | 0 | ea3399199936356d087948cc7cd398e89395a12d → 45206999fc0467563a087f220a2477f1e446fbfc | audits/lie_algebras/2026-12-10-LIE-25-skeptical-04.md |
| 26 | 20 | 0 | 14e272903e489cd17c496f6e70ac4f75dfcd7bfa → 14e272903e489cd17c496f6e70ac4f75dfcd7bfa | audits/lie_algebras/2026-12-10-LIE-26-skeptical-03.md |
| 27 | 50 | 0 | 529363acdb346e009dc490e226074c33fd4d2047 → 80ae72ef2a77de7761f8de5da2ebce7f282303e7 | audits/lie_algebras/2026-12-11-LIE-27-integration-preflight.md |

201 dowodów; dwa przykłady w 18 (historyczne 1+1 w 2026-12-08-LIE-18-stabilization-01/02.md na 345bb948899fe7f5afeb6530775abd174b14824d; preflight zależności i jednorazowa lokalna rewalidacja R3/S3 z 09.12 zachowane). Dziewięć pozostałych rozdziałów bez odrębnych przykładów według raportów, bez fikcyjnego 1+1.

## Uzgodnienie źródeł i zależności

Odczyt bezpośredni 10/10 źródeł. 19,20,21,26 identyczne z historycznym blobem. Pozostałe zmiany udokumentowane: 18 naprawa delimitera i nagłówka (candidate-ci-repair-01), następnie math-standards-review; 22–23 kompleksyfikacja (complexification-terminology, running-header-repair); 24 gradacja i standardy (grading-highest-weight-terminology, math-standards-review); 25 skład formuł (candidate-ci-repair-03), standardy; 27 skład, najwyższe wagi i standardy. Raporty potwierdzają niezmienność znaczeń, etykiet, odsyłaczy i dowodów, a nie nowe pełne odczyty. Dla 10–17 wykorzystano raport formal-local-acceptance; odczyt historycznych blobów LIE-27 na 1345d99753fcbf5c6e1a69adb6061d7f5397fcd6 potwierdził zgodność z tą ścieżką. 19 właścicieli LIE-27 zgodnych z migawką albo uzgodnionych tymi raportami. LIE-18: AL-10 f85a9195→4914539, porównano całe sformułowanie thm:lin10-wielokrotny: identyczne, w tym uniwersalność k-liniowa. AA-18 i AL-11 identyczne z preflightem. LIE-19: TOP-03 (AT-03) 4fe69a4b→0d9e32a2, porównano obie wersje def:kohomologia-algebraiczna: dodano jawne n∈Z w rodzinach modułów, kocykli i map, iloraz ker/im i warunek d²=0 bez zmian; zastosowanie nad K zachowuje hipotezy. Nie jest to ponowny odbiór AT-03. AL-10/11/14/15, AL-01, AA-13/15/18, TR-03, TG-10, KAT-22 odczytano na przypiętym kandydacie, nie opierano się na nieaktualnych wartościach inwentaryzacji.

### Macierz zależności (rzeczywisty blob, nie deklaracja inwentaryzacji)

LIE-18:
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex: a24b2346d4fae23fcdaf43fe482e648879d18fd8
- chapters/pl/lie_algebras/17-wzor-krotnosci-kostanta.tex: c4788f99200d8445c94e7643fc3a7dea81081744
- chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex: 4914539f93225e5a5af56eb6e6d122787408a420
- chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex: 569958d13750da3a2c9b71d2fb2a898e44127988
- chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex: e7569717f17b0b5c40307406b5f783a444989aa4

LIE-19:
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/11-twierdzenie-weyla-i-operator-casimira.tex: ab1b8c40a567909761e6b49e047a42855256b172
- chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex: 569958d13750da3a2c9b71d2fb2a898e44127988
- chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex: 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b

LIE-20:
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/11-twierdzenie-weyla-i-operator-casimira.tex: ab1b8c40a567909761e6b49e047a42855256b172
- chapters/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex: cd88310719b98fd2386f6784a38ce08e8b934d7b

LIE-21:
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 47ff1fb6b1085edadd1e1f0cb5ef1ef5d5632cc0
- chapters/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex: 874dc9a53b47c5ff7da00e20798862e61823222a
- chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex: 4914539f93225e5a5af56eb6e6d122787408a420

LIE-22:
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 60631c157127233a44827c472ed5f17fa94b1344
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/lie_algebras/07-prezentacja-serrea.tex: 43dbbf00fe7400f236690ebd5f09f913117a61dd
- chapters/pl/lie_algebras/08-sprzezonosc-i-klasyfikacja-algebr-liego.tex: 374bf68e02057b1321b87316cf4a984f684ec71d
- chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex: 4914539f93225e5a5af56eb6e6d122787408a420

LIE-23:
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex: 38b59ecd39ae7f09516d79fa3bb283cba368c11e
- chapters/pl/linear_algebra/15-rozklady-macierzy.tex: b499617f174ee6ddab712ca76043b1c55a67c90e
- chapters/pl/lie_algebras/22-zespolenie-i-formy-rzeczywiste.tex: 715e2df0f9589dd045259a56acb3d77c54d02b25

LIE-24:
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/07-prezentacja-serrea.tex: 43dbbf00fe7400f236690ebd5f09f913117a61dd
- chapters/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 47ff1fb6b1085edadd1e1f0cb5ef1ef5d5632cc0
- chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex: c23cdc57f12d5737669fab1ef4cbd558e4bd9424
- chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex: 4914539f93225e5a5af56eb6e6d122787408a420
- chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex: 569958d13750da3a2c9b71d2fb2a898e44127988
- chapters/pl/abstract_algebra/15-pierscienie-nieprzemienne-i-algebry-grupowe.tex: 19bf1b22781d3e440d7963e5824959e8530512a3
- chapters/pl/galois_theory/10-struktura-cial-skonczonych-i-wielomiany-nierozkladalne.tex: 462033d9e6ffebe738c4367e6ad4f1e801824e26
- chapters/pl/representation_theory/03-pierscienie-niezmiennikow-grup-skonczonych.tex: e5b1265c3025b297b1531df5a8dcdbb91837c40e

LIE-25:
- chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex: 00d7ba943406312085218c36b25ec1664bbd7e42
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/lie_algebras/07-prezentacja-serrea.tex: 43dbbf00fe7400f236690ebd5f09f913117a61dd
- chapters/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex: 4881ee9a2326691187f538cc4ced940da692f6b1

LIE-26:
- chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex: 00d7ba943406312085218c36b25ec1664bbd7e42
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 60631c157127233a44827c472ed5f17fa94b1344
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex: 4914539f93225e5a5af56eb6e6d122787408a420
- chapters/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex: cd88310719b98fd2386f6784a38ce08e8b934d7b
- chapters/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex: 874dc9a53b47c5ff7da00e20798862e61823222a
- chapters/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex: 4881ee9a2326691187f538cc4ced940da692f6b1
- chapters/pl/lie_algebras/25-algebry-kaca-moodyego.tex: 45206999fc0467563a087f220a2477f1e446fbfc

LIE-27:
- chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex: 00d7ba943406312085218c36b25ec1664bbd7e42
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 60631c157127233a44827c472ed5f17fa94b1344
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/lie_algebras/07-prezentacja-serrea.tex: 43dbbf00fe7400f236690ebd5f09f913117a61dd
- chapters/pl/lie_algebras/10-reprezentacje-wagi-najwyzsze.tex: ba24aacd34a301ce76f45326ed11d919de9ccfc0
- chapters/pl/lie_algebras/11-twierdzenie-weyla-i-operator-casimira.tex: ab1b8c40a567909761e6b49e047a42855256b172
- chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex: a24b2346d4fae23fcdaf43fe482e648879d18fd8
- chapters/pl/lie_algebras/13-charaktery-formalne-reprezentacji.tex: 653bbfe44bf94eef0b3b7ee58966299bd65cd550
- chapters/pl/lie_algebras/14-mianownik-weyla.tex: 9701535887b55b1c76f65f20bda54bd4ddfcb965
- chapters/pl/lie_algebras/15-wzor-charakterow-weyla.tex: d555ac2fb37960dbf59f6f3cfd44ea06c16199e4
- chapters/pl/lie_algebras/17-wzor-krotnosci-kostanta.tex: c4788f99200d8445c94e7643fc3a7dea81081744
- chapters/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 47ff1fb6b1085edadd1e1f0cb5ef1ef5d5632cc0
- chapters/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex: cd88310719b98fd2386f6784a38ce08e8b934d7b
- chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex: 569958d13750da3a2c9b71d2fb2a898e44127988
- chapters/pl/abstract_algebra/13-pierscienie-noetherowskie-i-twierdzenie-hilberta.tex: 8745f0b833ee65bba44655ce8f905f966d85a425
- chapters/pl/category_theory/22-kategorie-addytywne-i-abelowe.tex: a3e3cb001eae475f6a5b1a9023e24296bfe4ba88

## Rozbieżności ewidencyjne spoza LIE

Niezgodności inwentaryzacji z bezpośrednim odczytem na kandydacie; zgłosić koordynatorowi, nie edytować cudzych zakresów.

| Ścieżka | Blob inwentaryzacji | Blob rzeczywisty |
|---|---|---|
| chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex | ef8d33f7f0434ce0daa74d8d07c01a9da19b6a9f | 4914539f93225e5a5af56eb6e6d122787408a420 |
| chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex | ce18ca718b03e5169c2f6720b5026a0aec1012af | 569958d13750da3a2c9b71d2fb2a898e44127988 |
| chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex | be03b5ffdaef6e8833da46e147799df82b0c322c | e7569717f17b0b5c40307406b5f783a444989aa4 |
| chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex | 139711e541ce7693db30df5adbae140a05d00c80 | 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b |
| chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex | bee81195df7b4f31eac0b4a1c75628bf0e68d3d7 | 38b59ecd39ae7f09516d79fa3bb283cba368c11e |
| chapters/pl/linear_algebra/15-rozklady-macierzy.tex | 55a2b5051fed1a4153523e5d5654a546fde466e1 | b499617f174ee6ddab712ca76043b1c55a67c90e |
| chapters/pl/linear_algebra/01-przestrzenie-wektorowe.tex | 8a6f013ac7452532378293eb6fc01029806e424b | c23cdc57f12d5737669fab1ef4cbd558e4bd9424 |
| chapters/pl/abstract_algebra/15-pierscienie-nieprzemienne-i-algebry-grupowe.tex | 466b858b938d36245160d3d6e019f0d8878e2d1d | 19bf1b22781d3e440d7963e5824959e8530512a3 |
| chapters/pl/abstract_algebra/13-pierscienie-noetherowskie-i-twierdzenie-hilberta.tex | b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76 | 8745f0b833ee65bba44655ce8f905f966d85a425 |

## Odbiór techniczny i granice

CI 48971883053, job 150624327929 success, 3730/3730 testów, manifesty, trzy przebiegi siedmiu książek, stabilne aux/toc, końcowa bramka logów PASS. Porównanie 95d08547ff53bd1773a3c91934cba41e9c139887 → a9e75ef342fe2eba2c00388d08e17954d3b271cc: wyłącznie izolowany workflow. Porównanie 95d08547 → 5f8aa6af012cef9218f8e7b67da9a0c98b97ba65: wyłącznie raport, rejestry i plan. Artefakt 16615324298, 322/322 stron obejrzanych przekrojowo wg planu, celowane miejsca powiększone; SHA-256 9b98a245743839e8225d566f12f4b39db39caf0b6e867b11fba951d8c68f4efb. Wykorzystano udokumentowany odbiór wizualny; nie oglądano drugi raz PDF. M/E 27/27 statusów lokalnych: 01–09 zachowane historyczne formalne statusy po udokumentowanym R3/S3 (candidate_blob, nie zmieniono historycznych reviewed_blob), 10–27 bieżące formalne statusy. Kanoniczny rejestr już zawiera M/E linked oraz CI/PDF pass. Nie nadano globalnego PASS. Bez zmian TeX, innych skryptów, szkiców i bramek. Globalne kolizje (ostatni ścisły parser FAIL, 354), globalny standard matematyczny (ostatnie FAIL), aktualny resolver, P2, zgodność inwentaryzacji spoza LIE, archiwa i produkcyjna integracja ITER6 pozostają otwarte. Następnie globalny audyt spójności LIE, uzgodnienie centralne blokad i bezpieczna integracja; nie ponawiać odebranych audytów.
