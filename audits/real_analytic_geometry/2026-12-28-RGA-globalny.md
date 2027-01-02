# RGA-01–30 — globalny odbiór spójności, przed produkcją

Zakres zatwierdzony: 30 rozdziałów, rzeczywiste zbiory i przestrzenie analityczne, teoria tame geometry, nie klasyczna geometria współrzędnościowa. Podstawa źródłowa `fd0f9a38448dc59e1d2fb18f8f40203261839cb4`.

## Rozliczenie zakresu i zależności
- 01–07: rzeczywiste rozmaitości, algebra kiełków, Weierstrass, przestrzenie i zbiory, rzeczywisty Nullstellensatz, wymiar, kompleksyfikacja, koherencja. AM2/AP/DG/AZ1 jako jawne wcześniejsze zależności, nie duplikaty.
- 08–14: zbiory semialgebraiczne, Nash, semianalityczne, subanalityczne, dopełnienie Gabrielova, stożki i wybór krzywej; rozdzielone algebraiczność i analityczność, kontrola lokalnej właściwości, wymiaru i projekcji.
- 15–20: stratyfikacje, warunki Whitneya i Thoma, izotopia, stożek, triangulacja i trywialność Hardta; zachowane hipotezy lokalnej właściwości oraz skończoności.
- 21–26: rozdmuchania, rozwiązanie osobliwości, principalizacja, uniformizacja/rektylinearyzacja, nierówności Łojasiewicza i gradientowe. Jawnie odróżniono całkowite/ścisłe transformaty, redukcję i principalizację, lokalne i globalne zakresy.
- 27–30: globalna subanalityczność i R_an, rozkłady komórkowe, wewnętrzna i zewnętrzna geometria metryczna, funkcje łukowo-analityczne. Nie utożsamiono wewnętrznej metryki długości z definiowalną metryką pancake.
- 480 formalnych jednostek, 290 dowodów, 99 przykładów, 633 etykiety, 477 odsyłaczy rozstrzygniętych bez arbitralnych aliasów (400 w tomie, 77 poza nim); 34 dokładnych właścicieli zewnętrznych. Brak odsyłaczy formalnych do późniejszego rozdziału, a więc brak międzyrozdziałowego cyklu w tym grafie. Etykiety zachowane przy aktywacji.
- Macierz jednostek i odsyłaczy z zakresami wierszy, blobami oraz ścieżkami lokalnych raportów: `2026-12-28-RGA-globalny-zakres.json`. To indeks dowodów audytowych, nie automatyczny dowód poprawności. Właściwe odczyty matematyczne, sceptyczne i językowe udokumentowano w 30 raportach rozdziałowych i DK-01. Głębokie twierdzenia zewnętrzne opisano w rozdziałach z dokładnymi źródłami; nie przypisano im fikcyjnych dowodów.

## Punktowe poprawki składu
W globalnym odczycie wykryto 7 brakujących ukośników: RGA04 w.517, RGA09 w.626, RGA12 w.1311/1908/1954, RGA13 w.48, RGA16 w.318. W każdym miejscu jedyna zmiana to `qquad` → `\qquad`; zachowano równania, relacje, zakres i etykiety.
- RGA04: d746f470578c17c64fb2311d2a28efa91ad98105 → ccba751c862dd7d41cb9ffcc810da9ea5683f667
- RGA09: d28015e36fdc2027e2492c233f074b4f86c691cb → 8ff0a6516037e5e6284165536ed52851b6b3ab17
- RGA12: 954e89ef0ac314ecfe422277af2b8f787d154acc → 1b23b54a4929ce2d37e3939bb655475af5db42b5
- RGA13: f89167cc5b60fb57c71fa70a5689414cd14d1248 → 971faca606b44438a5ec304fc424021368f0ca2b
- RGA16: d8563ce3ff83c51fe761648c4a96b2d31e0569f1 → 10d939c01c6dd6756fd7f195a38312e5d4f80916
Weryfikacja punktowa zmienionych wzorów, bez ponawiania poprzednich matematycznych audytów. Pozostałe 25 źródeł identyczne. Kopie szkiców zachowane do końca technicznego odbioru.

## Gotowość do produkcji
Lokalny resolver, 3 testy integracji Reader/generator i test kompletności 30 rozdziałów PASS. 130 preambuł zgodne z globalnym stylem listings. Produkcyjny CI, manifest i odbiór PDF wymagają jeszcze potwierdzenia po aktywacji. Nie nadano centralnego PASS.

## Uzupełniająca kontrola terminologii po aktywacji
Bramka check_math_standards wskazała 20 kontekstów w 13 rozdziałach. Wszystkie odczytano pojedynczo. Kanoniczne odwzorowania podzbiorów, pierścieni, pól i par nazwano inkluzjami; dwa rzeczywiste zanurzenia analityczne nazwano zanurzeniami; w dwóch zwykłych kontekstach użyto uwzględnienia. Nie zmieniono twierdzeń ani działań, tylko słowa w wskazanych wierszach.

