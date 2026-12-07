# Plan dalszych rozdziałów — algebra liniowa

**Obowiązująca procedura i aktualność:** [AGENTS.md](../../AGENTS.md) określa aktualne zasady audytów, stabilizacji, integracji i CI/PDF. Dawne instrukcje proceduralne oraz datowane statusy poniżej są zapisem historycznym; nie ustanawiają dodatkowych bramek ani nie zastępują aktualnych rejestrów [E3](../../catalog/example_detail_audit.json) i [DG-01](../../catalog/global_detail_audit.json). Aktualną numerację i aktywne źródła należy ustalać z katalogu książek. Zachować szczególne zatwierdzone wymagania tematyczne i techniczne, o ile nie kolidują z nowszymi decyzjami.


Stan na 21 listopada 2026. Książka `books/pl/linear_algebra.tex`: rozdziały **01–27 stabilne**. Dla LA-25 kompletny przebieg GitHub Actions [44949428707](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/44949428707) zakończył się sukcesem, a samodzielny PDF ma 15 zweryfikowanych stron.

## Plan kolejnych rozdziałów

| Nr roboczy | Temat | Pochodzenie i zależności | Status |
|---|---|---|---|
| 25 | Sterowalność, obserwowalność, stabilizowalność, wykrywalność; kryteria Kalmana i PBH, rozkład Kalmana | Kontynuacja LA-24; nowy rozdział z pełnymi dowodami, testami i PDF | Stabilny po 7 audytach |
| 26 | Uogólnione twierdzenia CARE/DARE dla układów z niestabilną otwartą pętlą | Wykorzystuje LA-24 i LA-25; obejmuje półokreślony koszt i rozwiązania stabilizujące | Stabilny po 3 audytach |
| 27 | Gramiany obserwowalności, realizacje minimalne, macierze Hankela, redukcja układów | Kontynuacja LA-25; nowe dowody, bez powielania kryteriów Kalmana | Stabilny po 8 audytach |
| 28 | Układy liniowe z wymuszeniem, funkcje przejścia i realizacje | Po LA-25/27; można wydzielić do teorii sterowania | Opcjonalny |
| 29 | Grassmanniany | **Przenieść i zaadaptować istniejący materiał DG-04**, bez ponownego opracowywania od zera | Zatwierdzony do planu |
| 30 | Algebry Clifforda | **Przenieść i zaadaptować istniejący materiał DG-04**, z powiązaniem z LA-09 i LA-11 | Zatwierdzony do planu |
| 31 | **Grupy Pin i Spin, spinory oraz struktury spinowe** | **Przenieść i zaadaptować z DG-04** sekcje o odbiciach, grupach Pin/Spin, modułach Clifforda, spinorach i wiązkach spinorowych; powiązać z LA-30 | **Zatwierdzony do planu** |
| 32 | **Twistory i podstawy geometrii twistorowej** | **Nowy materiał, nieobecny w DG-04**; opracować od podstaw po LA-29–31, bez kopiowania z DG | **Zatwierdzony do planu** |

Numery 27–32 są **robocze** i mogą zostać przestawione przy końcowym porządkowaniu książki, bez zmiany numerów stabilnych rozdziałów 01–27.

## Materiał źródłowy z geometrii różniczkowej

**Kanoniczny plik:** `chapters/pl/differential_geometry_and_topology/04-grassmanniany-algebra-clifforda-i-spinory.tex`.

- **Grassmanniany:** sekcje `sec:grass-atlas`, `sec:grass-styczna`, `sec:grass-plucker`; konstrukcja map wykresowych, model rzutów, przestrzeń styczna `Hom(L,V/L)`, wiązka tautologiczna, współrzędne Plückera, odwzorowanie Gaussa i przykłady. Zachować lokalne rysunki TikZ, także `fig:grass-wykres`.
- **Algebry Clifforda:** sekcja `sec:clifford`; `def:clifford`, `thm:cliff-relacje`, `thm:cliff-baza`, `prop:cliff-wedge`; konstrukcja z algebry tensorowej, iloczyn Clifforda i jego relacja do algebry zewnętrznej. Zachować przykłady i `fig:cliff-iloczyn`.
- **Grupy Pin i Spin oraz spinory — LA-31:** użytkownik zatwierdził ich pełne przeniesienie i adaptację z DG-04. Obowiązkowe sekcje źródłowe: `sec:spin-grupa` (odbicia, grupy Pin i Spin, nakrycie), `sec:spinory` (moduły algebry Clifforda i reprezentacje spinorowe) i `sec:struktura-spinowa` (struktury spinowe, wiązki spinorów i przykłady). Zachować **wszystkie istotne dowody, kontrprzykłady i rysunki**, w tym `fig:spin-dwukrotne`, `fig:spin-bloch` i `fig:spin-torus-signs`. Materiał rozmaitościowy traktować jako wyraźnie oznaczony fragment geometryczny z niezbędnymi definicjami; nie zmieniać treści źródłowej DG-04.

## Zasady przeniesienia DG → LA

