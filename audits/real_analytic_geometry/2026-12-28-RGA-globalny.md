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
