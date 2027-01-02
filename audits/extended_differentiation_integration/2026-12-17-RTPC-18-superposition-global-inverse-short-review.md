# RTPC-18 — superpozycja, funkcjonały całkowe i globalna odwracalność

Data: 2026-12-17. Skrócona procedura globalna (16.12), bezpośrednio ITER6. Kontynuacja uzgodnionego zakresu etapu 09 i wcześniejszych bloków RTPC-17/28. Nie ponawiano wcześniej odebranego materiału.

## 1. Manifest i właściciele

Źródło: `chapters/pl/extended_differentiation_integration/18-pochodne-wyzszych-rzedow-i-lokalne-twierdzenia-analizy-nieliniowej.tex`.
Stary blob `f5d619226eaf83139d5eae9de725d6500c5d79a3`, commit treści `86cd9dc5c83864c14ac51cd2b84fafeb926d6784`, końcowy blob `c28b026d144ce6ca6f1f743a5b2dcc3542120d10`, commit `77cdc8b8c566d4639eeb01c47afe1e8416c4c633` (wyłącznie zamiana notacji mathscr na istniejące mathcal, bez zmiany matematyki). Historyczny formalny odbiór z 17.12 na wskazanym starym blobie: 50001084257 CI/PDF, 50000874177 resolver, artefakt 17092215644. Nie przypisujemy go nowemu źródłu.

Kwerenda aktualnych FSG-03/04, PDE-25/26, AM2-19/21, AF-12 oraz indeksu i raportów archiwalnych: FSG-03 zawiera konkretną różniczkę całki kwadratu; PDE-25 lokalną kontrolę superpozycji w szczególnym przypadku i ostrzeżenie dla L²; AM2-21 warunkuje globalny dyfeomorfizm na obraz wcześniejszą różnowartościowością. Nie znaleziono w tym zakresie ogólnych twierdzeń nowej delty. Nie powtarzamy istniejących przykładów ani kursu L^p. Właścicielem ogólnego rachunku jest RTPC-18.

Odczytane źródła: RTPC-17 `e78c43fb1c46aacd57ba375ad313c6cede70b12d` (nierówność o wartości średniej, FTC Banacha); GT-07 `68938a73015cb1857de29369f0d6939d0420fb18` (trwałość zwartości); AM2-21 `38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4` (odwrotność po założeniu różnowartościowości). Nowe odsyłacze zewnętrzne: GT-07::thm:topog-zwartosc-trwalosc i AM2-21::ma2:cor:inverse-global-injective; oba cele istnieją. AM2-21 było już zależnością RTPC-18, GT-07 nie odsyła do RTPC. Pozostałe odsyłacze do odebranych RTPC-17/18.

Dwie wstawki: sekcja przed szeregiem Neumanna i podsekcja na końcu funkcji odwrotnej. 6 nowych jednostek (1 lemat, 1 definicja, 2 twierdzenia, 2 wnioski), 5 dowodów, tekst ciągły. Brak nowych przykładów i rysunków. Usunięcie wstawek odtwarza poprzednie źródło dokładnie; notacja techniczna po korekcie nie narusza starego zakresu.

## 2. Przygotowanie i jeden audyt naprawczy

- Rozróżniono gwarancję otwartej dziedziny C(K;U) od kompaktowości obrazu konkretnej funkcji; K niepusty zwarty Hausdorffa, E,F Banacha, normy supremum i wieloliniowe. Udowodniono zupełność, otwartość i jednostajny warunek dla punktów bliskich zwartemu obrazowi, nie używając fałszywej zwartości kul.
- Uzupełniono dobrze określoną ewaluację operatorów, teleskopowe oszacowanie, j=0 i przestrzeń zerową. Wyższe pochodne uzyskano w normie operatorowej, z kontrolą odcinka i reszty, a nie z samych pochodnych punktowych.
- Funkcjonał całkowy: skończona dodatnia miara borelowska, rzeczywiste wartości, liniowy ograniczony operator całkowania. Bez twierdzenia o pełnym L^p.
- Globalna odwrotność: hipoteza całej przestrzeni Banacha, odwracalność w każdym punkcie, dodatniość infimum na każdej ograniczonej kuli wynika z rozbieżności. Ciągła minoranta a zamiast różniczkowania potencjalnie nieciągłego b; długość krzywej zamiast różniczkowania normy. W szczególności nie zakładamy zwartości ograniczonych kul.
- Osobno istnienie i jednoznaczność podniesień, przedłużenie przez zupełność, lokalna zgodność odwrotności na skończonych przedziałach i na złączach, ciągłość wybranej odwrotności, otwartość i domkniętość jej obrazu, spójność E. Uwzględniono stały odcinek, skrajne parametry i przestrzenie zerowe we wniosku. Korekta makra po odczycie preambuły jest wyłącznie notacyjna, bez nowego pakietu.

## 3. Jeden wspólny E3/DG-01