1. Zachować **sumę całej niepowtarzalnej treści** przenoszonych fragmentów: sformułowania, istotne dowody, przykłady, kontrprzykłady, rysunki TikZ. Nie zastępować gotowego tekstu skróconym streszczeniem.
2. Dostosować wprowadzenie, definicje i odsyłacze do algebry liniowej; w szczególności sprawdzić zależności z `chapters/pl/differential_geometry_and_topology/03-algebra-tensorowa-i-zewnetrzna.tex` oraz wcześniejszych rozdziałów LA o algebrze tensorowej, zewnętrznej, iloczynach skalarnych i formach kwadratowych. Zagadnienia rozmaitościowe wymagają lokalnego przypomnienia niezbędnych pojęć lub poprawnego odsyłacza międzytomowego — nie tworzyć pustych etykiet.
3. Zachować stabilne etykiety źródłowe w DG-04. Dla nowych plików LA utworzyć unikatowe etykiety z prefiksami `lin29-`, `lin30-` i `lin31-` i odpowiednio przepisać lokalne odsyłacze; zapisać mapę pochodzenia etykiet.
4. W plikach LA nie importować bezpośrednio całego DG-04: rozdzielić sekcje na LA-29, LA-30 i LA-31. Zapobiec kolizjom etykiet, wielokrotnemu `\chapter` i brakującym makrom.
5. Każdy nowy rozdział oddzielnie audytować matematycznie, redakcyjnie, terminologicznie i typograficznie, wykonywać regresje CI, sprawdzać odsyłacze i **eksportować samodzielny PDF**. Stabilizować dopiero po dwóch kolejnych czystych audytach i zielonym CI.
6. W języku polskim „chart” → „mapa”, „mapping” → „odwzorowanie”, „sequence” → „ciąg”; bez nieuzasadnionych skrótów dowodów. Rysunki i podpisy podlegają tej samej kontroli.

## Zakres osobnych skryptów

Blok sterowania (25–28) można docelowo wydzielić do osobnego skryptu o teorii sterowania. Grassmanniany, algebry Clifforda, grupy Pin/Spin i spinory pozostają **również w planie algebry liniowej**, ze wskazaną kanoniczną zawartością DG-04 jako materiałem źródłowym. Twistory będą **nowym rozdziałem LA-32**, a nie automatycznym importem z geometrii różniczkowej.

## Nowy rozdział LA-32: twistory (materiał do opracowania)

**To nie jest część DG-04; wymaga osobnego, oryginalnego opracowania i audytu.** Przed rozpoczęciem odróżnić konwencje euklidesowe, lorentzowskie i zespolone; nie utożsamiać bez uzasadnienia rzeczywistych struktur w różnych sygnaturach.

1. **Przygotowanie algebraiczne:** przestrzeń spinorowa wymiaru 2 nad \(\mathbb C\), indeksy spinorowe i formy antysymetryczne; związek \(\mathbb C^4\) z tensorowym modelem spinorowym, konforemna grupa i odpowiednia rzeczywista forma po sprecyzowaniu sygnatury.
2. **Przestrzeń twistorowa:** \(\mathbb T\cong\mathbb C^4\), jej przestrzeń projektywna \(\mathbb{PT}\cong\mathbb{CP}^3\), geometryczne znaczenie punktów i prostych, incydencja \(\omega^A= i x^{AA'}\pi_{A'}\) z jawnymi konwencjami dla czynnika \(i\).
3. **Relacja z grassmannianami:** linie w \(\mathbb{CP}^3\), \(\mathrm{Gr}(2,4)\), współrzędne Plückera, kwadryka Kleina i korespondencja incydencji w ujęciu zespolonym; dokładny zakres, kiedy istnieje odpowiednia interpretacja rzeczywista.
4. **Geometria i przykłady:** fibracja twistorowa \(\mathbb{CP}^3\to S^4\) w wersji euklidesowej, geometria konforemna, prostota i ograniczenia modelu; ewentualne dalsze zastosowania do równań pola jako odrębna propozycja, nie automatyczne rozszerzenie.
5. **Standard dowodów:** precyzyjne założenia, pełne kroki rachunków, ilustracje incydencji i diagramy, kilka przykładów oraz kontrprzykładów. Najpierw zweryfikować zgodność terminologii i odsyłaczy do LA-29–31; jak dla pozostałych rozdziałów dwa kolejne czyste audyty i zielony CI z osobnym PDF.


## Aktywna kampania E3 i DG-01 — 06.12.2026

