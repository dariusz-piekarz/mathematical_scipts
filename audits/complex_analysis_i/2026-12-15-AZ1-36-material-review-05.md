# AZ1-36 — opracowanie sekcji 5

15.12.2026. Przydział: drafts/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex, gałąź az1-36-material-review-2026-12-15. Blob wejściowy 352a99af0eccb08d129fb0beab4b1d9d96c210a0, wyjściowy 6ad22ca938a6be630354cfc506fc6639b0fe5ae1, commit 82017cc687ff4f8ae74113bcd4c95a01b5fd87a5. Plan ITER6 f519a795a9fc842bb2f1c353a92d48e2c81c7aa4. Sekcje 1–4 zachowane bajtowo, tylko dopisanie sekcji 5.

## Zakres

- Wprowadzenie Div^+(U) i sumowania punktowego efektywnych dzielników; nośnik sumy jest sumą mnogościową nośników. O_*(U) zgodne z AZ1-02, dokładnie funkcje odwracalne względem mnożenia; odróżnienie od funkcji nieidentycznie zerowych.
- az1:def:zero-divisor-equivalence: relacja f~h przez mnożenie odwracalnym czynnikiem; zwrotność, symetria, przechodniość uzasadnione po definicji.
- az1:thm:zero-divisor-classification: bijekcja klas nieidentycznie zerowych funkcji holomorficznych i efektywnych dzielników, dobrze określona i różnowartościowa przez istniejący lemat o równych dzielnikach, surjektywna przez twierdzenie Weierstrassa na obszarze. Dodatkowo addytywność dzielnika iloczynu przez lokalne rozkłady, nieidentyczna zerowość iloczynu i zgodność mnożenia klas z sumą dzielników. Nie powtarzamy dowodu realizacji ani przedłużenia ilorazu.
- az1:cor:all-realizations-zero-divisor: wszystkie realizacje ustalonego m to W*O_*(U), czynnik jednoznaczny dla ustalonych W i f. Na obszarze jednospójnym można zapisać go jako exp(g); g jednoznaczny modulo stałe z 2pi i Z. Na dowolnym obszarze niezerowość nie wystarcza do logarytmu.
- Rozgraniczenie dzielników efektywnych od dzielników z ujemnymi krotnościami, do rozliczenia wraz z AZ1-37. Bez nowych samodzielnych przykładów.

## Kontrakty i statyka

AZ1-02 blob 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0: az1:def:complex-derivative, az1:thm:complex-derivative-rules (O_*(U), iloraz). AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559: az1:thm:local-zero-factorization i az1:thm:identity-principle (ten ostatni użyty w tekście, bez nowego odsyłacza). AZ1-07 0d5943891f4f73a96bde6b81d0f84c0c32684ed4: az1:thm:simply-connected-analytic-criteria i az1:thm:holomorphic-log-criterion. 5 wystąpień kwalifikowanych w sekcji 5. Zależności od własnych sekcji 3–4, bez ponawiania ich audytów.

3 nowe jednostki formalne i 2 formalne dowody (dodatkowo krótkie uzasadnienia po definicji i we wprowadzeniu). Cały szkic: 16 jednostek, 12 formalnych dowodów, 17/17 unikalnych etykiet, 28/28 lokalnych odsyłaczy bez braków, 32 wystąpienia atlasref, zgodny stos środowisk. Kontrola statyczna, nie wykonawczy resolver.

Wszystkie pięć sekcji ma szkic. Audyt naprawczy sekcji 1–4 zakończony (13 jednostek, 10 dowodów); R3/S3 sekcji 5 jeszcze otwarte. Stabilizacja 2+1, E3/DG-01, pełna kwerenda archiwalna otwarte. Bez aktywacji, kompilacji, zmian ITER6, mastera i rejestrów produkcyjnych.

Następnie AZ1-36 — audyt naprawczy R3/S3 sekcji 5: trzy jednostki, dwa dowody oraz akapity o odwracalności, sumie dzielników i relacji równoważności. Bez ponawiania sekcji 1–4.
