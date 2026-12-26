# RTPC-02–16 — wspólny odbiór techniczny i formalizacja (16.12.2026)

Zakres 15 rozdziałów, po skróconej procedurze użytkownika: jeden naprawczy, jeden E3/DG-01, jeden R3/S3. RTPC-01 oraz 17–29 nie były ponownie audytowane matematycznie. Kandydat źródłowy b67419a842732bb2920624505acd030b40f099c1, baza 554344e6235e786e83a1c7dfefee2b49d7ce8321, commit odbioru kontekstowego bea79bdb4c22f4a7c16f506d7958066982b83a48. Odbiór dotyczy aktywnych źródeł i zależności, nie całości HEAD. Pakiet zawiera 344 środowiskowe jednostki, 224 środowiska proof, 72 środowiska przykładów; ponadto rozliczony tekst ciągły w raportach. Nie mylimy liczby środowisk z pełnym pokryciem dowodów i przykładów.

## Dowody
- [CI/PDF 49799075252](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49799075252) job 153426182523 PASS, artefakt 16999746595. Końcowe logi RTPC oraz AM1/FA/ME bez blokad; etykiety RTPC przed i po odświeżeniu AUX identyczne; wszystkie 13 SHA256 zweryfikowane. PDF 404 strony, SHA256 6c19eea681874758cafae1bea578a30b0fc08d44174dbcd92475fc201a4ca918.
- Fizyczne strony 16–182 obejrzane poglądowo (w tym strony tytułowe części); wybrane strony szczegółowo, m.in. rysunek cechowania s. 28 i koniec RTPC-15 s. 156. Programowa kontrola wszystkich 404 stron: zero bloków tekstu poza stroną, zero znaków zastępczych. Krótkie strony końcowe, w tym 182, są skutkiem podziału rozdziałów; czerwone odsyłacze to adresy bibliograficzne. Nie jest to ponowny audyt treści.
- Pierwszy resolver: job 153426181861, odsyłacze PASS, trzy trafienia leksykalne do rozliczenia. Kontekstowe odbiory AP-16:174 (inkluzja ideału), RTPC-06:432 i RTPC-11:915 (dodanie punktów do podziału), bez zmian źródeł; sześć kluczy (legacy i context-v1) w catalog/math_standards_reviews.json.
- [Resolver 49858855209](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49858855209) job 153637850980 PASS, artefakt 17029880313. Odczyt scoped-pr.json: passed=true, scope_resolved=true, compile_books=[extended_differentiation_integration], changed_documents=RTPC-02–16, references.passed=true, blocking=[], unrelated_existing=[]; terminology.passed=true, blocking=[], unrelated_existing=[], global_pending=0. Testy scope 73/73, notacja 3/3, migracja 14/14 oraz self-test PASS. Nie powtarzano kompilacji, ponieważ jedyna delta kandydata to rejestr kontekstowy.

