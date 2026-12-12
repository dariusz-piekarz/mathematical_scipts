# AZ1-07 — pierwszy odczyt stabilizacyjny, z naprawą

Wejście 1e7b8280ac873ff9f33b743f4bef604995309330, wyjście 2e5856320e88a8cb35b341820b96151b3ffa91d6, źródło drafts/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex, commit 18cfeb29e90551cb36ffdc49d23667d5daeb93eb. Wszystkie 50 grup odczytano na wejściowym blobie w trzech partiach. Oceny oddzielne R3 i S3; PASS oznacza brak nowego defektu w odczytanym zakresie, NAPRAWA oznacza zmianę, nie czysty odbiór.

| Grupa | Zakres | R3 | S3 | Uzasadnienie |
|---|---|---|---|---|
| 1 | Kontekst rozdziału | PASS | PASS | Metryka C, skończone promienie, obszar i O(U), O*(U). |
| 2 | Miara i całka zespolona | PASS | PASS | Mierzalność i całkowalność obu części; oszacowanie przez obrót całki. |
| 3 | Wirtinger | PASS | PASS | Współrzędne i typy pochodnych zgodne z AZ1-02. |
| 4 | Regularny brzeg i całka | PASS | NAPRAWA | AM2-38: definicja i wzór lokalny dla form ciągłych. Uściślono regularną jednokrotną parametryzację. |
| 5 | Zespolony Green | PASS | PASS | P=u,Q=-v oraz P=v,Q=u; znak 2i poprawny. Hipotezy AM2-40 zgodne. |
| 6 | Cauchy–Pompeiu: teza | PASS | PASS | Jądro ciągłe na brzegu, z wewnątrz, maksimum pochodnej skończone. |
| 7 | Jądro osobliwe | PASS | PASS | Rozłączne pierścienie i oszacowanie geometryczne 4πr, również punkt miary zero. |
| 8 | Wycięcie koła | PASS | PASS | r<s<min odległości; pierwszy i ostatni kontakt z kołem, łuk omijający; G_r spójny i M_r domknięciem. |
| 9 | Granica i znak | PASS | PASS | Okrąg miary zero, całka po małym kole zanika, orientacja wewnętrzna ujemna. |
| 10 | Wniosek brzegowy | PASS | PASS | Regularność rzeczywista i f_bar=0; wszystkie hipotezy. |
| 11 | Indeks drogi | PASS | PASS | Dziedzina poza zwartym śladem, jądro ciągłe. |
| 12 | Całkowitość i argument | PASS | PASS | A kawałkami różniczkowalna, q stała, A(b) w 2πiZ, argumenty różnią się stałą. |
| 13 | Lokalna stałość i zanik | PASS | PASS | Jądro holomorficzne, dyskretna Z, oszacowanie i jedyna składowa nieograniczona także R=0. |
| 14 | Operacje na drogach | PASS | PASS | Odwrócenie, niemalejąca surjekcja, wspólny punkt, okrąg i droga stała. |
| 15 | Łańcuch i ślad | PASS | NAPRAWA | Wspólny zbiór generatorów dróg z wartościami w C; jawne utożsamienie przez przedłużenie zerem i ograniczenie. |
| 16 | Brzeg i cykl | PASS | PASS | Współczynniki punktowe i addytywność, pętle i zerowy brzeg. |
| 17 | Całka po łańcuchu | PASS | PASS | Jednoznaczność zredukowanego zapisu, wspólne ślady, LΓ skończone. |
| 18 | Odwrócenie i składanie | PASS | PASS | Zachowanie całek i brzegu nie jest równością w grupie wolnej. |
| 19 | Rozkład grafowy | PASS | PASS | Kopie jako krawędzie, bilans stopni, pierwszy powtórzony wierzchołek, skończona iteracja. |
| 20 | Indeks cyklu | PASS | PASS | Rozkład niezależny od funkcji, całkowitość, wspólna dziedzina przy dodawaniu. |
| 21 | Indeks kwadratu | PASS | PASS | Orientacja dodatnia i argument od -π/4 do 7π/4, spójność obu części dopełnienia. |
| 22 | Separacja: wybór kwadratów | PASS | PASS | K pusty, U=C, dodatnia odległość i średnica; rodzina skończona. |
| 23 | Separacja: krawędzie | PASS | PASS | Przeciwnie zorientowane parametryzacje, bilans brzegu, wszystkie kwadraty zawierające punkt K. |
| 24 | Separacja: wartości indeksu | PASS | PASS | Sumowanie tylko poza pierwotnym śladem, lokalna stałość po usunięciu krawędzi. |
| 25 | Globalny Cauchy: teza | PASS | PASS | Dowolny otwarty U, przypadki zerowe i pusty U, trzy warunki. |
| 26 | Dixon: iloraz różnicowy | PASS | PASS | Lokalny wzór dla f i f', oszacowanie R razy maksimum, holomorficzność przekrojów. |
| 27 | Dixon: funkcja A | PASS | PASS | Przedłużenia pochodnych na podprzedziałach; dokładne hipotezy AZ1-11. |
| 28 | Dixon: B i sklejanie | PASS | PASS | Wspólna dziedzina, W otwarty, U∪W=C, A=B na przecięciu. |
| 29 | Dixon: Liouville | PASS | PASS | Zanik na zewnątrz koła, także U=C, maksimum i ograniczoność. |
| 30 | Dalsze implikacje | PASS | PASS | Maksymalna część rzeczywista gwarantuje z₀ poza śladem; mnożenie i jądro. |
| 31 | Pochodne i pojedyncza droga | PASS | PASS | Stały indeks lokalnie, czynniki 1…k, k=0, pusty cykl. |
| 32 | Kontekst krzywych | PASS | NAPRAWA | Metryka jednostajna z jawną przestrzenią i skrótem d_C zgodnie z konwencją użytkownika. |
| 33 | Porównanie dróg | PASS | PASS | Iloraz w D(1,1), niezerowanie i wspólny podział, różnica okresów. |
| 34 | Aproksymacja | PASS | PASS | Podział o małej średnicy, interpolacja, zachowanie końców i dodatnia odległość. |
| 35 | Definicja indeksu ciągłego | PASS | NAPRAWA | Nierówności poprawne; zmieniono jedynie zapis metryki. |
| 36 | Stabilność | PASS | NAPRAWA | r<(d-e)/4 i trzy ścisłe nierówności; zmieniono zapis metryki. |
| 37 | Granica jednostajna | PASS | NAPRAWA | Próg zależny od w; zmieniono zapis metryki. |
| 38 | Homotopia | PASS | NAPRAWA | Dodatnie minimum i jednostajna ciągłość; jawna przestrzeń parametrów P i d_P. |
| 39 | Całka po drodze homotopijnej do stałej | PASS | PASS | Każdy w poza U unikany, indeks stałej 0, globalny Cauchy. |
| 40 | Definicje logarytmu i pierwiastka | PASS | PASS | U obszar, f niezerująca, n≥2. |
| 41 | Kryterium logarytmu | PASS | PASS | f'/f holo, q'=0, normalizacja exp i równoważność okresów. |
| 42 | Jednoznaczność i pierwiastki z logarytmu | PASS | PASS | Dyskretne okresy, spójność, e^(L/n). |
| 43 | Okresy logarytmiczne | PASS | PASS | Złożenie kawałkami C¹, reguła łańcuchowa i całkowity indeks. |
| 44 | Kryterium pierwiastka: konstrukcja | PASS | NAPRAWA | Okresy 2πinZ, dobra określoność; korekta sformułowania redakcyjnego. |
| 45 | Pierwiastek: holomorficzność | PASS | PASS | Cauchy–Goursat i kryterium pierwotnej, Q'=0, normalizacja p. |
| 46 | Sfera i jednospójność | PASS | PASS | Metryka zgodna z AZ1-01, zwartość i baza w nieskończoności; definicja AT. |
| 47 | Równoważność 1–4 | PASS | PASS | Pierwiastki iterowane dla każdego m, podzielność przez 2^m, kryterium pierwotnej. |
| 48 | 5→4 | PASS | PASS | Indeks z wartością 0 w ∞, lokalna stałość na spójnym dopełnieniu. |
| 49 | 4→5 | PASS | PASS | Rozkład zwartego dopełnienia, A zwarte w C, V otwarty, cykl separacyjny. |
| 50 | Jednospójność topologiczna | PASS | PASS | Afiniczna zmiana parametrów i homotopia do stałej. Odwrotność odroczona do twierdzenia Riemanna. |

