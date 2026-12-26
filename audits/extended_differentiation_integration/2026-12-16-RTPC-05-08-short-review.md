# RTPC-05–08 — skrócony audyt i przekazanie do odbioru wspólnego (16.12.2026)

Przydział RTPC-short-01-16-2026-12-16, kontynuacja audytu 02–04 na kandydacie 94671fbbca1b64d52b1e6c7c8c4c491dcc6a231b. Produkcyjne źródła 05–08 porównane z kandydatem przed zapisem: identyczne. Odczyt AGENTS, wskazanych standardów i wcześniejszego punktu wznowienia; procedura użytkownika: jeden naprawczy, jeden E3/DG-01, jeden R3/S3. Nie poszerzano materiału, nie dodawano przykładów ani nie odtwarzano historycznych stabilizacji. Oceny poniżej są merytoryczne, nie formalne PASS E3/DG-01 przed wspólnymi bramkami technicznymi.

## Audyt naprawczy — rzeczywiste delty

- RTPC-5: `chapters/pl/extended_differentiation_integration/05-calka-mcshane-a-i-przestrzenie-bv-ac.tex` — `645b7b30810af23b1781cd2cb05aaf3988291aa3` → `b843625cd4b5f5b735ed1d266350ee0e77725531`. Riemann→McShane: oszacowanie różnicy sumy i istniejącej całki Riemanna, nie jeszcze niezdefiniowanej dla f całki McShane’a. Jawne typy i kwantyfikatory ciągów, definicje części dodatniej i ujemnej, reprezentant pochodnej.

- RTPC-6: `chapters/pl/extended_differentiation_integration/06-waska-calka-denjoya.tex` — `9e953ff73964b1b5e4550ff0bd8c75d6b4553c87` → `4610a57dbf00d0a290d5bac41ec040ea56afb5dd`. Jawne dziedziny F/f, typy zbiorów i ψ, odniesienie do konstrukcji ciągłości przedłużenia bez korzystania z mocniejszego założenia AC*, podprzedziały.

- RTPC-7: `chapters/pl/extended_differentiation_integration/07-calka-perrona.tex` — `6d6fdbe18898386190b1e72c17001216dc9dd665` → `bc9003483fe4e10124ce7ce6d7caa9cd6e7de838`. Wyjaśniono sprzeczność w dowodzie porządku (iloraz ≤0 z maksymalności, >0 z Dini); jawna wspólna f, typ H, końce i jednostronność, zakres Lipschitza i dziedzina f.

- RTPC-8: `chapters/pl/extended_differentiation_integration/08-szeroka-calka-denjoya.tex` — `51a1c1ebaeb10b7d2547a7148f99ef8503ac8b6c` → `00fde330c5a2d3576fb07e6c570538ad2c41f43d`. Jawnie niejednopunktowy przedział dla właściwej inkluzji, afiniczne przeniesienie dowodu, typy funkcji i ciągów, zbiór złych ilorazów, wcześniejszy dowód ciągłości wahania w 06 zamiast zbędnego odsyłacza w przód, jawna definicja i suma RS z odsyłaczem do 09, dziedzina osobliwości logarytmicznej.

## Pokrycie E3/DG-01 i R3/S3 (lokalne)

W każdej jednostce sprawdzono hipotezy i przypadki brzegowe oraz typy i zakres kontekstu; odczyt dowodów i przykładów uwzględnia poniższe konkretne argumenty. Konwencje RTPC-04 (rzeczywiste funkcje na przedziale zwartym, a<b poza zaznaczoną degeneracją) i definicje RTPC-03 są jawnie przywołane. Brak nowych przykładów; rachunki wcześniej wykazane w RTPC-04 nie były ponawiane.

### RTPC-05 — 17 jednostek środowiskowych; 14 dowodów

