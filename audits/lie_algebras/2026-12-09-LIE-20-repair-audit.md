# LIE-20 — pełny odczyt naprawczy (09.12.2026)

Właściciel LIE-owner. Szkic drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex. Wejście b0b9a2bc68b9dec7d9712f1e34163b5cfa8bdec7; poprawka 231ebc3d5cdbcd37a2b59a31d919053390a303df; odczyt po zapisie: 7717671175fc53d0d0a6dfad62634b8cc79e2040.

Odczyt 6/6 sekcji, 17/17 dowodów, 21 jednostek formalnych (w tym 4 definicje) i 12 grup tekstu ciągłego. Ocena R3/S3 jest diagnostyką naprawczą, nie pierwszą czystą stabilizacją ani formalnym DK-01. W tabeli PASS oznacza brak stwierdzonego defektu w odczycie naprawczym; defekt poprawiony pozostaje do czystego odczytu. Nie wykryto błędu głównych tez ani konieczności zmiany rachunku dowodów. Wszystkie etykiety zachowane.

## Jednostki formalne i dowody

| Jednostka i zakres po poprawce | Kontrola matematyczna i semantyczna | R3 | S3 |
|---|---|---|---|
| lie:def:abelian-extension, w. 15–27 | Rozszerzenie, dokładność, zadane działanie, centralność; odwrotność i na obrazie w tekście po definicji. | PASS | PASS |
| lie:prop:extension-action, w. 31–53 | Podniesienia, abelowość, niezależność, Jacobi i jedyność, centralność. | PASS | PASS |
| lie:def:extension-equivalence-splitting, w. 55–60 | Izomorfizm nad ustalonym jądrem i ilorazem, dwa rodzaje przekrojów. | PASS | PASS |
| lie:prop:extension-linear-section, w. 64–79 | Baza, przypadek pusty, bijekcja T_s, parametryzacja różnicy sekcji. | PASS | defekt: jawne argumenty T_s (02); poprawiono |
| lie:prop:extension-cocycle, w. 85–134 | Wartości w i(M), naprzemienność także char. 2, Jacobi i d²; s'=s+i b daje omega+d¹b. | PASS | defekt: argumenty i odwrotność na obrazie (01,03); poprawiono |
| lie:prop:extension-from-cocycle, w. 136–165 | Pełny Jacobi: trzy składniki modułowe oraz d²omega, dokładność i kocykl s0. | PASS | PASS |
| lie:thm:abelian-extension-classification, w. 167–198 | Obie implikacje równoważności, surjekcja, reprezentanci indeksowani zbiorem, zerowa klasa iff rozszczepienie; znak korekty minus. | PASS | PASS; doprecyzowanie kanoniczności (04) |
| lie:def:abelian-semidirect-product, w. 200–207 | Nawias dla omega=0, ideał po lewej. | PASS | PASS |
| lie:cor:extension-split-central, w. 209–215 | Klasa zerowa, działanie trywialne i suma prosta algebr. | PASS | PASS |
| lie:lem:casimir-two-cocycle, w. 223–283 | Z równania d²omega(v_i,x,y)=0 uzyskano C_B omega; dwa nawiasowe człony znikają z tensorowej niezmienniczości. Bez wymogu char. 0 lub skończoności V. | PASS | defekt: zakres delty, różniczka dla (h,V), a nie (g,M) (05); poprawiono |
| lie:thm:whitehead-two, w. 285–406 | Trywialny: Killing, D derywacją, b=-kappa(a,·). Nietrywialny: Killing na jądrze, ślad na wiernym ideale; c dim M=dim l. Weyl, zstępowanie układu liniowego; przypadki zerowe. | PASS | defekt: zakres skalarów w omega_L (06); poprawiono |
| lie:cor:whitehead-one-descent, w. 408–416 | Rozszerzenie skalarów, półprostota po rozszerzeniu, układ f(x)=x·m; bez powtórki LIE-11. | PASS | PASS |
| lie:lem:radical-solvable-quotient, w. 422–433 | Obie inkluzje, przeciwobraz rozwiązalnego ideału rozwiązalny z lematu o rozszerzeniu. | PASS | PASS |
| lie:lem:abelian-ideal-in-radical, w. 435–448 | Jacobi zapewnia ideałowość każdego wyrazu szeregu w całej g; ostatni niezerowy wyraz abelowy. | PASS | PASS |
| lie:def:levi-subalgebra, w. 450–458 | Dopełnienie wektorowe, nie wymagamy ideałowości; izomorfizm rzutu. | PASS | PASS |
| lie:thm:levi-decomposition, w. 462–510 | Indukcja ścisła po wymiarze, przypadki skrajne, preobraz czynnika Leviego, H², suma i przecięcie z r. | PASS | PASS |
| lie:prop:levi-semidirect-product, w. 512–546 | Derywacje, tożsamość reprezentacji, nawias przeniesiony przez T; rozróżnienie sumy przestrzeni i algebr. | PASS | PASS |
| lie:lem:levi-nilpotent-operators, w. 558–609 | Formalny exp(tD), podobieństwo macierzy, pierścień bez dzielników zera, współczynnik t, wspólna ścisła trójkątność, zejście i dolny szereg centralny. | PASS | PASS; doprecyzowano wstęp (07) |
| lie:lem:nilpotent-derivation-exp, w. 611–634 | N niezależne, odwrotność, dwumianowa reguła iterowanej derywacji i grupowanie skończone. | PASS | PASS |
| lie:lem:levi-exp-product, w. 636–703 | Skończony log, formalna tożsamość exp(log(1+X)), prawa pochodna P'P^{-1}; równanie ∂uF=Z'+[Z,F], odwrócenie p(ad_Z), indukcja po stopniu t. Nie zakłada się BCH. | PASS | defekt: dziedzina eksponentu poza derywacjami, identyczność przed użyciem i operator ad na wielomianach (08–11); poprawiono |
| lie:thm:levi-malcev-conjugacy, w. 705–765 | Indukcja w ilorazie, podniesienie z w [g,r], różnica przekrojów 1-kocyklem, Weyl wybór m w [s,a], znak -m, jeden eksponent przez poprzedni lemat. | PASS | PASS |

