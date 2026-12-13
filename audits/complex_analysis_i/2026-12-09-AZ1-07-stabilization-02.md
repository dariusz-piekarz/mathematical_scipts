# AZ1-07 — druga niezależna stabilizacja

Źródło drafts/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex, blob 2e5856320e88a8cb35b341820b96151b3ffa91d6, wejście 7c68fe973c0a6bb13718c2fda5d72dbac5fbc29e. Ponowny odczyt od początku do końca wszystkich sześciu sekcji, niezależnie od zaliczonej pierwszej stabilizacji. R3 i S3 oceniono oddzielnie. Brak zmian TeX.

| Grupa | Zakres | R3 | S3 | Uzasadnienie |
|---|---|---|---|---|
| 1 | Kontekst | PASS | PASS | Otwartość U dopuszcza pusty zbiór, obszar niepusty; obie klasy funkcji i metryka mają określone dziedziny. |
| 2 | Całka zespolona | PASS | PASS | Obrót przez sprzężenie I/|I| sprowadza nierówność do całki z części rzeczywistej; I=0 osobno. |
| 3 | Wirtinger | PASS | PASS | C¹ rzeczywiste, pochodne cząstkowe C-wartościowe, współczynnik 1/2 i znak i zgodne z AZ1-02. |
| 4 | Brzeg | PASS | PASS | M zwarta, G wnętrze, orientacja indukowana; ciągłe 1-formy na zwartym brzegu całkowalne z AM2-38. Parametryzacje jednokrotne. |
| 5 | Green | PASS | PASS | Dwie formy rzeczywiste dają -v_x-u_y oraz u_x-v_y; dokładnie 2i g_bar. AM2-40 stosowalne do M. |
| 6 | Cauchy–Pompeiu: teza | PASS | PASS | z wewnątrz G, jądro na brzegu bez osobliwości, f C¹ na otoczeniu domknięcia; punkt z dowolnej wartości nie wpływa na całkę. |
| 7 | Osobliwe jądro | PASS | PASS | Pierścienie półotwarte rozłączne, wszystkie promienie 0<|ζ-z|<r objęte; suma oszacowań 4πr, poza kołem ograniczenie B/ρ. |
| 8 | Wycięcie | PASS | PASS | r<ρ, nowe koło wewnątrz G, domknięcie i wnętrze M_r; łuk promienia s omija usunięte koło nawet gdy droga dotyka go jednokrotnie. |
| 9 | Granica | PASS | PASS | Ujemna orientacja nowego brzegu, mały okrąg daje 2πif(z), obszarowa całka zbieżna; znak -1/π po przeniesieniu. |
| 10 | Wniosek holomorficzny | PASS | PASS | AZ1-08 zapewnia C∞, Wirtinger znika; brak przesłanki globalnego Cauchy'ego. |
| 11 | Indeks drogi | PASS | PASS | Ślad zwarty i niepusty, jądro ciągłe poza nim; nie przypisuje wartości na śladzie. |
| 12 | Całkowitość | PASS | PASS | A bezwzględnie ograniczona na kawałkach, q'=0 i ciągłość na końcach, exp A(b)=1; argument rzeczywisty z Im A, różnica argumentów w 2πZ stała. |
| 13 | Lokalna stałość | PASS | PASS | Holomorficzność jądra dla m=1, ciągłość i dyskretność Z. Oszacowanie przez długość działa również dla drogi stałej; zewnętrze koła spójne także R=0. |
| 14 | Operacje | PASS | PASS | Odwrócenie i reparametryzacja mają dokładne hipotezy AZ1-05; wspólny początek zamkniętych dróg zapewnia zgodność końców; okrąg z wcześniejszego rachunku. |
| 15 | Łańcuch | PASS | PASS | C-wartościowe generatory z ustalonymi przedziałami, skończony nośnik, włączenie/ograniczenie przy zawieraniu U; zredukowany ślad jednoznaczny. |
| 16 | Brzeg | PASS | PASS | Współczynniki punktowe sumują końce minus początki, operator addytywny, zerowanie dla pętli i cyklu zerowego. |
| 17 | Całka | PASS | PASS | Ograniczenia g do każdego śladu; addytywność na wspólnej dziedzinie; LΓ skończone i nieujemne, zero dla pustego śladu. |
| 18 | Zastąpienia dróg | PASS | PASS | Odwrócona droga z dodatnim współczynnikiem zachowuje całkę i brzeg, ale nie jest tym samym formalnym generatorem. Składanie analogicznie. |
| 19 | Rozkład cyklu | PASS | PASS | Bilans skierowanych krawędzi także pętli i wielokrotności. Pierwsze powtórzenie wierzchołka daje zamknięty fragment, po usunięciu bilans pozostaje. Skończoność i niezależność od g. |
| 20 | Indeks cyklu | PASS | PASS | Suma indeksów z rozkładu poza pierwotnym śladem; całkowitość, lokalna stałość i wspólny zanik w nieskończoności; addytywność tylko na wspólnej dziedzinie. |
| 21 | Kwadrat | PASS | PASS | Cztery przyrosty argumentu π/2 od -π/4, kierunek dodatni. Wnętrze wypukłe, zewnętrze radialnie spójne z nieskończonością. |
| 22 | Siatka: wybór | PASS | PASS | Dodatnia odległość od dopełnienia, osobno U=C i K pusty; średnica √2h, skończona rodzina, P⊂U. |
| 23 | Siatka: krawędzie | PASS | PASS | Parametryzacje obu kierunków na [0,1], anulowanie całki i brzegu. Każda krawędź dotykająca K ma obydwa kwadraty wybrane, także przy wierzchołku. |
| 24 | Siatka: indeks | PASS | PASS | Dla punktów poza pierwotnymi krawędziami sumowanie prawidłowe; punkt w K ma koło bez pozostałego śladu wewnątrz P i punkt poza siatką, więc indeks 1. Poza U indeks 0. |
| 25 | Globalny Cauchy: warunki | PASS | PASS | Dla U otwartego nie wymagamy spójności; Γ=0 rozliczony w całości, U puste dopuszczalne. |
| 26 | Dixon: H | PASS | PASS | Na przekątnej lokalny wzór dla pierwszej pochodnej; poza nią różnica dwóch jąder. Oszacowanie R razy maksimum i ciągłość na zwartym produkcie, holomorficzność przekroju bez twierdzenia globalnego. |
| 27 | Dixon: A | PASS | PASS | Parametryzacja C¹ na domkniętych podprzedziałach, przedłużone pochodne ciągłe, przekroje H holomorficzne; AZ1-11 obejmuje dowolne otwarte U i skończony przedział. |
| 28 | Dixon: B i F | PASS | PASS | Jądro B holomorficzne na wspólnej dziedzinie; W otwarty dzięki lokalnej stałości, warunek 1 daje pokrycie C, zgodność A=B na przecięciu. |
| 29 | Dixon: nieskończoność | PASS | PASS | W zawiera zewnętrze pewnego koła, także dla U=C; oszacowanie B zbiega do zera, F ograniczona na pozostałym zwartym kole, Liouville daje F=0. |
| 30 | Implikacje 3→2→1 | PASS | PASS | Maksimum Re na niepustym śladzie i przesunięcie wewnątrz U dają z₀ poza śladem; f=(ζ-z₀)g. Jądro dla w poza U holomorficzne w U. |
| 31 | Pochodne i droga | PASS | PASS | Indeks stały na małym kole, kolejno współczynniki 1…k, k=0 i cykl zerowy jawnie; pojedyncza zamknięta droga jest cyklem. |
| 32 | Krzywe ciągłe | PASS | PASS | Nie przypisano im nieuprawnionej całki, przestrzeń C_{a,b} i metryka maksimum, odróżnienie metryk. |
| 33 | Porównanie dróg | PASS | PASS | Iloraz q w otwartym kole D(1,1), niezerowanie obu mianowników, różnica pochodnych logarytmicznych; ujemna półoś omija ślad. |
| 34 | Aproksymacja | PASS | PASS | Interpolacja afiniczna zachowuje końce; błąd ≤ε/2, zbieżność jednostajna, odległość od dopełnienia U dodatnia. |
| 35 | Definicja ciągła | PASS | PASS | Dwie łamane odległe o <2d/3, każda od w o >2d/3; porównanie i zgodność z definicją dla dróg. |
| 36 | Stabilność | PASS | PASS | e<d, r<(d-e)/4, obie aproksymacje dopuszczalne i e+2r<d-r; lemat o bliskich drogach. |
| 37 | Granica jednostajna | PASS | PASS | Próg N dla ustalonego w i dodatniego d, wszystkie późniejsze indeksy określone; brak twierdzenia o progu wspólnym. |
| 38 | Homotopia | PASS | PASS | Metryka produktowa, dodatnie minimum na zwartym prostokącie, lokalna stałość w s, również końce; zamkniętość każdego przekroju. |
| 39 | Całka po pętli ściągalnej | PASS | PASS | Dla każdego w poza U homotopia unika w, indeks stałej 0, globalny Cauchy; U=C osobno. |
| 40 | Logarytm i pierwiastek | PASS | PASS | U obszar, f niezerująca, n całkowite ≥2; odróżnienie od gałęzi logarytmu identyczności. |
| 41 | Kryterium logarytmu | PASS | PASS | f'/f holo; L'=f'/f; odwrotnie f exp(-P) ma zerową pochodną, jest stała niezerowa i ma logarytm liczbowy. AZ1-05 dla ciągłej funkcji na obszarze. |
| 42 | Jednoznaczność | PASS | PASS | Różnica logarytmów ma wartości w 2πiZ i jest stała z ciągłości i spójności; exp(L/n) daje pierwiastek. |
| 43 | Okresy | PASS | PASS | f∘γ kawałkami C¹ i niezerująca; reguła łańcuchowa i całka po złożeniu dają całkowity indeks. |
| 44 | Pierwiastek: wybór drogi | PASS | PASS | Dwie drogi o zgodnych końcach, różnica okresów 2πinZ, exp po podzieleniu przez n dobrze określona; dla konieczności f'/f=n g'/g. |
| 45 | Pierwiastek: regularność | PASS | PASS | Na kole pierwotna z AZ1-06 po sprawdzeniu warunku trójkątnego przez Cauchy'ego–Goursata, lokalny wzór exp, Q'=0 i Q(p)=1. |
| 46 | Sfera i jednospójność | PASS | PASS | Połowa cięciwy i topologia w C oraz ∞ zgodne z AZ1-01; AT-04 definiuje pętle, grupę podstawową i jednospójność. |
| 47 | Warunki 1–4 | PASS | PASS | Pierwotna pochodnej logarytmicznej, logarytm daje pierwiastek, iterowanie kwadratowych pierwiastków daje podzielność przez każde 2^m; globalny Cauchy i kryterium pierwotnej zamykają cykl. |
| 48 | 5→4 | PASS | PASS | Indeks rozszerzony przez 0 w ∞, lokalna stałość na spójnym dopełnieniu zawierającym ∞. |
| 49 | 4→5 | PASS | PASS | Rozdzielenie zwartego E na A,B, ∞ w B, A zwarte w C, V otwarty i V\A=U; cykl separacyjny o indeksie 1 i rozkład na drogi o indeksie 0 dają sprzeczność. |
| 50 | Jednospójność topologiczna | PASS | PASS | Afiniczna zmiana parametrów i homotopia rel końce daje zerowy indeks; odwrotność celowo pozostawiona do odwzorowania Riemanna, bez użycia wyniku późniejszego. |

