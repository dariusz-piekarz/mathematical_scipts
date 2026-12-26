# AT-26 — formalny odbiór lokalny E3 i DG-01

2026-12-07. Źródło: chapters/pl/algebraic_topology/26-wariacje-struktur-hodge-a-koneksja-gaussa-manina-i-degeneracje.tex, blob e400073467d347c92666a17b18b89b0753eeac8e. Walidowany commit 428b43efec7405383c30eec5ee04291360925e81. HEAD przed zapisem d7f6960ede92462a79f848323808faf3bbb2c966. Porównanie commitów po walidacji nie wykazało zmian wejść kompilacji pary ani źródeł AT. AT-11 i AT-25 zgodne z dowodami (739627de81c28127018f6d79883524c405fc19b5, 9d968947839e5c04d0c4df82ba1a814540024e48). Odczyt AGENTS, standardów, planu globalnego, inwentaryzacji i rejestrów; odrębny plan lokalny AT nieodnaleziony.

## Odbiór matematyczny
Teoria 8/8 sekcji, 11 proof (w tym statusy), procedura 2+1; pięć jawnych przykładów, rachunki w tekście i objaśnienia rysunków, procedura 1+1. Pokrycie i zachowanie czystych odczytów dokumentują:
- audits/algebraic_topology/2026-12-07-AT-26-repair-01-sections-01-06.md
- audits/algebraic_topology/2026-12-07-AT-26-repair-02-stabilization-01.md
- audits/algebraic_topology/2026-12-07-AT-26-stabilization-01-part-02.md
- audits/algebraic_topology/2026-12-07-AT-26-stabilization-01-part-03.md
- audits/algebraic_topology/2026-12-07-AT-26-stabilization-01-close-02-part-01.md
- audits/algebraic_topology/2026-12-07-AT-26-stabilization-02-part-02-skeptical-01.md
- audits/algebraic_topology/2026-12-07-AT-26-theory-close-examples-clean-01.md
- audits/algebraic_topology/2026-12-07-AT-26-examples-clean-close.md
- audits/algebraic_topology/2026-12-07-AT-26-examples-skeptical-technical-start.md
- audits/algebraic_topology/2026-12-07-AT-26-technical-01.md
Korekta wyłącznie językowa 821ef7a → e400073467d347c92666a17b18b89b0753eeac8e w uwadze o skręceniu Tate'a nie zmienia wzorów, dowodów, przykładów ani odsyłaczy. Nie powtarzano od podstaw rachunków. Rachunkowe testy regresji wykonano w ramach CI, nie jako dodatkowy audyt matematyczny.

## Archiwum i zależności
Odczytano archiwalny rozdział XV monolitu sources/pl/topologia_algebraiczna(2).tex (16aec93ec6786de10d559621e77489b2c71d25fa); zestawiono osiem sekcji, 18 historycznych jednostek, 11 dowodów, 12 etykiet i diagram. Wszystkie jednostki mają odpowiedniki, a historyczny TikZ zachowano znak w znak. Zmiany matematyczne są udokumentowane w raportach naprawczych i stabilizacyjnych: płaski transport, torsja i koneksja, polaryzacja przez rozkład Lefschetza, znak przecięcia, algebraiczne porównanie koneksji, niezależność okresów bez cyklu logicznego, krotność transwekcji, warunki monodromii i LMHS. Porównanie zakresów i argumentów potwierdza zachowanie wyników z uzasadnionymi doprecyzowaniami; nie jest ponownym audytem historycznych błędnych sformułowań. Aktualne 15 etykiet, 11 różnych celów odsyłaczy. Bibliografia według technical-01.
Resolver aplikacji: run 47846320291, job 146725627813: 716 dokumentów, 17866 etykiet, 0 brakujących nazw, 0 nierozwiązanych wystąpień, 0 niejednoznacznych wystąpień i 0 kolizji w obrębie skryptu. DG nadal niepełny (oddzielna kwestia zakresu importu).

## Końcowy odbiór techniczny
- CI 47846320418 PASS, job 146722923644, artefakt 16071404581, ZIP 3266736 bajtów. Trzy przebiegi LaTeX, pass2.sha256 = pass3.sha256. Końcowy log: brak Overfull hbox, niezdefiniowanych odsyłaczy, Missing character, ostrzeżeń o konieczności ponownego przebiegu. Synchronizacja stylu listingów PASS.
- PDF 435 stron, AT-26 s.423–435. Porównano render wszystkich 13 stron ze wcześniej obejrzanym artefaktem 16072345176: strony 423–433 identyczne pikselowo przy skali 1,5; s.434–435 zmienione i ponownie obejrzane, bez obcięć, kolizji i brakujących znaków. Oba listingi i wcześniejszy diagram niezmienione; diagram filtracji wag czytelny. Ostatnia strona częściowo wypełniona, nie pusta.
- Notacja 47846320306 PASS, terminologia 47846320322 PASS. Regresje AT-25–26 21/21 PASS w jobie 146725627813, także dawny FAIL test_balanced_latex_and_no_external_resources. Oba wykresy AT-26 (okresy i monodromia Legendre'a) zarejestrowane w preview.js i at-figures.js, dopasowanie do listingów def tau(x) i def monodromy(n), zakresy parametrów i objaśnienia zgodne. Ręczne uruchomienie w przeglądarce nie wykonane; odbiór przeglądarkowy pozostaje odrębny, jak dla AT-25.
- Globalny AT 47846320353 FAIL: 198 błędów użycia mapa w AT-12 i AT-14 oraz 6 ostrzeżeń (brak ostrzeżenia AT-26). AT-DG-AG 47846320304 FAIL. Aplikacja: w jobie 146725627813 1419 testów, 30 FAIL i 12 SKIP; żaden FAIL z test_topology_chapters_25_26. Windows i reader-ui w toku w chwili odczytu. Nie osłabiano bramek. Nie deklarujemy globalnego odbioru książki ani aplikacji.

## Decyzja
Formalne lokalne E3 i DG-01 na blobie e400073467d347c92666a17b18b89b0753eeac8e, według tej samej granicy odbioru co AT-25. Globalne CI, globalny audyt spójności i ręczny odbiór przeglądarkowy pozostają odrębnymi zadaniami. Następnie AT-27: audyt naprawczy w partiach 4–6 sekcji.