Zakres: 25 aktywnych rozdziałów według catalog/books.json. Przydział bieżącej sesji: AL-21–25 (audyt istniejącej treści, bez rozbudowy zakresu); odbiór formalny AL-17–20 pozostaje otwarty. AL-13–16 zakończone; przydział zwolniony. AL-09–12 zakończone; przydział zwolniony. AL-05–08 zakończone; przydział zwolniony. AL-01–04 zakończone; przydział zwolniony. AL-01: merytoryczne 2+1, CI/PDF i formalne E3/DG-01 zakończone. [Raport](../../audits/linear_algebra/2026-12-06-AL-01-skeptical-repair.md). AL-02: merytoryczne 2+1, CI/PDF i formalne E3/DG-01 zakończone. AL-03: merytoryczne 2+1, CI/PDF i formalne E3/DG-01 zakończone. AL-04: merytoryczne 2+1, CI/PDF i formalne E3/DG-01 zakończone. AL-01–04: E3/DG-01 4/25, właściwy CI 47674683452 i PDF (strony fizyczne 5–53) PASS; globalne usterki poza AL odnotowane osobno. [Odbiór techniczny](../../audits/linear_algebra/2026-12-06-AL-01-04-technical-acceptance.md). [Raport](../../audits/linear_algebra/2026-12-06-AL-01-04-mathematical-closure.md). [Raport](../../audits/linear_algebra/2026-12-06-AL-01-local-stabilization-02-AL-03-skeptical-AL-04-stabilization.md). [Raport](../../audits/linear_algebra/2026-12-06-AL-01-local-stabilization-01-AL-02-skeptical-AL-03-stabilization-02-AL-04-repair.md). [Raport](../../audits/linear_algebra/2026-12-06-AL-02-stabilization-02-AL-03-stabilization-01-AL-04-repair.md). [Bieżący raport](../../audits/linear_algebra/2026-12-06-AL-02-stabilization-01-AL-03-repair.md). [Bieżąca stabilizacja](../../audits/linear_algebra/2026-12-06-AL-01-stabilization-02.md). [Raport AL-02](../../audits/linear_algebra/2026-12-06-AL-02-cardinal-and-quotient-repair.md). [Stabilizacja](../../audits/linear_algebra/2026-12-06-AL-01-stabilization-01.md). [Bieżący raport](../../audits/linear_algebra/2026-12-06-AL-02-04-example-and-notation-repair.md). Formalne statusy wyłącznie w rejestrach. [Raport](../../audits/linear_algebra/2026-12-06-AL-01-repair-continuation.md).

AL-05: merytoryczny odbiór 2+1 PASS; CI/PDF i formalne E3/DG-01 otwarte. AL-06: merytoryczny odbiór 2+1 PASS; CI/PDF i formalne E3/DG-01 otwarte. AL-07–08: merytoryczny odbiór 2+1 PASS dotkniętych zakresów; wcześniejsze dowody pokrycia zachowane. AL-05–08 zamknięte merytorycznie. Następnie aktualizacja manifestu AL, właściwy CI, odbiór PDF i formalne E3/DG-01 dla AL-05–08. [Raport](../../audits/linear_algebra/2026-12-06-AL-05-08-mathematical-closure.md). [Raport](../../audits/linear_algebra/2026-12-06-AL-06-skeptical-AL-07-08-local-stabilization-02.md). [Raport](../../audits/linear_algebra/2026-12-06-AL-05-skeptical-AL-06-stabilization-02-AL-07-08-local-stabilization-01.md). [Raport](../../audits/linear_algebra/2026-12-06-AL-05-stabilization-02-AL-06-stabilization-01-AL-07-08-local-repair.md). [Raport](../../audits/linear_algebra/2026-12-06-AL-05-stabilization-01-AL-06-08-repair.md). [Raport](../../audits/linear_algebra/2026-12-06-AL-05-repair.md). Manifest AL odświeżony po naprawie składu AL-05 (7f34281). Bramka kontekstowa AL-07 rozstrzygnięta bez zmiany TeX. Odbiór techniczny: ponowiony CI 47684309383, PDF oczekuje. Dowody 2+1 zachowane. [Raport](../../audits/linear_algebra/2026-12-06-AL-05-08-technical-repair.md).

AL-05–08: formalne E3 i DG-01 zakończone, CI 47684309383 i bramka 47684308762 PASS, PDF 257 stron (fizyczne 54–91) obejrzany. E3/DG-01: 8/25. [Odbiór techniczny](../../audits/linear_algebra/2026-12-06-AL-05-08-technical-acceptance.md). Następna partia AL-09–12: wstępna inwentaryzacja i audyt naprawczy, bez rozszerzania zakresu. Globalny odbiór spójności po całym skrypcie.

AL-09: pierwszy audyt naprawczy zapisany; 14 dowodów i 7 przykładów, stabilizacja 0/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-09-repair.md). AL-10–12 oczekują. E3/DG-01 nadal 8/25.

AL-09: pełny pierwszy odczyt stabilizacyjny z 7 lokalnymi korektami; niezmieniony zakres 1/2, poprawiony 0/2. AL-10: pierwszy audyt naprawczy zakończony, 20 dowodów i 5 przykładów; 22 uzupełnienia i korekta językowa, stabilizacja 0/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-09-local-repair-AL-10-repair.md). Następnie lokalna stabilizacja AL-09, pierwsza stabilizacja AL-10 i audyt naprawczy AL-11. AL-12 bez zmian. Formalne E3/DG-01 nadal 8/25.

