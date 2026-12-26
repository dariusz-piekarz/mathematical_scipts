# TS-00–27 — odbiór techniczny i rejestry (2026-12-24)

Walidowany zestaw źródeł: `5f1fb1c164744ae8270b31a15daf2709050987bf`.
Zestaw zawiera 28/28 rozdziałów TS, aktualny wpis książki
i manifest; 16/16 zmienionych plików potwierdzone odczytem.
Audyt globalny: `audits/control_theory/2026-12-24-TS-global-odbior.md`.

## Weryfikacja obejmująca komplet źródeł

- 205 sekcji, 243 dowody, 129 przykładów, 133 twierdzenia,
  32 lematy, 50 stwierdzeń, 28 wniosków, 84 definicje,
  791 etykiet, 262 całki, 19 rysunków TikZ.
- Przed finalną deltą 56/56 lokalnych blobów TS i LA
  zgodnych z bazowym drzewem. Po delcie 28/28
  TS zapisanych w katalogu, manifeście i rejestrach;
  8 zmienionych rozdziałów (01,02,03,04,05,07,21,24)
  zweryfikowano ponownie tylko w obszarze zmian.
- Parser Reader: 77 lokalnych dokumentów, bez ostrzeżeń,
  duplikatów etykiet i niejednoznacznych odsyłaczy;
  683 lokalnych i 59 zewnętrznych, 742/742 odsyłaczy TS.
- Wszystkie 21 wystąpień dawnych ref do LA przekwalifikowano
  na atlasref, z 9 zweryfikowanymi etykietami. TS nie
  wymaga pomocniczego pliku AL; nie modyfikowano AL.
- Skład lokalny (samodzielny bez AL AUX) ma 271 stron,
  28 wpisów rozdziału w TOC, brak ostrzeżeń i przepełnień.
  SHA256: `e69463fa2f0cd52858fe3f33be77e431dba0d4882e144c553507f9836df28e03`.
  Po wcześniej wykonanym przeglądzie indywidualnym
  kolejnych 28 rozdziałów dodatkowo skontrolowano
  wizualnie finalną deltę: 90 stron (1–4, 12–68,
  81–94, 217–224, 241–247). W układzie końcowym
  wszystkie rozdziały zaczynają się na właściwych
  stronach, figury mają powiązania z przykładami.

## Hostowana walidacja

- Dedykowany workflow Control theory book
  run 51605395065, job 159504126104: PASS.
  Skład wyłącznie TS, bez AL AUX; 28 rozdziałów,
  271 stron, artefakt TS-PDF 17775617279.
- Manifest TS: run 51605394942, job ts-manifest
  159504125845 PASS. Osobny job AL 159504126333
  pozostaje FAIL z powodu zastanego nieaktualnego
  manifestu AL; nie modyfikowano ani nie kompilowano AL.
- Bramka notacji i terminologii 51605394842 PASS,
  języka polskiego 51605394976 PASS, chart 51605395115
  PASS, spójność terminologii zwartości 51605394832 PASS.
- Canonical 51605394831 PASS (job 159504124905):
  rzeczywiste indeksowanie 988 dokumentów, 22744
  etykiety, 0 brakujących odsyłaczy,
  0 niejednoznacznych i 0 nierozwiązanych wystąpień.
  Audyt makr, indeks, graf i bramka nowych braków PASS.
  Artefakty 17776765713 oraz 17775289201.
  Bramka globalnego importu DG pozostawała
  poza zakresem content-only; nie utożsamiamy wyniku
  z ukończeniem 36-rozdziałowego DG.
- Router strukturalny 51605395207 początkowo FAIL
  wyłącznie dla nieprzypisanej własności dwóch
  konfiguracji CI. Nie kompilował AL ani TS.
  Lokalna reprodukcja ze skorygowanym routerem
  według rzeczywistych ścieżek daje
  scope_resolved=true, compile_books=[control_theory],
  unclassified_paths=[]; obie konfiguracje oddzielnie
  są niezależnymi wejściami kontraktu CI bez TeX.
  Korekta zakresu: `760efc99587bae8ae80b7d0ff3013944b448be0b`,
  odczyt 2/2; źródła i manifest TS niezmienione.
  Odbiór kontraktu CI: 51606132216 PASS; notacja po korekcie 51606132072 PASS.

## Rejestry

Formalizujemy wyłącznie TS: 28/28 pozycji M/E linked,
J/R/CI/PDF/S pass, O pozostaje unknown, ponieważ
nie objęto odrębnego audytu tej kategorii.
Global detail verified, example E3 accepted,
inventory verified; każdy wpis ma aktualny blob,
raport rozdziałowy oraz niniejsze świadectwo formalne.
Pozostałe książki i zastane rozbieżności ich rejestrów
pozostają bez zmian. Nie deklarujemy globalnej
akceptacji całej biblioteki ani bramki AL.
