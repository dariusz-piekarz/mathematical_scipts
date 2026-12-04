# AM2 — CI i odbiór wizualny AM2-01–03 (04.12.2026)

CI 47334380201, job 145046207689: wszystkie kroki zakończone sukcesem. Artefakt 15840638960, commit 2ab96769630117c4403e24d32663ae11de706771. PDF 426 stron. Raport am2_reader_figures.json: 40 rozdziałów, 82 rysunki, 82 PASS, zero błędów. W logu nie znaleziono overfull hbox, brakujących znaków, niezdefiniowanych odsyłaczy ani zduplikowanych etykiet; trzy ostrzeżenia underfull hbox. Porównanie blobów rozdziałów z rejestrem: 40/40 zgodnych z artefaktem oraz z gałęzią podczas kontroli.

Przejrzano render wszystkich stron PDF 9–30 (numeracja drukowana 2–23), w arkuszach po maksymalnie sześć stron, oraz wykonano ekstrakcję tekstu tych stron: brak ciągów ??. Nie stwierdzono widocznych obcięć, nakładania tekstu lub wzorów ani błędnego ułożenia rysunków. Strona PDF 22 (drukowana 15) zawiera krótką końcową uwagę AM2-02 i ma dużą pustą przestrzeń; uwaga typograficzna nie blokuje odbioru przykładów.

- AM2-01: PDF 9–15. Rysunki kul jednostkowych 2D i 3D, skład przykładów, listing. Lokalnie odtworzono kod listingu (pomijając wywołanie fig.show() w trybie headless); plik HTML został wygenerowany. Próba otwarcia lokalnego pliku w Chromium zablokowana przez konfigurację, próba renderowania treści nie potwierdziła inicjalizacji sceny WebGL w czasie testu. Interakcja nieodebrana; E3 nadal oczekuje.
- AM2-02: PDF 16–22. Łamana sum częściowych, wzory i wszystkie przykłady; brak listingów. Odbiór E3 po wcześniejszym 2+1 i potwierdzonym CI.
- AM2-03: PDF 23–30. Wykres sum częściowych szeregu naprzemiennego, wzory i przykłady; brak listingów. Odbiór E3 po wcześniejszym 2+1 i potwierdzonym CI.

Pozostałe 37 rozdziałów: CI potwierdzone dla zgodnych blobów, kontrola wizualna i ewentualne testy interakcji nie zostały jeszcze przeprowadzone. Nie przypisano im E3.