## Pokrycie i bloby
| RTPC | Blob | Jednostki tabeli | proof | Przykłady środowiskowe | Fizyczne strony | Raport |
|---|---|---:|---:|---:|---|---|
| 02 | `51595165475d39d5a2afc25369abdfaa18edacc3` | 5 | 0 | 1 | 16–17 | 2026-12-16-RTPC-02-04-short-review.md |
| 03 | `0290f3f5869c016a050375b8bacdf0b34ce5da17` | 12 | 9 | 0 | 18–24 | 2026-12-16-RTPC-02-04-short-review.md |
| 04 | `ef91be981648a81befd0deae32d5295afe212572` | 23 | 13 | 6 | 26–34 | 2026-12-16-RTPC-02-04-short-review.md |
| 05 | `b843625cd4b5f5b735ed1d266350ee0e77725531` | 17 | 14 | 2 | 35–41 | 2026-12-16-RTPC-05-08-short-review.md |
| 06 | `4610a57dbf00d0a290d5bac41ec040ea56afb5dd` | 21 | 16 | 2 | 42–52 | 2026-12-16-RTPC-05-08-short-review.md |
| 07 | `bc9003483fe4e10124ce7ce6d7caa9cd6e7de838` | 14 | 9 | 2 | 53–58 | 2026-12-16-RTPC-05-08-short-review.md |
| 08 | `00fde330c5a2d3576fb07e6c570538ad2c41f43d` | 27 | 15 | 8 | 59–72 | 2026-12-16-RTPC-05-08-short-review.md |
| 09 | `33943d9b27c9935d8aaee6d368a11a0390b95c5c` | 24 | 11 | 9 | 74–83 | 2026-12-16-RTPC-09-12-short-review.md |
| 10 | `6343174887674c5f9660ba2de2bf6dab675b1309` | 11 | 7 | 3 | 84–89 | 2026-12-16-RTPC-09-12-short-review.md |
| 11 | `65dbb642a3b402bea93c00fee79c92317cfff848` | 70 | 42 | 21 | 90–118 | 2026-12-16-RTPC-09-12-short-review.md |
| 12 | `09fa84502ab33ba7ad97a7b6a9e21c7e4f0370bf` | 18 | 11 | 4 | 120–127 | 2026-12-16-RTPC-09-12-short-review.md |
| 13 | `c697f1676efaf34b86444113a3f96c5235169286` | 41 | 24 | 9 | 128–146 | 2026-12-16-RTPC-13-16-short-review.md |
| 14 | `ef4ee981561165de7dae62494f95b4fcf7647d2c` | 10 | 8 | 0 | 148–151 | 2026-12-16-RTPC-13-16-short-review.md |
| 15 | `989273c04cbfaffad042f941b40d993f38094999` | 11 | 8 | 1 | 152–156 | 2026-12-16-RTPC-13-16-short-review.md |
| 16 | `65d19b12b9f0118b3fb3f86281426e427ab36801` | 45 | 37 | 4 | 157–182 | 2026-12-16-RTPC-13-16-short-review.md |

Wskazane jednostki tabel oraz opisane dodatkowe partie tekstu ciągłego rozliczone w czterech raportach źródłowych. Brak nowych przykładów; R3 i S3 rozliczono oddzielnie. Pogrupowana migawka zależności w rejestrach dla 05–16 jest konserwatywnym świadectwem wspólnego odbioru, nie gotowym grafem zależności dowodowych.

## Uzgodnienie zależności
25 unikalnych zależności spoza pakietu zweryfikowano na aktualnym kandydacie (zgodne bloby); zależności wewnątrz pakietu przepisano na ostateczne, odebrane bloby. Trzy zmiany w czasie kampanii: RTPC-09 z 04979f7597755faf3b7a498e9a71d86c040c9f86 na 33943d9b27c9935d8aaee6d368a11a0390b95c5c (jawne typy, indeksy i oznaczenia; definicja RS i jej hipotezy zachowane); RTPC-12 z 218c51c870abe57ae8b2873c7d6cb8e5ee979509 na 09fa84502ab33ba7ad97a7b6a9e21c7e4f0370bf (oznaczenie zwykłej RS, właściwy odsyłacz do AC, jawny typ klasy w uzupełnieniu Alexiewicza i ciągów; tezy używane w 05–08 zachowane); RTPC-13 z a21e1e7a6ac527c023f35f98b730d0e67aaa07f7 na c697f1676efaf34b86444113a3f96c5235169286 (jawne hipotezy, konteksty, odsyłacze; używane rachunki Daniella–Stone'a zachowane). Porównano delty, nie ponawiano odbioru całych rozdziałów. Produkcyjna delta niezwiązana: robocze, nieaktywne źródła DG/TD i plan DG. Nie nadajemy globalnego S; pozostaje osobne rozliczenie właścicieli, niejawnego grafu i archiwów, a potem rozpoznanie luk rachunku Banacha.
