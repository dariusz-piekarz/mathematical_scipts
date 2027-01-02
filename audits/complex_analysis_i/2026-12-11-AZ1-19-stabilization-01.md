# AZ1-19 — pierwsza stabilizacja

11.12.2026. Pełny odczyt 933 wierszy szkicu drafts/pl/complex_analysis_i/19-funkcje-harmoniczne.tex na cc0197a55867656ff481c8af1650b8f80c27ab89, blob e64f9d0384b4c5d2e0fa493a7ce65878dfd1c5e5. Odczyt po obu audytach naprawczych; nie zmieniono źródła. R3 i S3 oceniono osobno, z kontrolą argumentacji.

| Wiersze | Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|---|
| 1–44 | Konwencje | PASS | PASS | Izometria C–R², dysk, obszar, klasy C^k i O(U), zakres kontekstu. |
| 46–61 | Harmoniczność | PASS | PASS | Rzeczywista C², laplasjan jako funkcja, warunek punktowy, również U pusty. |
| 63–78 | Zespolony laplasjan i H(U) | PASS | PASS | Składowy operator, kombinacje rzeczywiste, zero. |
| 80–118 | Wirtinger | PASS | PASS | Oba znaki mieszane zgodne z zadeklarowaną kolejnością; Schwarz przy C². |
| 120–150 | Składowe holomorficznej | PASS | PASS | Cauchy daje F',F'' holomorficzne; cztery drugie pochodne, CR i Delta F=0. |
| 152–174 | Pochodna harmonicznej | PASS | PASS | h klasy C¹, h_bar z=Delta u/2; obie implikacje. |
| 176–233 | Laplasjan złożenia | PASS | PASS | Reguła drugiej pochodnej, u_st=u_ts, ortogonalne rzędy Jacobiego i ich norma; bez dzielenia przez f'. |
| 235–254 | Operator składania | PASS | PASS | Otwarte U,V, T_f zdefiniowany, R-liniowość i obie tożsamości odwrotności. |
| 259–267 | Sprzężenie | PASS | PASS | Wspólna dziedzina, rzeczywiste u,v i holomorficzne u+iv. |
| 269–287 | CR i globalne sprzężenie | PASS | PASS | C¹ zapewnia rzeczywistą różniczkowalność, PDE-03 dla jednospójnego obszaru, stała rzeczywista. |
| 289–329 | Lokalna reprezentacja | PASS | PASS | Homotopia z punktem bazowym, ograniczenie harmoniczne, normalizacja i jednoznaczność. |
| 331–364 | Logarytm modułu | PASS | PASS | Bez zer, dysk jednospójny, lokalny logarytm, rzeczywista część, lokalność C² i Delta. |
| 366–422 | Kryterium pierwotnej | PASS | PASS | F'=h, w drugą stronę p_x=u_x, p_y=u_y; lokalna stałość przez MVT, spójność i korekta c. |
| 424–487 | Charakterystyka jednospójności | PASS | PASS | PDE-03 dla 1=>2, 2<=>3; H=f exp(-G) ma moduł 1, maksimum na obszarze, logarytm przez exp, AZ1-07 i AZ1-28; także C. |
| 489–498 | Przeszkoda globalna | PASS | PASS | Negacja twierdzenia, lokalne sprzężenie niezależne od globalnego. |
| 503–589 | Regularność i rozwinięcie | PASS | PASS | PDE-03, przypadek pusty, dodatnia odległość zwartego dysku, radialny punkt w, normalizacja F, Taylor, jednoznaczność drugiego ciągu. |
| 591–610 | Rozwinięcie trygonometryczne | PASS | PASS | n całkowity dodatni, A_n i B_n, znak B_n, granica części rzeczywistych, rho=0. |
| 612–665 | Średnie | PASS | PASS | n=2, 2pi r i pi r², parametryzacja, całkowalność, drugi dowód średniej okręgowej przez Cauchy'ego. |
| 667–777 | Charakterystyka średnich | PASS | PASS | Ciągłość bez C², wszystkie promienie, większy dysk, M ciągła, przedłużenie przez zero i Fubini, pochodna całki przy r>0; dowolność r0. |
| 779–795 | Wersja C² | PASS | PASS | Każdy środek, wszystkie dostatecznie małe promienie; wybrana jedna średnia, nie pojedynczy promień. |
| 800–820 | Mocna zasada | PASS | PASS | Jawne ekstremum lokalne i hipotezy PDE-03, bez ograniczoności. |
| 822–863 | Ekstrema brzegowe | PASS | PASS | Niepusty zwarty brzeg ograniczonego obszaru, przypadek stały, ścisłość dla niestałej. |
| 865–924 | Dirichlet | PASS | PASS | h rzeczywista harmoniczna, porównanie przez ekstrema, obie nierówności normy supremum, jednoznaczność. |
| 926–933 | Uwaga o istnieniu | PASS | PASS | Nie myli jednoznaczności z istnieniem, warunek przy nieskończoności odroczony. |

14/14 dowodów, wszystkie jednostki teoretyczne i tekst ciągły. Brak nowych defektów R3/S3, brak zmian TeX. Sprawdzono rzeczywiste etykiety wszystkich 25 celów w 13 rozdziałach; każdy występuje dokładnie raz w przypisanym pliku. 30/30 wystąpień kwalifikowanych, 17/17 lokalnych, 21 unikatowych etykiet, środowiska zbilansowane. Zależności i hipotezy zgodne z raportami naprawczymi: AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85, AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0, AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2, AZ1-05 6222a5802e34522ed653c221130382be4ec78243, AZ1-07 0d5943891f4f73a96bde6b81d0f84c0c32684ed4, AZ1-08 364977f823fb630b0b4527625b960e003c1d8ba8, AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559, AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c, AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271, PDE-03 2312e3e42efd784285c58712f17341ed886f5893, AM2-17 5507706c575403165fc160a952ad7afb9d95403a, AM2-30 41c3fdc8c4243461c7390879b9b590f94d4c3e2c, AM1-30 7e8832a7597bcdcaaddbc15163292db7c4708b11. Zgodność z ITER6 dla zależności zewnętrznych rozliczona w poprzednim raporcie (nie wykonywano ponownego odczytu całej gałęzi). 

Stabilizacja 1/2 zakończona czystym odczytem. Brak przykładów formalnych; bez aktywacji, formalnego DK-01/DG-01/E3, CI/PDF szkicu, centralnych zmian i globalnego resolvera. Pełne archiwa nadal otwarte. Następnie drugi odrębny odczyt całego AZ1-19.
