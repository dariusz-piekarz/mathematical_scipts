# AZ1-41 — odbiór techniczny i formalizacja (18.12.2026)

Kandydat techniczny: `e957a1944853c28fe2f2af465396af1da13d8168`. Rodzic zapisu rejestrów: `a3b323249087a1017a110cbd35915f47d75119d4`. Aktywny rozdział `chapters/pl/complex_analysis_i/41-przestrzen-funkcji-holomorficznych.tex`, blob `f4b2203940cf7486402a69efa0132bf6f2820e1e`; zachowano dowody przygotowania, naprawczego, E3/DG-01 i S3/R3 z raportu 2026-12-18-AZ1-41-activation.md. Bez ponawiania matematyki. 

## Odbiór techniczny

- 50343987780 PASS (job 155304028124): 39 zestawów, 90 testów PASS, listingi, trzy przebiegi LaTeX i stabilne AUX/TOC; zakresowe manifest/migracje 50343987853 PASS; routing 3/3 PASS.
- 50343988103 (job 155303671382), 812 dokumentów, 19870 etykiet, 0 nierozwiązanych, 0 niejednoznacznych, 0 kolizji wewnątrz skryptu; 4198 external_resolved, 163 alias_resolved, 3 included_resolved, 25206 resolved. Globalny workflow FAIL przez 4 wystąpienia terminologii w archiwalnym DG/TD; odbiór wyłącznie referencji AZ I.
- 602 strony fizyczne; AZ1-41 drukowane 551–557 (fizyczne 560–566), oględziny 7/7. Artefakt 17247916610, SHA256 PDF 25c675fc1078b2a4e480dcac5aff9c16584ef02dd1981d10b81dc77b7bd00504. Bez overfull, brakujących znaków i nieokreślonych lub wielokrotnych odsyłaczy. Ostatnia strona zawiera tylko trzy wiersze podsumowania; nie jest to usterka czytelności ani utrata treści.
- ZIP artefaktu SHA256 `3754681e92c3590b38f508182e50c7d4f66b6250ddeaf9b106b5a93565759053` zgodny z metadanymi. AUX/TOC pass 2 i 3 identyczne; AUX rozdziały 40–45 na wydrukowanych stronach 538, 551, 558, 565, 577, 585. Obejrzano render każdej strony 551–557 i początek kolejnego rozdziału. Dodatkowa kontrola geometrii tekstu: 0 fragmentów poza stroną, 0 znaków zastępczych w sprawdzonych stronach. Nie oglądano całych 602 stron; wcześniejszych odbiorów nie ponawiano. Krótka strona końcowa nie blokuje odbioru technicznego; nie inicjujemy odrębnej kompilacji dla tej uwagi składu.
- Globalne usterki odrębne: HA/DT (50343987793), nieaktualne manifesty AA i AG (50343988133, 50343988135), 3 kandydaty REVIEW w HA-02 i HA-09 (50343988147, testy kontraktów 73/73 PASS), 4 wystąpienia „karcie” w dwóch archiwalnych plikach Donaldsona. Workflow pełnej aplikacji pozostawał w toku przy odczycie; nie przypisano mu PASS ani nie traktowano jako odbioru AZ1-41. Nie zmieniano niezwiązanych skryptów.
- Uzgodnienie delty kandydata z rodzicem: 2 commity, wyłącznie HA-11 (źródło, plan, raport i dwa rejestry), plan DG i archiwalna nieaktywna ekspansja TD4-17. Brak zmian AZ I, rzeczywistych ośmiu właścicieli, mastera, manifestu i narzędzi wykonawczych. Pełne aktualne rejestry odczytano ponownie i zachowano zmiany HA; rekordy AZ I bez zmian od kandydata.

## Formalizacja

- E3: 0/0 samodzielnych przykładów z uzasadnieniem pustego zakresu, obliczenia i kontrkonstrukcja odebrane w bezpośrednim E3; formalnie E3. DG-01: 10/10 jednostek, 9/9 dowodów, tekst ciągły 3/3 sekcji, formalnie verified; DK-01 R3 i S3 po 10/10. Zachowano oryginalne odczyty i świadectwa.
- Cztery rejestry: tylko rekord AZ1-41, statusy R/CI/PDF pass, M/E linked do właściwych rejestrów, S pozostaje unknown do końcowego globalnego S. Nie promowano GT-18/FA-05. Aktualne bloby właścicieli zgodne:
  - `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex`: `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0`
  - `chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex`: `6222a5802e34522ed653c221130382be4ec78243`
  - `chapters/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex`: `364977f823fb630b0b4527625b960e003c1d8ba8`
  - `chapters/pl/complex_analysis_i/09-analitycznosc.tex`: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`
  - `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex`: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`
  - `chapters/pl/complex_analysis_i/27-rodziny-normalne.tex`: `36f80c73dc9607692892084528bd825f78ac022e`
  - `chapters/pl/general_topology/18-przestrzenie-odwzorowan-i-topologia-zwarto-otwarta.tex`: `763d3fc7d3cd54aebbed88657e7de20f9310ee48`
  - `chapters/pl/functional_analysis/05-przestrzenie-lokalnie-wypukle-i-seminormy.tex`: `f2036e58a51c604c23a2a0d144770ba030181445`
- Wycofanie nieaktywnego szkicu `7baa9fbcff383f73787ff51b15bc1678aeba555a` po formalnym odbiorze; zachowany w historii. Regresja 3/3 PASS na izolowanym zestawie z usuniętą kopią. Aktywny blob i wejścia kompilacji niezmienione; bez ponownego CI/PDF.
- AZ1-40: osobna otwarta formalizacja i wcześniejsze oględziny (nie były objęte tym odbiorem). Aktywny zakres nadal 45/50.

**AZ1-42 — Następnie:** rozpoznanie materiałowe przestrzeni Hardy'ego (H^p na dysku, granice radialne i nietangencjalne, Fatou, Hardy–Littlewood, F. i M. Riesz, Privalov), rozliczenie właścicieli ME, HA, AZ1-20 i AZ1-41, źródeł i archiwów. Bez ponawiania AZ1-41.