| Jednostka | R3 | S3 | Odczyt E3/DG-01 |
|---|---|---|---|
| 1. definicja | PASS | PASS | Podział wolny i McShane: znacznik w dziedzinie, niekoniecznie w komórce; dodatnie cechowanie, singleton. |
| 2. Bezpośrednie porównanie całek Riemanna i McShane'a | PASS | PASS | Riemann→McShane→KH: komórki wewnętrzne, znaczniki w węzłach, budżet Darboux; poprawione przedwczesne użycie całki McShane’a. |
| 3. Kryterium Cauchy'ego, liniowość i porządek | PASS | PASS | Cauchy i liniowość: istnienie podziału z Cousina, ciąg malejących cechowań, granica rzeczywista, porządek. |
| 4. Zmiany na zbiorze zerowym dla całki McShane'a | PASS | PASS | Zmiana na zbiorze zerowym: warstwy wartości, rozłączne wnętrza, miarowe oszacowanie nawet dla wolnych znaczników. |
| 5. Bezwzględna całkowalność | PASS | PASS | Moduł: wspólne rozdrobnienie i oba dopuszczalne znaczniki; porównanie maksymalnych i minimalnych sum. |
| 6. McShane = Lebesgue | PASS | PASS | Lebesgue→McShane: warstwy kh, otwarte otoczenia z sumowalnymi budżetami i błąd na złych zbiorach; odwrotnie mierzalność KH, moduł i obcięcia. |
| 7. Kryterium bezwzględnej całkowalności KH | PASS | PASS | Bezwzględna KH: nieujemne obcięcia, MCT; przypadek ograniczony i singleton. |
| 8. Części dodatnia i ujemna w kryterium KH | PASS | PASS | Części dodatnia/ujemna: definicje, równoważności, jeśli warunkowo całkowalna, obie całki części nieskończone. |
| 9. Kryterium oparte na funkcji pierwotnej | PASS | PASS | Pierwotna: jawny typ F, reprezentant f z AC i równość prawie wszędzie; brak cyklu. |
| 10. Funkcja Cantora nie jest bezwzględnie ciągła | PASS | PASS | Cantor: bezatomowa dystrybuanta, normalizacja, lokalna stałość, sprzeczność z FTC i zerową całką KH. |
| 11. Funkcje charakterystyczne zbiorów mierzalnych | PASS | PASS | Charakterystyczna: zwarte K i otwarte O, komórki z odpowiednimi znacznikami, kontrola długości. |
| 12. Funkcje proste | PASS | PASS | Proste: skończona kombinacja, nie wymaga rozłączności E_k. |
| 13. Zbiór Cantora | PASS | PASS | Cantor i Dirichlet: oba zbiory zerowe, nieciągłości; w Dirichlecie niecałkowalność Riemanna. |
| 14. Działania kratowe | PASS | PASS | Kratowe: tożsamości modułu, liniowość, f±. |
| 15. Wspólne cechowanie | PASS | PASS | Wspólne cechowanie: granica skończonych sum, ciąg Cauchy’ego całek; jawna dziedzina. |
| 16. Zbieżność jednostajna | PASS | PASS | Jednostajna: oszacowanie różnicy przez normę sup, także nieograniczone funkcje; singleton. |
| 17. Lokalność, zbieżność monotoniczna i zmajoryzowana | PASS | PASS | Lokalność i graniczne: uzupełnianie Cousinem, rozcięcie komórki z c, DCT, MCT po odjęciu f_1. |

### RTPC-06 — 21 jednostek środowiskowych; 16 dowodów