AL-09: lokalny czysty odczyt 7 korekt, całość 1/2. AL-10: pełny pierwszy czysty odczyt merytoryczny, 2 korekty językowe bez zmiany dowodów; 1/2. AL-11: pierwszy audyt naprawczy 19 dowodów, 6 przykładów, 34 uzupełnienia, 0/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-09-10-stabilization-01-AL-11-repair.md). Następnie druga stabilizacja AL-09–10, pierwsza AL-11 i audyt naprawczy AL-12. Formalne E3/DG-01 nadal 8/25.

AL-09–10: druga pełna czysta stabilizacja 2/2, źródła bez zmian. AL-11: pełny pierwszy odczyt z 5 lokalnymi korektami; niezmieniony zakres 1/2, poprawiony 0/2. AL-12: pierwszy audyt naprawczy, 13 dowodów i 7 przykładów, 28 uzupełnień, 0/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-09-10-stabilization-02-AL-11-local-repair-AL-12-repair.md). Następnie sceptyczny odbiór AL-09–10, lokalna stabilizacja AL-11 i pierwsza AL-12. Formalne E3/DG-01 nadal 8/25.

AL-09–10: sceptyczny odbiór 2+1 merytorycznie zaliczony na niezmienionych blobach. AL-11: lokalny czysty odczyt pięciu korekt, całość 1/2. AL-12: pierwszy pełny czysty odczyt 1/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-09-10-skeptical-AL-11-local-stabilization-01-AL-12-stabilization-01.md). Następnie druga pełna stabilizacja AL-11–12, sceptyczny odbiór i wspólny odbiór techniczny AL-09–12. Formalne E3/DG-01 nadal 8/25.

AL-11–12: drugi pełny czysty odczyt stabilizacyjny 2/2, źródła i zależności bez zmian. [Raport](../../audits/linear_algebra/2026-12-06-AL-11-12-stabilization-02.md). Następnie odrębny sceptyczny odbiór AL-11–12, potem wspólny odbiór techniczny AL-09–12. Formalne E3/DG-01 nadal 8/25.

AL-11–12: sceptyczny odczyt wykazał 6 lokalnych korekt AL-11 i 3 AL-12; poprawiony zakres 0/2, pozostały zakres 2+1 zachowany. [Raport](../../audits/linear_algebra/2026-12-06-AL-11-12-skeptical-local-repair.md). Następnie pierwsza i druga lokalna stabilizacja, sceptyczny odbiór korekt i wspólny odbiór techniczny AL-09–12 (w tym odświeżenie manifestu). Formalne E3/DG-01 nadal 8/25.

AL-11–12: pierwsza czysta lokalna stabilizacja wszystkich 9 korekt, poprawiony zakres 1/2, pozostały 2+1 zachowany. [Raport](../../audits/linear_algebra/2026-12-06-AL-11-12-scoped-stabilization-01.md). Następnie druga lokalna stabilizacja, sceptyczne potwierdzenie i wspólny odbiór techniczny AL-09–12. Formalne E3/DG-01 nadal 8/25.

AL-11–12: druga czysta lokalna stabilizacja wszystkich 9 korekt, poprawiony zakres 2/2, pozostały 2+1 zachowany. [Raport](../../audits/linear_algebra/2026-12-06-AL-11-12-scoped-stabilization-02.md). Następnie odrębne sceptyczne potwierdzenie lokalne i wspólny odbiór techniczny AL-09–12. Formalne E3/DG-01 nadal 8/25.

AL-11–12: odrębny lokalny sceptyczny odbiór dziewięciu korekt bez nowych usterek; pokrycie merytoryczne 2+1 zamknięte w AL-09–12. [Raport](../../audits/linear_algebra/2026-12-06-AL-11-12-scoped-skeptical-closure.md). Następnie odświeżenie manifestu, kontrola standardów i listingów, CI i PDF. Formalne E3/DG-01 nadal 8/25.

AL-09–12: formalne E3 i DG-01 zakończone. CI 47695281445, standardy 47695281475 i listingi 47689654645 (niezmienione wejścia) PASS; PDF 263 strony, fizyczne 92–140 obejrzane, zgodność pikselowa z końcowym artefaktem. E3/DG-01: 12/25. [Odbiór techniczny](../../audits/linear_algebra/2026-12-06-AL-09-12-technical-acceptance.md). Następnie AL-13–16; globalny audyt spójności po całym skrypcie.

AL-13: odczyt naprawczy, 15 lokalnych korekt, dotknięty zakres 0/2; zachowano historyczne dowody pozostałych jednostek. AL-14–16: uzgodnienie historycznych blobów i różnic; bez nowych statusów. AL-16 identyczny z historycznym 2/2, zależności wymagają rewalidacji. [Raport](../../audits/linear_algebra/2026-12-06-AL-13-repair-AL-14-16-reconciliation.md). Następnie lokalna stabilizacja AL-13 i audyt AL-14, potem AL-15 i brakujący odbiór AL-16. Manifest AL wymaga odświeżenia po zakończeniu poprawek. Formalne E3/DG-01 nadal 12/25.