## Rozliczenie
R3 50/50, S3 50/50, nowych defektów 0. Stabilizacja 2/2 na identycznym blobie jak domknięcie pierwszej. Odczytano na nowo dokładne hipotezy lokalnego wzoru Cauchy'ego, różniczkowania jądra, regularności, całki z parametrem (AZ1-08/11), Cauchy'ego–Goursata i kryterium trójkątnego (AZ1-06), pierwotnej i Newtona–Leibniza (AZ1-05), definicji pętli, grupy podstawowej i jednospójności (AT-04). Pozostałe źródła mają te same bloby, co w poprzednim udokumentowanym odczycie. Nie powtarzano historycznych E3/DG-01.

Statyka: 27 różnych etykiet, 21 dowodów, 56 kwalifikowanych wystąpień i 29 lokalnych odsyłaczy (85 łącznie). Brak brakujących celów i kolizji z 12 sprawdzonymi plikami, środowiska zbilansowane. Wszystkie bloby 12 zależności potwierdzono identyczne z poprzednim odczytem. Bez wykonawczego resolvera, pełnych archiwów, kompilacji, CI, formalnego E3/DG-01, aktywacji i zmian ITER6.

Następnie sceptyczny odbiór wszystkich 50 grup, z kontrolą zakresu przykładów, rachunków i zależności przed przygotowaniem aktywacji.