| Jednostka | R3 | S3 | Odczyt E3/DG-01 |
|---|---|---|---|
| 1. Wąska całka Denjoya | PASS | PASS | Definicja D*: pochodna prawie wszędzie, akceptacja wartości na zbiorze zerowym; jednoznaczność wykazana później. |
| 2. Zaniedbywalne wahanie na zbiorze zerowym | PASS | PASS | Zaniedbywalne wahanie AC*: sumowalność oscylacji luk, skończone duże luki, cięcie komórek w skrajnych punktach E, budżet. |
| 3. wniosek | PASS | PASS | ACG*: przypisanie najmniejszego indeksu pokrycia, sumowalny błąd. |
| 4. Całkowalność pochodnej prawie wszędzie funkcji $\AC G_*$ | PASS | PASS | Całkowalność pochodnej ACG*: różniczkowalność, wahanie na N, cechowanie funkcji zerowej poza N, teleskopowanie; ograniczenie. |
| 5. Przedłużenie ze zbioru domkniętego | PASS | PASS | AC(E): afiniczna interpolacja i ciągłość, całkowalne nachylenia luk, regularność i miara obrazu. |
| 6. Przedłużenie afiniczne przez luki | PASS | PASS | AC*(E): implikacja AC(E), konstrukcja przedłużenia; przypadek niepusty. |
| 7. Różniczkowalność prawie wszędzie na zbiorach $\AC_*$ | PASS | PASS | Pochodna: sumowalność amplitud, zbiory wyjątkowe typu limsup z miarą zero, wyłączenie końców i skończonych luk, iloraz. |
| 8. Zaniedbywalne wahanie pierwotnej KH | PASS | PASS | KH: Saksa–Henstocka, dopełnienie podziału i nieujemne \|f\|χ_N. |
| 9. Pokrycie z ograniczoną sumą oscylacji | PASS | PASS | Pokrycie BV*: A_n i domknięcia, krótkie przedziały rozdzielone na dwie grupy, granica z ciągłości, długie przedziały. |
| 10. Wzmocnienie kontroli oscylacji do $\AC_*$ | PASS | PASS | BV*→AC*: przedłużenie G, wahanie, zaniedbywalne wahanie G, ciągłość wahania, miary Stieltjesa i pochodne, argument cechowaniowy bez cyklu, ogon luk. |
| 11. Charakteryzacja funkcji pierwotnych KH | PASS | PASS | Charakterystyka: oba kierunki przez wcześniejsze lematy, h=F′ p.w. |
| 12. Denjoy = KH | PASS | PASS | D*=KH: zmiany na zbiorze zerowym, stałość różnicy, dobrze określona całka. |
| 13. Kryterium zaniedbywalnego wahania na zbiorze wyjątkowym | PASS | PASS | Kryterium N: wszystkie trzy implikacje, końce w N, budżet błędu i każde x. |
| 14. Zaniedbywalne wahanie na zbiorze przeliczalnym | PASS | PASS | Przeliczalny N: co najwyżej dwie komórki na znacznik, sumowalny budżet. |
| 15. Całkowalność z definicji Denjoya | PASS | PASS | Przykład x²cos: ciągłość i C¹ poza 0, pokrycie, wartość −1; odsyłacz do zweryfikowanej rozbieżności modułu. |
| 16. Wąska i szeroka całka Denjoya | PASS | PASS | Uwaga o dwóch całkach: różne klasy i rodzaje pochodnej; zapowiedź RTPC-08. |
| 17. Przeliczalny zbiór punktów nieróżniczkowalności | PASS | PASS | Przeliczalny zbiór nieróżniczkowalności: domknięte E_n, kontrola oscylacji i singletony. |
| 18. Funkcja z przeliczalnie wieloma impulsami i punktem skupienia | PASS | PASS | Impulsy: rozłączne nośniki, przedłużenie ψ, ciągłość w 0, harmoniczna suma wahań i całek modułu. |
| 19. Sklejanie pierwotnych | PASS | PASS | Sklejanie: zgodność pokryć na obu częściach, wyjątkowy c, teleskopowanie. |
| 20. Pochodna prawie wszędzie nie identyfikuje pierwotnej | PASS | PASS | Uwaga Cantora: zerowa pochodna p.w. lecz różne wartości końcowe. |
| 21. Ograniczone wahanie pierwotnej Denjoya | PASS | PASS | ACG*∩BV: rozkład Jordana, całkowalność pochodnej i FTC; Var=całka modułu. |

### RTPC-07 — 14 jednostek środowiskowych; 9 dowodów