AL-13: pierwszy czysty odczyt lokalny 15 korekt, 1/2. AL-14: pierwszy odczyt naprawczy, 17 dowodów, 10 przykładów, wizualizacja, 17 korekt, zmieniony zakres 0/2. Zachowano wcześniejsze dowody niezmienionych jednostek. [Raport](../../audits/linear_algebra/2026-12-06-AL-13-local-stabilization-01-AL-14-repair.md). Następnie druga lokalna stabilizacja AL-13, pierwsza AL-14 i audyt AL-15. Formalne E3/DG-01 nadal 12/25; manifest i odbiór techniczny otwarte.

AL-13: druga czysta stabilizacja lokalna 2/2; AL-14: pierwsza czysta stabilizacja lokalna 1/2; AL-15: odczyt naprawczy, 13 dowodów, 7 przykładów, dwie wizualizacje, 24 korekt, zmieniony zakres 0/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-13-local-stabilization-02-AL-14-local-stabilization-01-AL-15-repair.md). Następnie sceptyczny odbiór AL-13, druga stabilizacja AL-14, pierwsza AL-15 oraz rewalidacja AL-16. Formalne E3/DG-01 nadal 12/25; manifest i odbiór techniczny otwarte.

AL-13: sceptyczny odczyt, dwie lokalne naprawy 0/2, reszta bez nowych usterek. AL-14: druga czysta stabilizacja 2/2, przed sceptycznym odbiorem sprawdzić niezmienione wyniki AL-13 mimo korekty dwóch jednostek. AL-15: pierwsza kontrola poprzednich korekt, dwie dodatkowe lokalne naprawy 0/2; pozostały zmieniony zakres 1/2. AL-16: rewalidacja historycznego bloba i odczyt naprawczy, 7 lokalnych korekt 0/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-13-skeptical-AL-14-stabilization-02-AL-15-local-repair-AL-16-repair.md). Następnie lokalna stabilizacja AL-13/15/16 i sceptyczny odbiór AL-14 z rewalidacją zależności. E3/DG-01 nadal 12/25; manifest i odbiór techniczny otwarte.

AL-13: dwie ostatnie korekty 1/2; AL-14: 2/2, rewalidacja wpływu zmian AL-13 zakończona, sceptyczny odczyt oczekuje; AL-15: dwie ostatnie korekty 1/2, wcześniejszy zmieniony zakres nadal 1/2; AL-16: siedem korekt 1/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-13-15-16-scoped-stabilization-01-AL-14-dependencies.md). Następnie druga lokalna stabilizacja AL-13/15/16, drugi odczyt pozostałych korekt AL-15 i sceptyczny odbiór AL-14. E3/DG-01 nadal 12/25.

AL-13 i AL-16: druga lokalna stabilizacja 2/2. AL-14: merytoryczny odbiór sceptyczny 2+1, CI/PDF oczekują. AL-15: drugi odczyt wcześniejszych korekt, nowa lokalna naprawa definicji dodatniego pierwiastka i bezpośrednich zależności 0/2; reszta 2/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-13-16-scoped-stabilization-02-AL-14-skeptical-AL-15-root-repair.md). Następnie lokalny sceptyczny odbiór AL-13/16, stabilizacja AL-15 i późniejszy odbiór sceptyczny. E3/DG-01 nadal 12/25.

AL-13 i AL-16: lokalny sceptyczny odbiór czysty, merytoryczne 2+1 zakończone. AL-14: wcześniejsze 2+1 zachowane. AL-15: pierwszy odczyt pierwiastka, lokalna naprawa argumentu jednoznaczności; dotknięty zakres oczekuje stabilizacji, reszta 2/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-13-16-local-skeptical-AL-15-root-uniqueness-repair.md). Następnie lokalna stabilizacja AL-15, sceptyczny odbiór i wspólny odbiór techniczny AL-13–16. E3/DG-01 nadal 12/25.

AL-15: pierwsza czysta lokalna stabilizacja definicji pierwiastka, jednoznaczności i rozkładu biegunowego 1/2; pozostały zakres 2/2 zachowany. [Raport](../../audits/linear_algebra/2026-12-06-AL-15-root-polar-local-stabilization-01.md). AL-13/14/16: merytoryczne 2+1 zachowane. Następnie druga lokalna stabilizacja AL-15, sceptyczny odbiór i wspólna bramka techniczna AL-13–16. E3/DG-01 nadal 12/25.

AL-15: druga czysta lokalna stabilizacja dodatniego pierwiastka i rozkładu biegunowego 2/2, pozostały zakres 2/2 zachowany. [Raport](../../audits/linear_algebra/2026-12-06-AL-15-root-polar-local-stabilization-02.md). AL-13/14/16: wcześniejsze 2+1 bez zmian. Następnie odrębny sceptyczny odbiór AL-15 i wspólna bramka techniczna AL-13–16. Formalne E3/DG-01 nadal 12/25.