DG-01: PASS merytoryczny dla delty (6/6 jednostek i 5/5 bloków proof, ponadto tekst ciągły).
1. Compact-neighborhood-control: skończone podpokrycie kulami, minimum promieni, nierówność trójkąta; zapewnia zarówno zawieranie w U, jak i kontrolę przyrostu.
2. Nemytskii-continuous: norma supremum, skończoność, zupełność od punktowych granic do ciągłości i zbieżności jednostajnej, otwarta dziedzina przez ten sam lemat.
3. Nemytskii-cm: ciągłość wspólnej ewaluacji na A i kierunkach z rozwinięcia teleskopowego; ograniczoność przez supremum norm na zwartym obrazie; ciągłość T_j; reszta D^j φ z oszacowania średniej wartości w normie wieloliniowej przy kontrolowanej pochodnej; supremum po wszystkich kierunkach i punktach, izometria currying, indukcja. Nie zakładano jednostajnej ciągłości na całej kuli.
4. Integral-functional-cm: każde w ciągłe jest mierzalne i ograniczone, całka istnieje przy μ(K)<∞, I liniowe z normą co najwyżej μ(K); operator postkompozycji przenosi normowe reszty wszystkich rzędów.
5. Hadamard-Levy: b monotoniczna, dodatnia na skończonych promieniach; a ciągła, A rośnie do nieskończoności; A(length) ograniczona przez długość odcinka obrazu, stąd wspólna ograniczoność promienia i prędkości; Cauchy przed końcem i lokalne przedłużenie. Jednoznaczność na przedziałach przez zbiór otwarto-domknięty. Ciągłość sekcji g przez skończony podział i zgodność lokalnych odwrotności na złączeniach. Obraz g otwarty i równy domkniętemu zbiorowi punktów stałych g∘f. Spójność E daje bijekcję, a wcześniejsze lokalne twierdzenia regularność odwrotności.
6. Bounded-inverse-derivative-global: b≥1/M, warunek rozbieżności, wzór na pochodną g i nierówność o wartości średniej na całym F. Przypadek E=F=0 bez dzielenia przez zero.

E3: brak nowych przykładów i rachunków w funkcji przykładów. Dotychczasowe 7 przykładów pozostają niezmienione i nie wymagają ponownego odczytu. Nie nadano nowego formalnego statusu E3 bez odbioru technicznego.

## 4. Jeden wspólny S3/R3 (DK-01)

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| Kontekst i zupełność C(K;E) | PASS | PASS | K, E,F, norma, dziedzina oraz argumenty, granica punktowa/jednostajna; niepustość K. |
| rtpc:lem:compact-neighborhood-control | PASS | PASS | P niepusty zwarty w otwartym U, x i z określone, ε,δ i kwantyfikatory; nierówność i zawieranie. |
| rtpc:def:nemytskii-continuous | PASS | PASS | Ciągła φ:U→F, dokładna dziedzina, działanie punktowe, wartości w C(K;F); otwartość także dla pustego W. |
| rtpc:thm:nemytskii-cm | PASS | PASS | m≥1, wszystkie j i kierunki, L^j i normy, T_j, L, j=0 i zerowy przyrost; pełny warunek Frécheta. |
| rtpc:cor:integral-functional-cm | PASS | PASS | μ skończona dodatnia borelowska, J skalarne, jawna zmienna i miara, j i kierunki, I i jego oszacowanie. |
| Tekst o L^p | PASS | PASS | 1≤p<∞, brak automatycznego przeniesienia normy supremum. |
| rtpc:thm:hadamard-levy-global-inverse | PASS | PASS | E,F niezerowe, cała dziedzina E, izomorfizmy, b(r) określone dla r≥0, całka niewłaściwa, podniesienia z zerem, skończone złącza, bijekcja i regularność. |
| rtpc:cor:bounded-inverse-derivative-global | PASS | PASS | M>0 i wszystkie x, globalne y,z, osobny przypadek zerowy. |

## 5. Technika

Statycznie: 8 nowych etykiet (2 sekcje/subsekcje i 6 jednostek), 45 etykiet w całym rozdziale, 91 zwykłych odsyłaczy (21 nowych wystąpień, 11 odrębnych celów), 2 nowe atlasref, 29 proof (24+5); poprawne zagnieżdżenie nowych środowisk, parzysta matematyka śródtekstowa, brak duplikatów względem starej treści, wszystkie cele znalezione w aktualnie odczytanych źródłach. Preambuła i makra wspólne niezmienione; użyto istniejących mathcal. Kontrakty historycznych testów AF-15 i AF-15B nie zawierają stałego licznika środowisk RTPC-18 wymagającego zmiany; nie osłabiano testów.
Nie uruchomiono dodatkowego ręcznego globalnego CI/resolvera ani osobnego PDF. Uzgodnione delty RTPC-17/28/18 mają odtąd komplet merytoryczny, rejestry formalne pozostają związane z poprzednimi blobami do wspólnego odbioru technicznego.

**RTPC-17/18/28 — następnie:** jeden wspólny zakresowy CI/PDF, resolver, odbiór faktycznych nowych delt, cztery rejestry i końcowy S. Nie ponawiać odebranej matematyki pozostałych rozdziałów ani ponownie kompilować bez zmiany wejść.