| Jednostka | R3 | S3 | Odczyt E3/DG-01 |
|---|---|---|---|
| 1. Pochodne Diniego i funkcje porównawcze | PASS | PASS | Definicja: rzeczywiste f, majoranta/minoranta Dini i kresy, jednoelementowy przedział. |
| 2. Porządek funkcji porównawczych | PASS | PASS | Porządek: G=H+ηx, po prawej od maksimum ilorazy niedodatnie, a z Dini dodatnie; jawnie jedna f dla M,m. |
| 3. Mała ciągła korekta na zbiorze wyjątkowym | PASS | PASS | Mała korekta: miary bezatomowe w lukach, kontrola F przez G i R, regularność zewnętrzna, warstwy \|f\|, jednostajna zbieżność H. |
| 4. Kontrola sum z funkcji porównawczych | PASS | PASS | Sumy: ilorazy z obu stron, odwrócenie nierówności dla u−t<0, teleskopowanie. |
| 5. Perron i KH | PASS | PASS | Perron↔KH: budżet M−m, ACG* i korekta na N, kresy i ε. |
| 6. Odtwarzanie pochodnej | PASS | PASS | Pochodna: odwołanie do przykładu o dowolnych pochodnych w RTPC-04; końce. |
| 7. Funkcja charakterystyczna liczb wymiernych | PASS | PASS | χ_Q: otwarty O małej miary, M ciągła, pochodne jednostronne, m=0, kresy. |
| 8. Dlaczego warunek punktowy jest ważny | PASS | PASS | Cantor: kontrprzykład dla osłabienia warunku p.w., M=0 i m=C. |
| 9. Aproksymacja całki przez funkcje górne i dolne | PASS | PASS | Aproksymacja: wybór z inf/sup, monotoniczność różnicy. |
| 10. Bezpośrednia konstrukcja dla funkcji z kontrolowanym zbiorem wyjątkowym | PASS | PASS | Kontrolowany N: zwarte E, względny warunek Lipschitza, skończona B, regularność, kontrola Dini, ε. |
| 11. Granica argumentu | PASS | PASS | Uwaga o ograniczeniu argumentu: mała korekta na pokryciu ACG* zamiast jednej stałej. |
| 12. Funkcje kawałkami gładkie | PASS | PASS | Kawałkami C¹: z twierdzenia Lagrange’a globalny Lipschitz, skończone E, zmiana na końcach. |
| 13. Wartość bezwzględna | PASS | PASS | \|x\|: dziedzina, f(0)=17, różnica końców 2−1=1. |
| 14. Jednostajna aproksymacja pierwotnej Perrona | PASS | PASS | Jednostajne widełki: ograniczenia funkcji porównawczych, kierunki granic Dini, addytywność, monotoniczność M−m. |

### RTPC-08 — 27 jednostek środowiskowych; 15 dowodów