AL-13–16: merytoryczne 2+1 zakończone; AL-15 pełny sceptyczny odczyt czysty, pozostałe rozdziały zachowane. [Raport](../../audits/linear_algebra/2026-12-06-AL-13-16-mathematical-closure.md). Następnie odświeżenie manifestu i wspólna bramka techniczna (CI/PDF), przed formalnym E3/DG-01. Formalne E3/DG-01 nadal 12/25.

AL-13–16: formalne E3 i DG-01 zakończone. CI 47702001564, standardy 47702001584, PDF 265 stron (fizyczne 141–194) PASS; pięć listingów wykonanych z kodem 0. E3/DG-01: 16/25. [Odbiór techniczny](../../audits/linear_algebra/2026-12-06-AL-13-16-technical-acceptance.md). Następnie AL-17–20, uzgodnienie historycznych dowodów i aktualnych blobów. Globalny odbiór spójności po całym skrypcie.

AL-17–20: uzgodniono historyczne 2/2 z aktualnymi źródłami; AL-19 i AL-20 różnią się od historycznych blobów jedynie odsyłaczami, AL-18 był identyczny, AL-17 miał także nową wizualizację. Pełny audyt naprawczy AL-17/18: 5+6 lokalnych zamian, zmieniony zakres 0/2; niezmienione dowody historyczne zachowane. [Raport](../../audits/linear_algebra/2026-12-06-AL-17-20-historical-reconciliation-AL-17-18-repair.md). Następnie audyty naprawcze AL-19–20 i pierwsza lokalna stabilizacja AL-17, następnie AL-18. Formalne E3/DG-01 nadal 16/25, manifest i odbiór techniczny po zamknięciu merytorycznym.

AL-19–20: odczyt naprawczy z lokalnymi korektami, 0/2 dla zmienionych jednostek. AL-17: lokalny odczyt pięciu jednostek czysty, rewalidacja zależności przed formalnym 1/2. AL-18 pozostaje 0/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-19-20-repair-AL-17-local-review.md). Następnie: rewalidacja zależności AL-17, pierwsza stabilizacja AL-18 oraz zmienionych jednostek AL-19–20; bramka techniczna po zamknięciu merytorycznym.

AL-17–18: pierwsza lokalna stabilizacja 1/2 po rewalidacji zależności; AL-19–20 naprawione, 0/2. Rejestry i inwentaryzacja uzgodnione. [Raport](../../audits/linear_algebra/2026-12-06-AL-17-18-local-stabilization-01.md). Następnie drugi odczyt lokalny AL-17–18 oraz pierwszy AL-19–20. Formalne E3/DG-01 nadal 16/25.

AL-17–18: lokalna stabilizacja 2/2; AL-19: 1/2; AL-20: wcześniejsze cztery korekty 1/2, nowa definicja notacji klas resztowych 0/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-17-20-scoped-stabilization-02-01.md). Następnie sceptyczny odbiór AL-17–18, drugi odczyt AL-19 i wcześniejszych korekt AL-20 oraz pierwszy odczyt dopisanej notacji. Formalne E3/DG-01 nadal 16/25.

AL-17–18: merytoryczne 2+1; AL-19: lokalnie 2/2; AL-20: wcześniejsze korekty 2/2, notacja 1/2. [Raport](../../audits/linear_algebra/2026-12-06-AL-17-20-skeptical-02-01.md). Następnie sceptyczny odbiór AL-19 oraz drugi odczyt notacji AL-20, później sceptyczny odbiór AL-20 i bramka techniczna. Formalne E3/DG-01 nadal 16/25.

AL-19: merytoryczne 2+1; AL-20: wcześniejsze poprawki i notacja 2/2. AL-17–18 zachowane. [Raport](../../audits/linear_algebra/2026-12-06-AL-19-skeptical-AL-20-notation-02.md). Następnie sceptyczny odbiór AL-20, później manifest i wspólna bramka techniczna AL-17–20. Formalne E3/DG-01 nadal 16/25.

AL-17–20: merytoryczne 2+1 zakończone. Manifest AL odtworzony dla czterech zmienionych blobów. [Raport](../../audits/linear_algebra/2026-12-06-AL-17-20-mathematical-closure.md). Następnie odbiór CI, PDF i listingu; formalne E3/DG-01 nadal 16/25.

AL-17–20: lokalny odbiór CI AL/TS, PDF (265 stron, fizyczne 195–223) i listingu PASS. Globalna bramka kontekstowa pozostaje czerwona wyłącznie z powodu dwóch zgłoszeń AT-22; nie zmieniano cudzej partii. Formalne E3/DG-01 nadal 16/25. Wstępnie uzgodniono historyczne audyty AL-21–25; AL-23 identyczny, AL-21/22/24/25 wymagają kontroli różnic i zależności. [Raport](../../audits/linear_algebra/2026-12-06-AL-17-20-technical-review-AL-21-25-reconciliation.md). Następnie rewalidacja bramki standardów bez powtarzania zgodnego CI/PDF oraz audyt naprawczy AL-21 i AL-22.