- 01: `c7cfe76d1afc09b175c8244d65e0f553065e7dfa` → `717bf02c9676d2935ba629a9e2126a6a6d399a76`; w. 385: Jej włączenie $i:S\to M$ jest analitycznym zanurzeniem, → Jej naturalna inkluzja $i:S\to M$ jest analitycznym zanurzeniem,; w. 404: W reprezentacjach włączenie $i$ ma postać → W reprezentacjach inkluzja $i$ ma postać
- 03: `e22cd6d8c155d620a9f82411c417a09e2117bff0` → `3d34364854b136d51e14c4b6a1775197a2e2d49a`; w. 327: Jeżeli $i:X\hookrightarrow U$ jest włączeniem, a → Jeżeli $i:X\hookrightarrow U$ jest inkluzją, a
- 05: `7cfb6a3bb41f3fbb4bf96d87f84eea62a9841dfc` → `a810f752faccdad995973f6c322d82332c2d4696`; w. 166: włączenie $C\hookrightarrow B$ zachowujące jedynkę, → inkluzję $C\hookrightarrow B$ zachowujące jedynkę,; w. 213: współrzędnych w pierwszych $n-1$ zmiennych włączenie → współrzędnych w pierwszych $n-1$ zmiennych inkluzję; w. 237: Skończone modułowo włączenie jest całkowite → Inkluzja skończona modułowo jest całkowite; w. 284: mamy ustalone skończone włączenie → mamy ustaloną skończoną inkluzję
- 06: `210a4a90f425c8786134dd7601e8fdc4d68d732d` → `876c75c33edbb5bc7d79d35dfcb985d649bf63f7`; w. 539: (z oczywistym włączeniem współczynników) jest → (z naturalną inkluzją współczynników) jest; w. 545: i różnowartościowości włączenia $C_0\to K_0$. Jest zatem → i różnowartościowości inkluzji $C_0\to K_0$. Jest zatem
- 07: `c1b45f4bea5e2419b4a6940f99a98928b4d25936` → `1d9de48f207309e5a85aa73526fbcd10c5f0da59`; w. 476: snopa przez włączenie $X\hookrightarrow U$, → snopa przez inkluzję $X\hookrightarrow U$,
- 11: `0c0b348b93911ba6b21a839b4a765976d21518f6` → `872c05e4d6932fff8dbb0a90365ef1b68f3fbabe`; w. 557: w $S$ (a przez włączenie → w $S$ (a przez inkluzję
- 12: `1b23b54a4929ce2d37e3939bb655475af5db42b5` → `96283af117a2b6db6025ac7cce60f7f6ff313631`; w. 528: (jej włączenie ma → (jej inkluzja ma
- 14: `c1fb470e2025c6ee21a2c56416850707ddf9b182` → `dc71031730dec0997838ce2f4dee45f15b834e22`; w. 563: naturalne włączenia → naturalne inkluzje
- 19: `87444a732d542a737a11f7e1a03816a7e80a2f3d` → `13f71e861c4761bb36b145fc00d88d7f9811475e`; w. 807: indukowane przez włączenia par. → indukowane przez inkluzje par.
- 20: `fec18a3aef5973c29e64f1bc8ae3b8e6accc4a5a` → `32872d4c42259a509b4d400cbb70456b0a5e26eb`; w. 522: (z włączeniem samego $A$ → (z uwzględnieniem samego $A$
- 24: `506f2db1d96d51dee3454fd0713510d569682f3f` → `71be83f37f58abcf3010cfe0d76898e8aca376c7`; w. 124: jak w poprzednim lemacie, włączając osobną zmienną → jak w poprzednim lemacie, uwzględniając osobną zmienną
- 27: `9ec2c941de51fbae7f6541f33ce593d7217915aa` → `8d094faf6de97a5655a76855424498913929b5d4`; w. 161: analityczne włożenie afinicznej mapy → analityczne zanurzenie dane wzorem
- 30: `ae8713d94509f9844389f62c26a6f16d43f6923a` → `9ebdeb84398ee6363be948f12cad297eae87bcb1`; w. 147: wykresu $f$ przez analityczne włożenie → wykresu $f$ przez analityczne zanurzenie; w. 388: następuje włączenie do tej rozmaitości. → następuje inkluzja do tej rozmaitości.; w. 581: Otwarte włączenia także są lokalnymi → Inkluzje otwartych podzbiorów także są lokalnymi

Ponowny resolver lokalny, 477/477; wszystkie 20 kontekstów skorygowane, brak nowych w bramce terminologicznej. Odbiór produkcyjny dotyczy nowych blobów.

## Kontrola rzeczywistego składu
Artefakt RGA-PDF 18066606665 (run 52333822300, commit 8c2467351e7f0386fc225cdb3eee68f2c5b4ce40), 236 stron, SHA-256 PDF 19c5f11755be9f14bf1b7f1796621b877290876b18fb4312b3bea47e22b7f6a2, ZIP 3bddb2ca5af48c806df561ab30e4109fe3122dd257874abcce5c9741c9e0aa23. 453 hiperłącza, 0 błędnych celów, brak ?? i gołych qquad. Ręczna kontrola logu ujawniła jeden Overfull hbox 9.53722pt (RGA05 wiersze 494–509). Nie przyjęto tego PDF jako finalnego. Zachowano sens oszacowania rzędu różniczki, skrócono równoważne sformułowanie zakresu całkowitego od 0 do min(k,d). Blob a810f752faccdad995973f6c322d82332c2d4696 → dddc91e03f337e191401b27aec816ef55f0c86ff (dokładny blob podano w macierzy). Naprawiono również wyrażenie regularne bramki logu, tak by rozpoznawało rzeczywiste `Overfull \hbox`, `Overfull \vbox` i brakujące znaki. Odbiór dopiero z kolejnego PDF.