| Jednostka | R3 | S3 | Odczyt E3/DG-01 |
|---|---|---|---|
| 1. Szeroka całka Denjoya | PASS | PASS | D szeroka: ACG, pochodna aproksymatywna, zmiany na zbiorach zerowych. |
| 2. Pochodna aproksymatywna i jednoznaczność | PASS | PASS | Jednoznaczność: punkty gęstości E_n, przedłużenia AC, miara obrazu i stałość; liniowość. |
| 3. Właściwe rozszerzenie klasy KH | PASS | PASS | Ścisła inkluzja na niejednopunktowym przedziale: klasy ACG*, ACG i afiniczna zmiana zmiennej. |
| 4. Oscylacje w lukach zbioru Cantora | PASS | PASS | Oscylacje Cantora: Baire w K, liczby luk, amplitudy, pochodna, rozbieżność modułu i brak KH. |
| 5. Granica punktowa i jednostajna granica pierwotnych | PASS | PASS | Granica punktowa: skończone C¹ z zerowymi przyrostami na brzegach luk; oszacowanie sup, brak wspólnego cechowania; zapowiedź RTPC-12. |
| 6. Granica teorii | PASS | PASS | Uwaga o funkcji Cantora: nie ACG przez jednoznaczność i niezerowy przyrost. |
| 7. Brak kontroli oscylacji na lukach | PASS | PASS | AC vs AC*: zero przyrostów na K, suma długości→0 i oscylacji=1/2. |
| 8. Wzór Newtona--Leibniza dla szerokiej całki Denjoya | PASS | PASS | FTC: ograniczenie pokrycia, lokalność pochodnej aproksymatywnej, singleton. |
| 9. Lokalność i liniowość szerokiej całki | PASS | PASS | Liniowość i lokalność: domknięte przecięcia, sklejenie przez stałą, zbiory wyjątkowe. |
| 10. Oszacowanie miary obrazu przez pochodną aproksymatywną | PASS | PASS | Miara obrazu: borelowska nadotoczka D, dysjunkcja D_n, miara zewnętrzna, także nieskończona całka. |
| 11. Własność Luzina i ograniczone wahanie | PASS | PASS | Luzin N i BV: rozkład Jordana, ciągłość wariacji z RTPC-06, dystrybuanty, AC i wzór Var. |
| 12. Porządek i całkowalność bezwzględna w szerokim sensie Denjoya | PASS | PASS | Porządek: pierwsze trafienie w poziom, ujemne sieczne na połowie otoczenia, obrazy N,Z zerowe, sprzeczność; całkowalność modułu. |
| 13. Twierdzenia graniczne dla szerokiej całki Denjoya | PASS | PASS | Graniczne: wspólne wyjątki, nieujemne różnice, MCT/DCT; norma L1 i wahanie oraz jednostajność na podprzedziałach. |
| 14. Lemat Fatou dla szerokiej całki Denjoya | PASS | PASS | Fatou: u_n=f_n−g, skończona granica dolna całek, mierzalność i nieujemność, nierówność Fatou. |
| 15. Konieczność ograniczenia od dołu w lemacie Fatou | PASS | PASS | Kontrprzykład Fatou: −n χ_(0,1/n), granica 0, całka −1, brak dolnego ograniczenia przez harmoniczną sumę. |
| 16. Podstawienie w szerokiej całce Denjoya | PASS | PASS | Podstawienie: bi-Lipschitz z m,M, obrazy komórek, gęstość złych ilorazów, reguła łańcuchowa i orientacja. |
| 17. Mnożniki o ograniczonym wahaniu w szerokiej całce Denjoya | PASS | PASS | Mnożnik BV: definicja RS i oszacowanie przyrostu H, ACG, różniczkowanie V także bez prawostronnej ciągłości przez W, aproksymatywna granica ilorazu. |
| 18. Całkowanie przez części z mnożnikiem bezwzględnie ciągłym | PASS | PASS | Części w AC: reprezentacja g′ i sumy RS, błąd przez moduł ciągłości. |
| 19. Dołączenie końca przedziału w szerokiej całce Denjoya | PASS | PASS | Hake: granica całek ogonów, konstrukcja F ciągła także w a, przeliczalne pokrycie. |
| 20. Dołączenie prawego końca i obu końców przedziału | PASS | PASS | Dwa końce: odbicie z pochodną −1, oddzielne granice, sklejenie. |
| 21. Symetryczne obcięcie nie wystarcza | PASS | PASS | Symetryczne obcięcie: log x+log(1−x), symetryczna całka 0, osobne granice ±∞. |
| 22. Konieczny warunek na osobliwość końcową | PASS | PASS | Warunek końcowy: ograniczenie ciągłej pierwotnej, konieczna skończona granica Riemanna. |
| 23. Dodatnia osobliwość potęgowa | PASS | PASS | Potęgowa: próg p=1 dla Lebesgue’a i Denjoya, p=0 dla Riemanna, MCT. |
| 24. Oscylacja zmienia próg | PASS | PASS | Oscylacyjna: progi p<1 i p<2 z RTPC-04, brak ograniczoności dla p>0. |
| 25. Osobliwość logarytmiczna | PASS | PASS | Logarytmiczna: dziedzina [0,e⁻¹], podstawienie u, próg q>1 i nieograniczoność e^u/u^q. |
| 26. Ograniczona funkcja niecałkowalna Riemanna | PASS | PASS | Gruby Cantor: domknięty zbiór o pustym wnętrzu i dodatniej mierze; punkty gęstości, dowolna zmiana na zbiorze zerowym. |
| 27. Nazewnictwo i oddzielne poziomy teorii | PASS | PASS | Uwaga terminologiczna: rozróżnienie całości klas, związek pochodnej zwykłej i aproksymatywnej. |

### Istotne jednostki ciągłe
| Jednostka | R3 | S3 | Odczyt |
|---|---|---|---|
| 05: konwencja sum wolnych i porównanie z KH | PASS | PASS | Zob. definicja i bezpośrednia inkluzja; porównanie rozdrobnienia, jawne znaczniki. |
| 06: definicja zaniedbywalnego wahania | PASS | PASS | Dowolne N, dodatnie cechowanie na N, częściowe podziały z wewnętrznymi znacznikami. |
| 07: porównanie konstrukcji Perrona/KH | PASS | PASS | Funkcje porównawcze dają cechowanie, odwrotnie ACG* i korekta. |
| 08: wstęp i konwencje | PASS | PASS | AC(E) vs AC*(E), odsyłacz do pochodnej aproksymatywnej i liniowości, otoczenia wnętrza; definicja RS przy użyciu oraz odesłanie do 09. |