AL-21: audyt naprawczy (9 dowodów, 7 przykładów, 9 lokalnych zamian), naprawiony zakres 0/2. AL-22: odczyt zmienionych jednostek, 3 lokalne zamiany, naprawiony zakres 0/2; dokończyć pozostałe jednostki i rewalidację zależności. AL-23–25 bez zmian. Formalne E3/DG-01 nadal 16/25; globalna bramka 47710268350 ma dwa REVIEW wyłącznie w AT-22. Manifest AL wymaga odświeżenia po stabilizacji. [Raport](../../audits/linear_algebra/2026-12-06-AL-21-repair-AL-22-scoped-repair.md). Następnie pierwsza lokalna stabilizacja AL-21 i dokończenie audytu AL-22; równolegle w tym samym zakresie rewalidacja AL-23–25 bez powielania zaliczonych odczytów.

AL-21: pierwszy czysty lokalny odczyt 9 korekt, 1/2. AL-22: zakończenie odczytu pozostałych jednostek, konieczne uzupełnienia atlasu, wiązek, Plückera, Gaussa i uniwersalności; naprawiony zakres 0/2. AL-23–25: wstępne uzgodnienie pełnych źródeł z historycznymi dowodami, AL-24 kwalifikator TOP-04 do wyjaśnienia. Manifest AL odświeżony (CI 47710904550 wykazał stale manifest). Globalna bramka 47710904363 nadal zablokowana przez AT-22; formalne E3/DG-01 16/25. [Raport](../../audits/linear_algebra/2026-12-06-AL-21-stabilization-01-AL-22-repair-AL-23-25-revalidation.md). Następnie drugi lokalny odczyt AL-21, pierwsza stabilizacja AL-22 i rewalidacja zależności AL-23–25.

AL-21: druga lokalna stabilizacja 2/2; AL-22: pierwsza lokalna stabilizacja 1/2. AL-23: zachowane historyczne 2+1, uzgodniono kluczowe odsyłacze AL-11. AL-24: kanoniczne kwalifikatory AT-04 i AA-26, bez zmian matematyki. AL-25: naprawa przejścia od zanurzenia Plückera do równania kwadryki Kleina nad C, zmieniony zakres 0/2. CI AL/TS 47711848554 PASS dla poprzednich źródeł; manifest odświeżony po zmianach AL-24/25, nowy CI/PDF oczekuje. Globalna bramka nadal AT-22, formalne E3/DG-01 16/25. [Raport](../../audits/linear_algebra/2026-12-06-AL-21-stabilization-02-AL-22-stabilization-01-AL-23-25-review.md). Następnie sceptyczny odbiór AL-21, drugi lokalny odczyt AL-22 i pierwsza stabilizacja AL-25 oraz techniczna rewalidacja AL-24.

AL-21: sceptyczny odbiór lokalny czysty, merytoryczne 2+1. AL-22: drugi odczyt wcześniejszych korekt 2/2 poza trzema jednostkami doprecyzowanymi lokalnie (0/2): definicja wiązki, dowód Gaussa i uwaga o uniwersalności; poprawiono kanoniczne identyfikacje włókien i odsyłacz DG-01. AL-24: statyczna rewalidacja trzech celów atlasref pozytywna, resolver i pełna technika oczekują. AL-25: pierwsza lokalna stabilizacja 1/2. Manifest odświeżony; CI AL/TS 47713692959 i standardy 47713692877 w toku przy kontroli. Formalne E3/DG-01 nadal 16/25. [Raport](../../audits/linear_algebra/2026-12-06-AL-21-skeptical-AL-22-stabilization-02-AL-25-stabilization-01.md). Następnie lokalna stabilizacja trzech doprecyzowanych jednostek AL-22, druga AL-25, sceptyczne odbiory i wspólna bramka techniczna po zamknięciu merytorycznym.

AL-22: pierwsza czysta lokalna stabilizacja trzech ostatnich korekt 1/2; pozostały zakres 2/2. AL-25: druga czysta lokalna stabilizacja 2/2. CI AL/TS 47713692959 PASS, końcowy PDF 266 stron (jeszcze nie obejrzany); bramka 47713692877 nadal jedno REVIEW AT-22. Źródła i zależności bez zmian; formalne E3/DG-01 nadal 16/25. [Raport](../../audits/linear_algebra/2026-12-07-AL-22-scoped-stabilization-01-AL-25-stabilization-02.md). Następnie drugi lokalny odczyt AL-22 i sceptyczny odbiór AL-25, później sceptyczny odbiór AL-22 i wspólny odbiór techniczny.

AL-22: druga czysta lokalna stabilizacja trzech ostatnich jednostek 2/2, pozostały zakres 2/2. AL-25: sceptyczny odczyt czysty, merytoryczne 2+1. AL-17–20: formalne E3/DG-01 nadane po bramce standardów 47714439464 PASS; wcześniejsze CI/PDF/listing na zgodnych wejściach zachowane. E3/DG-01: 20/25. [Raport](../../audits/linear_algebra/2026-12-07-AL-22-scoped-stabilization-02-AL-25-skeptical-AL-17-20-acceptance.md). Następnie odrębny sceptyczny odbiór AL-22, wspólny odbiór techniczny i formalny AL-21–25, potem globalny audyt spójności całego AL.

