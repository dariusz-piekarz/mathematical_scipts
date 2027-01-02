# RTPC-20 — sceptyczny odbiór i przekazanie techniczne (13.12.2026)

Baza e99435da76e16adadc34ec428cdcdb2c417821bd; źródło a714c6d9618d9ee7cbe2677e0b4502c53abd27f0 zgodne ze stabilization-2.md (3c7a3956d2d0752893921e888bd7a3facc429ce1). Zmiany po tym commicie ograniczone do aplikacji i jej dokumentacji/testów. Zweryfikowano 12/12 blobów zależności wskazanych w stabilization-2.md, wszystkie identyczne. Odczyt AGENTS, standardów R3/S3, DG-01, E3 i aktualnego źródła. 51/51 wystąpień odsyłaczy ma źródłowo potwierdzony cel, zachowano 21 etykiet. Nie jest to produkcyjny resolver.

## Sceptyczny odczyt teorii
| Jednostka | R3 | S3 | Kontrola niezależnie od wcześniejszych uzasadnień |
|---|---|---|---|
| ma2:def:vector-primitive | PASS | PASS | Dziedzina rzeczywista również przy zespolonej przeciwdziedzinie; norma ilorazu dla h obu znaków; identyfikacja z operatorami R-liniowymi, nie z C-liniowymi na R. |
| ma2:prop:primitive-uniqueness | PASS | PASS | Nie zakłada się ciągłości f, różnica jest różniczkowalna; pochodna zero na całym odcinku wewnątrz J, rozłączność składowych nie pozwala wymuszać jednej stałej globalnej. |
| ma2:lem:primitive-cauchy | PASS | PASS | Wybrany ciąg podziałów sam nie wystarcza do definicji: dowód wykorzystuje dowolny P z małą średnicą i wspólny warunek Cauchy'ego; zupełność E konieczna dla tej argumentacji. |
| ma2:thm:primitive-subinterval | PASS | PASS | Te same dopełnienia, niezależne znaczniki na wspólnych końcach, przypadki u=a i v=b, przedziały jednopunktowe, normy przy odwróceniu granic. Nie ma użycia istnienia całki na podprzedziale przed kryterium Cauchy'ego. |
| ma2:thm:primitive-ftc | PASS | PASS | Całkowalność nie implikuje ciągłości f; ograniczoność już wykazana w RTPC-19. W punkcie ciągłości błąd średniej ograniczony przez lokalne supremum, z właściwą orientacją; brak obietnicy pochodnej w punktach nieciągłości. |
| ma2:cor:primitive-exists | PASS | PASS | J może być nieograniczony; dla każdego x wystarcza zwarty odcinek w J, nie zakłada się całkowalności na całym J. Stała normalizacji również dla x=t0. |
| ma2:thm:primitive-newton-leibniz | PASS | PASS | Skalarne twierdzenie AM1-30 obejmuje całkowalną nieciągłą pochodną; wartości f na końcach mogą być dowolne. Przemienność całki z każdym ciągłym R-liniowym funkcjonałem, separacja także dla zespolonego E jako rzeczywistego; E=0 nie wymaga wyboru funkcjonału. |
| rtpc:prop:riemann-primitive-characterization | PASS | PASS | Warunek na średnie dla wszystkich x i obu znaków h, dokładna tożsamość ilorazów; dowód konieczności nie zakłada ciągłości f, wystarcza całkowalność lokalna. |
| ma2:thm:primitive-operator | PASS | PASS | Zupełność C i C1 bez błędnego założenia różniczkowalności granicy; FTC stosowane do ciągłej granicy pochodnych. C1_a domknięte, obustronna odwrotność; normy zależą od wybranej normy sumy, świadek normy D nie wymaga osiągania supremum po wszystkich F; E=0 rozliczone. |
| rtpc:cor:volterra-iterates | PASS | PASS | m dodatnie całkowite, m=1 i x=a; C^m z indukcji, przedłużenie wielomianowe spełnia hipotezę otwartej dziedziny z RTPC-18, zera wszystkich niższych pochodnych, czynnik (x-a)^m i jakobian. Nie korzysta z twierdzenia o podstawieniu dowodzonego później; przenosi podziały afinicznie. Norma dla E≠0, funkcja stała jako świadek. |
| ma2:thm:primitive-parts | PASS | PASS | B dwuliniowe i ciągłe, ograniczenie z jednorodności, na realifikacji dalej dwuliniowe; reguła na otwartym wnętrzu, ciągłość składników na końcach, nie odwracamy kolejności w algebrze nieprzemiennej. |
| ma2:thm:primitive-substitution | PASS | PASS | Ciągłe f i C1 phi, pochodna złożenia na wnętrzu, ciągłe przedłużenie integrandu na końce. Monotoniczność zbędna, orientacja istotna; równe końce i phi stała dopuszczalne. |

