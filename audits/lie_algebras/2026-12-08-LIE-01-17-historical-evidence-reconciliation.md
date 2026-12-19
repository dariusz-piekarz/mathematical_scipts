# Rozdziały 01–17 — inwentaryzacja i uzgodnienie dowodów historycznych (08.12.2026)

Decyzja użytkownika: przed integracją 18 przeprowadzić przegląd istniejących rozdziałów 01–17. Szkic 18 pozostaje odebrany merytorycznie, nieaktywny, blob 345bb948899fe7f5afeb6530775abd174b14824d. Nie ponawiać jego odbioru.

## Metoda i zakres

Odczytano aktualny katalog inwentaryzacji (blob e52a3f3c8365f51118bce786024a4a5e2e04716e), rejestry E3, DG-01 i kanoniczny rejestr audytów. Wszystkie 17 aktywnych źródeł odczytano i porównano z historycznymi blobami przed migracją; 17/17 zgodnych z inwentaryzacją. Odczytano końcowe raporty historyczne AA-56–72 (w tym ich stwierdzenia o stabilizacji, źródłach i odbiorze technicznym). Są to dowody historyczne, nie nowe przebiegi CI ani nowe oględziny PDF. Raporty wskazują stabilność wszystkich 17 rozdziałów w ówczesnym zakresie. W przypadkach 02, 05 i 10 blob raportu zamykającego różni się od bloba sprzed migracji zapisanego w inwentaryzacji; pobrano także faktyczny blob raportu i wykonano porównanie bezpośrednio z nim.

Porównanie uporządkowanej treści po wyłączeniu komentarza numeracyjnego, w 02 i 05 także wierszy dodanych tematycznych atlasref i ich makra zapasowego oraz normalizacji pustych wierszy; ujednolicono konkretne zmiany słowne w 02, 10 i 16. Wynik zgodności z historycznie odebranym źródłem: 17/17. Wyłączone elementy mają być sprawdzone semantycznie i technicznie, nie uznane z góry za poprawne. Nie przeprowadzono ponownego pełnego audytu matematycznego ani potwierdzenia wszystkich zależności historycznych.

## Zakres historyczny

| Rozdział | Dawny AA | Wiersze | Dowody proof | Przykłady przyklad | Etykiety | Odczytany raport końcowy |
|---|---:|---:|---:|---:|---:|---|
| 01 | 56 | 871 | 10 | 4 | 18 | [raport](../../audits/abstract_algebra/ch56_iteration_05.md) |
| 02 | 57 | 863 | 13 | 5 | 25 | [raport](../../audits/abstract_algebra/ch57_iteration_08.md) |
| 03 | 58 | 931 | 11 | 3 | 18 | [raport](../../audits/abstract_algebra/ch58_iteration_07.md) |
| 04 | 59 | 160 | 6 | 1 | 10 | [raport](../../audits/abstract_algebra/ch59_iteration_06.md) |
| 05 | 60 | 176 | 8 | 2 | 9 | [raport](../../audits/abstract_algebra/ch60_iteration_05.md) |
| 06 | 61 | 171 | 7 | 1 | 10 | [raport](../../audits/abstract_algebra/ch61_iteration_06.md) |
| 07 | 62 | 238 | 8 | 1 | 11 | [raport](../../audits/abstract_algebra/ch62_iteration_04.md) |
| 08 | 63 | 171 | 5 | 3 | 12 | [raport](../../audits/abstract_algebra/ch63_iteration_04.md) |
| 09 | 64 | 134 | 5 | 2 | 9 | [raport](../../audits/abstract_algebra/ch64_iteration_04.md) |
| 10 | 65 | 163 | 5 | 1 | 10 | [raport](../../audits/abstract_algebra/ch65_iteration_06.md) |
| 11 | 66 | 144 | 4 | 2 | 9 | [raport](../../audits/abstract_algebra/ch66_iteration_04.md) |
| 12 | 67 | 136 | 6 | 1 | 8 | [raport](../../audits/abstract_algebra/ch67_iteration_05.md) |
| 13 | 68 | 100 | 4 | 1 | 7 | [raport](../../audits/abstract_algebra/ch68_iteration_05.md) |
| 14 | 69 | 103 | 5 | 1 | 8 | [raport](../../audits/abstract_algebra/ch69_iteration_03.md) |
| 15 | 70 | 157 | 4 | 2 | 7 | [raport](../../audits/abstract_algebra/ch70_iteration_04.md) |
| 16 | 71 | 180 | 4 | 3 | 9 | [raport](../../audits/abstract_algebra/ch71_iteration_04.md) |
| 17 | 72 | 163 | 4 | 2 | 8 | [raport](../../audits/abstract_algebra/ch72_iteration_06.md) |
| Suma | | 4861 | 109 | 35 | 188 | |

Liczba jawnych środowisk nie stanowi pełnej inwentaryzacji jednostek matematycznych; konieczna kontrola rachunków i argumentów poza proof/przyklad.

## Porównane bloby