AL-21–25: pełny odbiór merytoryczny 2+1, 27 oznaczonych bloków przykładów, CI AL/TS 47713692959 PASS, standardy 47769412090 PASS, PDF 266 stron (fizyczne 224–266 obejrzane), listing AL-22 wykonany. Formalne E3 i DG-01 25/25 (100%). [Raport](../../audits/linear_algebra/2026-12-07-AL-21-25-final-acceptance.md). Następnie globalny audyt spójności AL-01–25: graf zależności dowodów, odsyłacze, kolejność definicji, duplikaty, notacja i terminologia; pełny resolver aplikacji osobno. Bez ponawiania zaliczonych stabilizacji niezmienionych jednostek.


## Rozbudowa AL — 07.12.2026

Decyzja użytkownika: rozpocząć uzgodnioną rozbudowę po odbiorze AL-01–25. Dotychczasowe formalne E3 i DG-01 25/25 zachowane. Globalny odbiór spójności odroczony do zakończenia uzgodnionej rozbudowy zgodnie z AGENTS.md §7. Nowe bloki powstają oddzielnie w `drafts/pl/linear_algebra/`, bez zmiany aktywnych źródeł i numeracji. Przydział tej sesji: wyłącznie szkic liniowej geometrii symplektycznej i plan rozbudowy; nie przejmuje równoległych prac nad aktywnymi rozdziałami. Numery końcowe rozstrzygnąć dopiero przy integracji.

| Kolejność robocza | Zakres | Status |
|---|---|---|
| 1 | Liniowa geometria symplektyczna | rozpoczęto inwentaryzację, szkic otwarty |
| 2 | Macierze dodatnie i rachunek blokowy | oczekuje na inwentaryzację |
| 3 | Nierówności macierzowe i majoryzacja | oczekuje |
| 4 | Normy macierzowe i zaburzenia spektralne | oczekuje |
| 5 | Macierze nieujemne i teoria Perrona–Frobeniusa | oczekuje |
| 6 | Pary macierzy i postać Kroneckera | oczekuje |
| 7 | Uzupełnienia AL-10, AL-15 i AL-23 | oczekują; tylko rzeczywiste braki |

Pierwszy blok: AL-09, etykieta `thm:lin9-alternating-normal` (blob 56f2b42851c26ce0d328e40c1a9e1d38e39e79d3), jest właścicielem postaci kanonicznej dowolnej formy naprzemiennej, także w charakterystyce 2. Nie powtarzać dowodu. AL-07: `def:lin7-anihilator`, `thm:lin7-wymiar-anihilatora`; AL-22: ogólne grassmanniany. Sprawdzono celowane wystąpienia w AL-12, AL-22, AL-24, DG-04, TS-06–07 oraz wyniki wyszukiwania kodu na gałęzi domyślnej; brak pełnego przeszukania treści całej gałęzi roboczej i archiwum, więc właściciele dalszych wyników pozostają do potwierdzenia przed ich napisaniem. Inwentaryzacja w toku.

Kolejność szkicu: przestrzenie i bazy symplektyczne; dopełnienia symplektyczne; podprzestrzenie izotropowe, koizotropowe i lagranżowskie; rozszerzanie baz i redukcja; grupa symplektyczna i algebra Liego; grassmannian lagranżowski; twierdzenie Williamsona nad R dla dodatnio określonych macierzy. Najpierw przygotowanie, następnie audyt naprawczy, dwa czyste odczyty i sceptyczny odbiór, odbiór merytoryczny E3/DG-01, integracja i technika. Formalnych statusów nie nadawać przed CI/PDF. Szacunek całej rozbudowy z rozmowy: 113–167 iteracji (orientacyjny, do aktualizacji po inwentaryzacji).

Iteracja 1: zapisano [szkic symplektyczny](../../drafts/pl/linear_algebra/geometria-symplektyczna.tex) w commicie f28518ff84b222fd287e42593455484ee0b8d327 (blob 425694200349e70b07c72bc7bd633ad757f8595d). Dwie sekcje, trzy definicje, trzy dowody, dwa przykłady, 11 etykiet. Kontrola lokalna zagnieżdżenia środowisk, unikatowości etykiet i celów odsyłaczy pozytywna; brak kompilacji, audytów stabilizacyjnych i formalnego odbioru. Przed kolejnymi sekcjami dokończyć wyszukiwanie właścicieli wyników w aktywnych i archiwalnych źródłach w zakresie typów podprzestrzeni, przedłużania baz i redukcji. Następnie przygotować te sekcje, z uwzględnieniem charakterystyki 2 oraz przypadku zerowymiarowego. Aktywne AL-01–25 bez zmian.