## Wynik
R3: 50/50 bez nowego defektu matematycznego. S3/redakcja: 42/50 bez zmiany, 8 grup dotkniętych korektą (4, 15, 32, 35, 36, 37, 38, 44). 12 lokalnych zastąpień, w tym 6 wystąpień zapisu metryki. Formalny etap pierwszej czystej stabilizacji całego rozdziału pozostaje otwarty; 42 grupy bez zmian mają dowód odczytu na wejściowym blobie, nie nadajemy jeszcze całemu nowemu blobowi statusu PASS. Następny odczyt obejmuje 8 zmienionych grup oraz styki zależności definicji łańcuchów i całek brzegowych (5,8,16–20,22–24,49), bez ponownego pełnego audytu niezmienionych rachunków.

Uściślono użycie AM2-38 (blob 9294eb78afe97338994874919da06fb23887e21f, definicja ma2:def:integral-top-form i twierdzenie ma2:thm:integral-top-form-chart); jawna identyfikacja łańcuchów przy zawieraniu zbiorów; metryki indeksowane przestrzenią oraz jedna korekta stylistyczna. Wniosek o regularnych parametryzacjach brzegu ma standardową hipotezę jednokrotności. Żadna główna teza nie uległa zmianie. Odczytano m.in. dokładny Green (AM2-40), Wirtinger (AZ1-02), całki i okrąg (AZ1-05), topologię sfery (AZ1-01), a także hipotezy jądra, całki z parametrem, kryterium pierwotnej i AT z wcześniejszych odczytów przypisanych do niezmienionych blobów.

Statyka po korekcie: 27 różnych etykiet, 21 dowodów, 56 kwalifikowanych wystąpień odsyłaczy i 29 lokalnych (85 łącznie). Cele istnieją w 12 sprawdzonych plikach (9 aktywnych AZ I, AM2-38/40, AT-04); brak kolizji z nimi; środowiska zbilansowane. Bez wykonawczego resolvera, pełnego skanu archiwów, kompilacji, CI, formalnych E3/DG-01, aktywacji i zmian ITER6.

Następnie czysty odczyt lokalny zmian i styków na blobie 2e5856320e88a8cb35b341820b96151b3ffa91d6; dopiero po jego powodzeniu rozliczyć pierwszą stabilizację. Zachować udokumentowane odczyty niezależnych jednostek.