| Rozdział | Aktualny blob | Historycznie odebrany blob |
|---|---|---|
| 01 | `14300490b7d76c9588a2ad1ca0e9ad3cbb7c59ec` | `b75d8fac66195d710df141cdae3e3081b137d687` |
| 02 | `98ad29e456a50565615d318245de4735151ca760` | `5f1fe64e17ffb3133857890d8552cdf840ac6ff4` |
| 03 | `f50e16ec04033205c955d4d6be69b2122ad9bd41` | `ff0d654bc9da4a4561fbcbff9ff33e16ebc832e4` |
| 04 | `823f2d5bc1fc28ca747e79f3387b1bf9ff60d780` | `80070ac0fa8356846c254e0bc9e5b3478c1f5fe1` |
| 05 | `b65d87c07483a37724a0d43bec925a797496cb0f` | `6a494ed2249d6f8d3bc58ff3fadf001e3dbfbe01` |
| 06 | `9a3c6da0713be0cad3f5a0b2f4ac2997c261c6fb` | `76c35df11718f562aa5a6cf121c7e0d4fdb9dcc0` |
| 07 | `5ea91f15c038d4af4d8ca19fd0b95391e2891a09` | `c17afc7b9cd8bfc147e66bb479ecaa712d2b8868` |
| 08 | `f8e7a6e211761b3bf4f29239c51371116e5b994f` | `9111c4e41885f5f32e1206035548b69efe02841f` |
| 09 | `fe879b6eb9566dd507d7417b6c2efdc505bfc47c` | `2f1f871510b451467ab3df21a465e4c4a05995e4` |
| 10 | `cbdce9da30a84907b545c8517044ebe78fa20455` | `de5a75ddc4688815c350abde96e8b32923fcd2f5` |
| 11 | `078ddb483215a19e2b3881172c2318e7c3f0d470` | `c70d1424dee20274c65199e3a2da5c9806311043` |
| 12 | `c9685c4eb2db414904ff47174ca616fe0172ea20` | `991e3acb1c390cf37b43be2ee136515cb5b82d53` |
| 13 | `8929ead0ee2f498d02ca8ac68e80f9a40a2706e2` | `3189372249d8768dc9ea731fa3518d8e8cb35800` |
| 14 | `ced646275f08ae3b82af7504ffdc1eef4487bddf` | `73550fe9088795bb4735414200fcc0ffde4120e0` |
| 15 | `dc3cf0507282cd92438ab13cbb8e9e1a24819496` | `18f76eb8ecb04ecbaf316065b6e52c2c4d2b0d53` |
| 16 | `6bc76f6669a00d7f1ed56fdbc5a73bb0ba836ee4` | `a3bc7d6e5da04f440b3a38ff837213d0d3c88f9a` |
| 17 | `02c558c6f468eb4b15291f7868cfd64b7b8b5bed` | `74ce108e02500804172271157af3792ce98fa83b` |

## Zmiany i ryzyka

- 01, 03–04, 06–09, 11–15, 17: różnica względem źródła odbioru w komentarzu numeracyjnym. Nie oznacza to automatycznej poprawności odsyłaczy w nowym skrypcie.
- 02: dopisane odsyłacze tematyczne do DG/AL i makro zapasowe atlasref, zmiana terminologii na „zanurzenie”, późniejsza renumeracja kwalifikowanych odsyłaczy AL. Rejestry odnotowują migrację techniczną; zweryfikować faktyczne cele i widoczne podpisy, w tym rozbieżności numeru w identyfikatorze i podpisie.
- 05: dopisany odsyłacz tematyczny do przestrzeni euklidesowych i makro zapasowe atlasref.
- 10: dwa wystąpienia zamiany „zupełnej rozkładalności” na „pełnej redukowalności”, bez zmiany matematycznej treści dowodów.
- 16: „włożenie K” zastąpiono „zanurzeniem K”, bez zmiany sensu.
- W treści pozostały historyczne tekstowe oznaczenia AA-56–72 (np. w 06, 10 i 16). Skontrolować znaczenie i aktualne numery w nowym skrypcie; zachować stabilne etykiety, nie wykonywać ślepej zamiany. Lokalny resolver i importy wymagają sprawdzenia.
- Historyczne raporty potwierdzają stabilizację według ówczesnego procesu; nie wynika z nich samoczynnie pełne pokrycie dzisiejszego standardu E3/DG-01, wszystkich jednostek niejawnych ani zgodność zależności. Zidentyfikować pokrycie z raportów szczegółowych, uzupełnić wyłącznie braki. Formalnie E3 0/17, DG-01 0/17 w aktualnych rejestrach; nie zmieniono statusów.

## Kolejka dalszego przeglądu

Z uwagi na rozmiar źródeł 01–03 pojedynczo; pozostałe rozdziały partiami 04–06, 07–09, 10–12, 13–17, z możliwością podziału, jeśli liczba jednostek lub wykrytych braków tego wymaga. Najpierw przegląd 01: raporty szczegółowe historycznego AA-56, zakres dowodów, przykładów i zależności, następnie tylko brakujące kontrole i konieczne korekty; odnotować E3 i DG-01 merytorycznie oraz odbiory techniczne według AGENTS. Nie dodawać opcjonalnych rozszerzeń bez uzgodnienia. Nie otwierać 18–27 w trakcie tej kolejki. Globalny audyt całego skryptu dopiero po uzgodnionym zakresie rozbudowy.

TeX, katalog i rejestry statusów niezmienione. Nie uruchomiono CI ani nie kontrolowano nowych PDF.