## Sceptyczny odbiór przykładów (bez powtórnego liczenia)
- ma2:ex:primitive-signed-accumulation — PASS: interpretacja bilansu, monotoniczność na obu zamkniętych podprzedziałach z Lagrange'a we wnętrzu, maksimum 1/4 oraz całka modułu 1/2 zgodnie z odbiorem rachunku.
- ma2:ex:primitive-jump — PASS: skończona nieciągłość i całkowalność, różne pochodne jednostronne, nie tylko brak pochodnej jednej wybranej akumulacji: każda hipotetyczna pierwotna musiałaby mieć zgodne stałe przez ciągłość i niezgodne ilorazy.
- ma2:ex:primitive-discontinuous-derivative — PASS: pochodna w 0 i poza, t_k→0, ograniczoność na zwartym odcinku, przeniesienie skalarnej całkowalności, 2sin(1)e; nie jest to twierdzenie o dowolnych pochodnych.
- ma2:ex:primitive-parts — PASS: mnożenie skalarne nad R także dla zespolonego E, f,g klasy C1, znaki wyrazu brzegowego, rozdzielenie stałych wektorów, oba sposoby zgodne.
- ma2:ex:primitive-nonmonotone — PASS: phi ma równe końce i nie jest monotoniczna, oba wkłady przeciwne, zastąpienie pochodnej modułem daje inny wynik dla e≠0; rysunek i podpis odpowiadają skalarnej części, rachunki i współrzędne zachowane.
- ma2:ex:primitive-scope — PASS: wskaźnik punktu, F'(0) różna od f(0); drugi przykład G różniczkowalna również w 0, pochodna nieograniczona, zatem niecałkowalna Riemanna. Nie wyklucza całki KH.
- tekst ciągły, różne stałe na składowych — PASS: E niezerowe w kontrprzykładzie, obie funkcje lokalnie stałe, 0 wyłączone z dziedziny.
- tekst ciągły, okrąg — PASS: zamknięta krzywa, przyrost zero, niezerowa pochodna na całym wnętrzu; wykluczona równość wektorowa Lagrange'a, nie oszacowanie przyrostu.

Tekst ciągły sekcji 1–9 odczytany: orientacja brzegu odróżniona od miary liczącej, Riemann vs całka nieoznaczona, rzeczywiste typy, podziały i konwencja odcinka jednopunktowego, przemienność z operatorem, produkt E×C i norma sumy, ograniczenie zastosowania KH do skalarnej wersji. R3/S3 20/20 jednostek i powyższy tekst ciągły. Teoria 2+1 12/12, przykłady 1+1 8/8. Bez nowych defektów, bez zmian źródła.

## Przekazanie
Odbiór merytoryczny zakończony. Dokumentacja wystarcza do rozliczenia lokalnego pokrycia E3/DG-01/DK-01; nie wpisano formalnego PASS do wspólnych rejestrów (odczyt wpisów RTPC-20 w dużych plikach rejestrów niekompletny). Formalne uzgodnienie rejestrów, produkcyjny resolver i wzrokowy PDF pozostają centralne. Wymagany techniczny przebieg dla tego źródła należy zlecić markerem zakresowym, bez odrębnych pomiarów cache; aktualny dowód RTPC-19 nie pokrywa zmian RTPC-20. Następnie RTPC-21 według planu, bez ponawiania matematyki RTPC-20.
