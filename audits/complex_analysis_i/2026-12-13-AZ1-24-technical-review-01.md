# AZ1-24 — lokalny odbiór techniczny i przekazanie do centralnego odbioru

13.12.2026. Gałąź az1-integration-2026-12-08. Przypięty kandydat 3be7ec738e2478e07cdb15a56c275569baa41f5c, drzewo 2f97158c6a3eab268d3d5e028e8a9063a8c96500. Źródło aktywne a0473e57cee7ab3d64278ef11914cdaf242cf7de identyczne z odebranym szkicem. Stabilizacja 2+1 zakończona: 35/35 dowodów, 45/45 jednostek, 7/7 sekcji. Bez ponawiania matematyki. Raport aktywacyjny audits/complex_analysis_i/2026-12-13-AZ1-24-activation-01.md.

## Rzeczywisty CI i artefakt

Przebieg 49038164734 (push) success; job 150837877665 success, potwierdzony dokładny checkout, 28/28 zestawów zakresowych (w tym AZ1-24: parser, ID, kolejność i lokalny resolver), trzy przebiegi pdflatex, stabilność AUX/TOC, brak niezdefiniowanych i wielokrotnych odsyłaczy oraz błędów poleceń, poprawna pozycja rozdziału 28. Job shared-listings 150837877853 success. Bramki terminologiczne 49038164657 i 49038164711 success. Artefakt 16644250522, ZIP SHA256 6bd812022fda8e8c0a2d3fe7fdbcbe911c281bc376ac6b007a2192dadad356fc zgodny z metadanymi GitHub; PDF SHA256 bd447536d6496ea629711463b07048da5428c551e3d8b2755ccff7b3567d1892, 364 strony. AUX i TOC w przebiegach 2 i 3 identyczne: AUX b46f80f1150beaf6f108c56113c4cdfab16faa944f6e26f93981af84113e562e, TOC d1d05b00ffff3dd87bc01e3993e4370103b2f73e382c913a3240ca23fbae20a9. Log bez overfull/underfull i błędów referencji. Nowy rozdział PDF 317–364 (druk 311–358), etykieta az1:ch:logarithmic-capacity = 28/311; zakładka PDF poprawna.

## Kontrola PDF

Artefakt porównawczy 16634708964 (316 stron; ZIP SHA256 107095686da7d87554efa07870a601e671331350c83fc9750e8cfa4d360d2afe, PDF SHA256 4bcb8037c794e4320ca420265a15efcb317156a27d44a65cce4228cf7a135521). Porównanie renderów MuPDF 72 dpi wszystkich 316 poprzednich stron: 313 identycznych pikselowo, trzy różnice: PDF 3 i 99 — wyłącznie wcześniej zlecona korekta tytułu AZ1-12, PDF 6 — dopisanie rozdziału 28 i siedmiu sekcji do spisu treści. Sprawdzono tekstowe różnice tych trzech stron. Odczyt wizualny 51/51 stron (48 nowych i 3 zmienione) na kartach kontaktowych, kontrola granic bloków tekstowych i znaku zastępczego na nowych stronach bez zgłoszeń. Nie stwierdzono widocznych ucięć, nakładania wzorów, błędnych łamań powodujących utratę treści ani pustych stron. Na stronie 99 symbol d-bar przechodzi do drugiego wiersza tytułu; czytelny, bez kolizji, treść rozdziału bez zmiany. Zakładka PDF na stronie 99: „Zespolony jednowymiarowy operator d z kreską”; tytuł, spis treści i zakładka zgodne z decyzją użytkownika. CI/PDF odświeżenia tytułu AZ1-12 rozliczone w tym samym przebiegu (blob d4158fe476e07f3252fc37b62875fd9324c8b03c), nie powtarzać audytu matematycznego ani CI tylko dla tej korekty.

## Przekazanie

Lokalny odbiór AZ1-24 zakończony. 28/50 aktywnych rozdziałów na kandydacie. Zależności przypięte na przebiegu CI:
- AZ1-22 8a849fff11c18af19a7ff5006a190be130d9ea8e
- ME-20 72a7b0cd58580c2b23bfeb020cca0fb2004cd96c
- ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f
- ME-22 cc46a9d4b50bf67e0ebc5fe7581157a88255287f
- ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b
- AM2-12 c846bf7f73a59bfed77b980705875842e55d5fc4
- ME-21 87a497048f3ffde0bffb4898d00dfe6e92eb80be
- AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf
- AZ1-21 7def7627e7a79fdd258e4a1ad5fe892fb37046a1
- AZ1-23 c841b0302a4be5e7ee69ce05ae7d395309fb6c70
- PDE-19 aaebb2a942633c56d5a512aa5b02dc2726b119a6
- PDE-09 30091fad12a19e8bc03c3067f84f30c847e43dfe
- DT-01 4ffef9134b31be75daf4d26c07d4baf70ab90448
- FA-13 a929412e3ed8784163d6fd3101c468d518a836a3
- AZ1-14 83e42709cd35b5bf7ae58f3d12383da12ad61dbe
- AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
AM2-12 na wcześniejszym przypiętym odczycie ITER6 bc53488a311fae1bdab42b4238c0e5e5c8b38d99 ma blob 4c045857c6b12f5ae86d896cf9a75e273532003b, kontrakt użytego twierdzenia Stone'a–Weierstrassa zgodny, udokumentowano w raporcie aktywacyjnym. Nie powtarzano porównania na ruchomym HEAD. Stan merytorycznie zakończony — oczekuje na centralny odbiór produkcyjny. Przydział merytoryczny AZ1-24 zwolniony; nie zmieniać odebranego źródła i wejść przypiętego kandydata. Odbiór formalny E3/DG-01/DK-01, rejestry centralne i manifest, produkcyjny resolver, pełna historia archiwalna i globalni importerzy pozostają do rozliczenia przez koordynatora; wycofanie szkicu po koordynacji. Brak zmian ITER6. Nie zlecono kolejnego przebiegu wspólnych bramek. Zachować uzyskane dowody i aktualizować tylko dotknięte wejścia zgodnie z AGENTS §2.1–2.2.
