# AZ1-42 — odbiór techniczny i formalizacja (19.12.2026)

Kandydat techniczny: `c60fb08ff6ecc3528c4956d6bb6b82b83c4fba34`. Rodzic zapisu rejestrów: `c5f99f45221734840abb6615466e2f8c20e1363c`. Aktywny rozdział `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex`, blob `4211c95875af495a0bc03592668b238388a3c468`; zachowano dowody przygotowania, naprawczego, E3/DG-01 i S3/R3 z raportu 2026-12-19-AZ1-42-activation.md. Bez ponawiania matematyki.

## Odbiór techniczny

- 50546213354 PASS (job 155965026928): 39 zestawów, 90 testów PASS, listingi, trzy przebiegi LaTeX i stabilne AUX/TOC; zakresowe manifest/migracje 50546213351 PASS; routing 3/3 PASS.
- 50546213424 (job 155964844216), 813 dokumentów, 19892 etykiet, 0 nierozwiązanych, 0 niejednoznacznych, 0 kolizji wewnątrz skryptu; 4243 external_resolved, 163 alias_resolved, 3 included_resolved, 25243 resolved. Globalny workflow FAIL przez 4 wystąpienia terminologii w archiwalnym DG/TD; odbiór wyłącznie referencji AZ I.
- 613 stron fizycznych; AZ1-42 drukowane 558–568 (fizyczne 567–577), oględziny 11/11. Artefakt 17332274607, SHA256 PDF ddedd772331e4c9c0ed1f52e44a3e4598ec488f187e3386d856c2082e066d50a. Bez overfull, brakujących znaków i nieokreślonych lub wielokrotnych odsyłaczy. Ostatnia strona zawiera dwa wiersze zapowiedzi kolejnego rozdziału; brak utraty treści i wad czytelności, uwaga składu do wspólnego odbioru po aktywacji AZ1-43.
- ZIP artefaktu SHA256 `4f983f260b66bfe959434eb4eb650a7aed855140bc22069efaad6d7c8ec3bad6` zgodny z metadanymi. AUX/TOC pass 2 i 3 identyczne; pozycje AUX 42–46 potwierdzone. Obejrzano render każdej strony 558–568 i sprawdzono początek kolejnego rozdziału. Kontrola geometrii: 6110 fragmentów tekstu, 0 poza stroną, 0 znaków zastępczych. Nie oglądano całych 613 stron; wcześniejszych odbiorów nie ponawiano. Krótka strona końcowa nie blokuje odbioru technicznego; nie inicjujemy odrębnej kompilacji dla tej uwagi składu.
- Globalne usterki odrębne: HA/DT (50546213246), manifesty AL/TS (50546213442), AA (50546213381), AG (50546213306), 3 kandydaty REVIEW w HA-02 i HA-09 (50546213324, testy kontraktów 73/73 PASS), 4 wystąpienia „karcie” w dwóch archiwalnych plikach Donaldsona. Stan HA-09: aktualny blob zgodny ze świadectwem, kandydaty skanera dotyczą osadzenia i całki w HA-09, nie stwierdzono zmiany rozliczonych kontraktów. Workflow pełnej aplikacji 50546213276 FAIL: niezależne niezaliczenia grafu/migracji, terminologii archiwalnej, rejestracji ilustracji AM2, odsyłaczy RTPC i testu reader UI. Nie nadano globalnego PASS; w tym odbiorze nie modyfikowano niezwiązanych skryptów ani aplikacji. Globalne S nadal otwarte.
- Uzgodnienie delty kandydata z rodzicem: 2 commity, wyłącznie HA-13 (źródło, plan, raport i dwa rejestry), plan DG i archiwalna nieaktywna ekspansja TD4-18. Brak zmian AZ I, rzeczywistych szesnastu właścicieli, mastera, manifestu i narzędzi wykonawczych. Pełne aktualne rejestry odczytano ponownie i zachowano zmiany HA; rekordy AZ I bez zmian od kandydata.

## Formalizacja

- E3: 0/0 samodzielnych przykładów z uzasadnieniem pustego zakresu, obliczenia i konstrukcje odebrane w bezpośrednim E3; formalnie E3. DG-01: 11/11 jednostek, 9/9 dowodów, tekst ciągły 4/4 sekcji, formalnie verified; DK-01 R3 i S3 po 11/11. Zachowano oryginalne odczyty i świadectwa.
- Cztery rejestry: tylko rekord AZ1-42, statusy R/CI/PDF pass, M/E linked do właściwych rejestrów, S pozostaje unknown do końcowego globalnego S. Nie promowano właścicieli ME lub HA. Aktualne bloby 16/16 właścicieli zgodne:
  - `chapters/pl/harmonic_analysis/12-transformacja-hilberta.tex`: `ff9c0e93d56aaa70b3604f38ebf1938aca05177b`
  - `chapters/pl/complex_analysis_i/41-przestrzen-funkcji-holomorficznych.tex`: `f4b2203940cf7486402a69efa0132bf6f2820e1e`
  - `chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex`: `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5`
  - `chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex`: `7def7627e7a79fdd258e4a1ad5fe892fb37046a1`
  - `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex`: `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c`
  - `chapters/pl/complex_analysis_i/20-problem-dirichleta-na-dysku-i-polplaszczyznie.tex`: `1393eb8b87ef2386463e5034baa3a3abf2ec9288`
  - `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex`: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`
  - `chapters/pl/harmonic_analysis/03-jadra-fejera-i-poissona.tex`: `fd2de268aee143ba1b40c85a2b55d0b57807f1f1`
  - `chapters/pl/harmonic_analysis/09-operator-maksymalny.tex`: `3a512c37ff793c7773f9a18733521964ec11a80c`
  - `chapters/pl/complex_analysis_i/19-funkcje-harmoniczne.tex`: `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf`
  - `chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex`: `f3b6b0a687891c507585dabd9738ef8acad83c7b`
  - `chapters/pl/complex_analysis_i/09-analitycznosc.tex`: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`
  - `chapters/pl/measure_theory/16-miary-ze-znakiem-miary-zespolone-i-wariacja-calkowita.tex`: `9a5db7b53a74cc9ce4844f95cceba3ae81db3cc8`
  - `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex`: `f19810777ce1c0780a1ccb53636b76199a9ffa0f`
  - `chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex`: `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c`
  - `chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex`: `87a497048f3ffde0bffb4898d00dfe6e92eb80be`
- Wycofanie nieaktywnego szkicu `0b166276704f60dad6ad124b8725d1d48b2386cd` po formalnym odbiorze; zachowany w historii. Regresja 3/3 PASS na izolowanym zestawie z usuniętą kopią. Aktywny blob i wejścia kompilacji niezmienione; bez ponownego CI/PDF.
- AZ1-40: osobna otwarta formalizacja i wcześniejsze oględziny (nie były objęte tym odbiorem). Aktywny zakres nadal 46/50.

**AZ1-43 — Następnie:** rozpoznanie materiałowe faktoryzacji Hardy'ego (warunek Blaschkego, funkcje wewnętrzne i zewnętrzne, czynnik osobliwy, klasy Nevanlinny i Smirnowa), właściciele AZ1-38/40/42 oraz HA/ME, materiały archiwalne. Bez ponawiania AZ1-42.