## Zależności i kontrola statyczna
Sekwencje etykiet zachowane w całości: 18/18, 29/29, 11/11, 24/24. Środowiska zbilansowane, heurystyczna kontrola różniczek w blokach matematycznych: zero kandydatów do poprawy. Wszystkie jawne etykiety źródłowe znalezione w odczytanych blobach, w tym it:thm:alexiewicz-completion w RTPC-12. Wstępna kontrola statyczna nie zastępuje produkcyjnego resolvera. RTPC-08 → RTPC-09: zależność dowodowa RS, przed użyciem wskazano definicję; RTPC-08 → RTPC-12: zapowiedź i odsyłacz tematyczny, nie zależność dowodu. RTPC-06 korzysta wyłącznie z niezależnego kierunku Lebesgue→McShane w RTPC-05, nie ma cyklu. Zapisane bloby odczytane i porównane z propozycją bez zmian.

Zależności na kandydacie (w tym faktyczne bloby po naprawach w tym samym pakiecie):
- `chapters/pl/extended_differentiation_integration/01-pochodne-uogolnione.tex`: `16e4c983e4f6ecf1f1ce92730d8e907e961d178e`
- `chapters/pl/extended_differentiation_integration/03-bv-ac-acg.tex`: `0290f3f5869c016a050375b8bacdf0b34ce5da17`
- `chapters/pl/extended_differentiation_integration/04-calka-kurzweila-henstocka.tex`: `ef91be981648a81befd0deae32d5295afe212572`
- `chapters/pl/extended_differentiation_integration/09-calka-riemanna-stieltjesa.tex`: `04979f7597755faf3b7a498e9a71d86c040c9f86`
- `chapters/pl/extended_differentiation_integration/05-calka-mcshane-a-i-przestrzenie-bv-ac.tex`: `b843625cd4b5f5b735ed1d266350ee0e77725531`
- `chapters/pl/extended_differentiation_integration/06-waska-calka-denjoya.tex`: `4610a57dbf00d0a290d5bac41ec040ea56afb5dd`
- `chapters/pl/extended_differentiation_integration/07-calka-perrona.tex`: `bc9003483fe4e10124ce7ce6d7caa9cd6e7de838`
- `chapters/pl/extended_differentiation_integration/08-szeroka-calka-denjoya.tex`: `00fde330c5a2d3576fb07e6c570538ad2c41f43d`
- `chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex`: `5909ede35bd1d0a5aede12c5c994003fd69d88a2`
- `chapters/pl/measure_theory/07-konstrukcja-calki-lebesguea.tex`: `f839edb8fcc6d3e4d21e2cd300b8e635a50d99c6`
- `chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex`: `f3b6b0a687891c507585dabd9738ef8acad83c7b`
- `chapters/pl/measure_theory/17-bezwzgledna-ciaglosc-osobliwosc-i-rozklad-lebesguea-miar.tex`: `055bac887817f29c183970646777a497e22271d9`
- `chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex`: `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c`
- `chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex`: `18657333469cfc952e6b459c653db0bad836dc40`
- `chapters/pl/geometric_measure_theory/02-rozniczkowanie-calek-i-miar.tex`: `3cc5e673bc5ea8f56ccdfecd205765d024695342`
- `chapters/pl/extended_differentiation_integration/12-rachunek-calek-cechowanych.tex`: `218c51c870abe57ae8b2873c7d6cb8e5ee979509`

## Stan i następny krok
Zakres 05–08 lokalnie odebrany w trybie skróconym; 02–08 oczekują na wspólne izolowane CI/PDF oraz resolver. Formalne rejestry niezmienione; historyczne CI 49635114186 pozostaje świadectwem poprzednich źródeł, nie nowych blobów. Nie uruchomiono odrębnego CI ani PR, nie scalono ITER6. Przejść do 09–12 na tej samej gałęzi; po 13–16 przekazać całość do wspólnego odbioru i formalizacji, następnie globalne S i rozpoznawanie luk rachunku Banacha. RTPC-01 formalnie już odebrany; bez ponawiania 01–08.