## Tekst ciągły poza środowiskami

| Grupa | Zakres | R3 | S3 |
|---|---|---|---|
| 1.1, w. 5–14 | Zakres ciała, modułu, nawias zerowy. | PASS | PASS |
| 1.2, w. 28–30 | Ideał i(M), iloraz, odwrotność na obrazie. | PASS | defekt (01); poprawiono |
| 1.3, w. 61–63 | Równoważność jako relacja i niezmienniczość rozszczepienia. | PASS | PASS |
| 2.1, w. 81–84 | Oznaczenia CE i różniczek w ustalonym kontekście. | PASS | PASS |
| 2.2, w. 216–218 | Przypadki zerowe, granica klasyfikacji abelowej. | PASS | PASS |
| 3.1, w. 219–222 | Zakres charakterystyki zero i skończonych wymiarów. | PASS | PASS |
| 4.1, w. 418–421 | Zmiana kontekstu: dowolna g, radykał. | PASS | PASS |
| 4.2, w. 459–461 | Równoważność dopełnienia i izomorfizmu rzutu. | PASS | PASS |
| 4.3, w. 547–553 | Iloczyn półprosty i kryterium ideałowości s. | PASS | PASS |
| 5.1, w. 554–557 | Reprezentacja dołączona, zapowiedź nilpotentności i eksponentu. | PASS | defekt kolejności oznaczeń (07); poprawiono |
| 5.2, w. 766–768 | Sprzężoność a dosłowna jednoznaczność. | PASS | PASS |
| 6.1, w. 769–808 | Synteza H² i H¹, typy przekrojów, zmiana charakterystyki i wymiarów; dwa schematy zależności; brak nowych twierdzeń. | PASS | defekt: zakres lokalnych hipotez oraz skróty przed użyciem (12–14); poprawiono |

## Poprawki
14 operacji lokalnych, nie 14 niezależnych błędów matematycznych: (01) odwrotność i na obrazie jako konwencja przed użyciem; (02–03) kwantyfikacja argumentów T_s i omega_s; (04) kanoniczna zamiast naturalnej bijekcji bez niezdefiniowanej naturalności; (05) zakres delty i różniczek CE w lemacie Casimira; (06) kwantyfikacja omega_L; (07) ad przed użyciem, nie zapowiadać nieokreślonego eksponentu; (08–11) skończony eksponent dla operatorów, nie tylko derywacji, jego przedłużenie na wielomiany, identyczność przed użyciem, dziedzina i reguła komutatora wielomianowego; (12–14) jawna zmiana kontekstu w syntezie i skróty kohomologii przed schematami, schematy pionowo zamiast obok siebie ze względu na ryzyko przepełnienia wiersza. Ostateczny wygląd schematów do sprawdzenia w PDF.

## Zależności i stan
LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c; LIE-03 62c47b460862349d6fae32fa07697839883cb791; LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994; szkic LIE-19 cd88310719b98fd2386f6784a38ce08e8b934d7b. Wszystkie 4/4 zgodne. 6 sekcji, 17 dowodów, 23 etykiety, 51/51 różnych celów odsyłaczy źródłowo; zbilansowane środowiska; kontrola strukturalna PASS, nie globalny resolver. Bez nowych przykładów, bez P2, CI/PDF, zmian rejestrów i formalnych awansów. Pełny skan historii Git pozostaje otwarty. Integracja 18–19 niezależna. 

Następnie pierwsza czysta stabilizacja 21+12 grup teorii i 17 dowodów na poprawionym blobie, R3/S3 osobno; potem druga stabilizacja i sceptyczny odbiór. Nie traktować tego odczytu naprawczego jako jednej z czystych stabilizacji.
