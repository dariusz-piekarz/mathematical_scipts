# DT-23 — kontrola wizualna i korekta techniczna, 04.12.2026

CI 47347945977 (job 145092470880), commit 584316242a62a1624248a5623f9bd35859d4cc0b: PASS wszystkich kroków, w tym AF i DT-01–23, diagnostyki i archiwizacji. Bramka notacji 47347945956 PASS. Artefakt 15848626215: pobrano dt23_audit.pdf i log. PDF 216 stron; DT-23 na s. 198–216. Brak wskazanych błędów LaTeX i overfull hbox w logu. Render i odczyt miniatur wszystkich 19 stron: s. 198–202 lokalizacja i podstawowe własności, 203–207 przykłady, zmiana współrzędnych i konormalne, 208–212 konstrukcja iloczynu, 213–215 przykłady i wartości brzegowe. Rysunki na s. 204 i 213 z podpisami poprawnie złożone, ostatni na s. 215 z podpisem samotnie na s. 216. To defekt techniczny mimo PASS kompilacji.

## Korekta i równoważność
Blob przed 52ebb4595399912f03b7ca47df1f9b432d143c88, po 703b8352dcbf1393f36e2a4402c6f129c14b2ff1. Wyłącznie ostatni blok rysunku: zamiana center na niełamliwy minipage z centering, skala TikZ 0.75 i lokalne odstępy. Zachowano wszystkie ścieżki, współrzędne, etykiety, tekst podpisu, treść matematyczną, dowody, przykłady i odsyłacze. Programowo odwrócono dokładnie trzy zamiany i uzyskano identyczną całą treść źródła sprzed korekty. Zależności matematyczne zgodne z 2+1, bez zmian. Zgodnie z AGENTS.md nie zerujemy stabilizacji, zachowujemy historię oryginalnego bloba i potwierdzamy równoważność na nowym. Wymagany aktualny PASS CI i kontrola finalnego PDF. E3 jeszcze nie nadano.

## Zależności
chapters/pl/distribution_theory/01-przestrzenie-funkcji-gladkich-i-schwartza.tex: 4ffef9134b31be75daf4d26c07d4baf70ab90448
chapters/pl/distribution_theory/02-funkcje-testowe-i-scisle-granice-induktywne.tex: 641eb73f55994c6fb71fad389a2997d3c8ccc1de
chapters/pl/distribution_theory/03-przestrzen-dystrybucji-i-topologie.tex: 332c62d9eccd6b590c69242f6033b953fbb997bd
chapters/pl/distribution_theory/04-lokalnosc-nosniki-i-przedluzanie.tex: 90721ae4092ec7edfd0bc8b90232f71d176464e5
chapters/pl/distribution_theory/05-pochodne-dystrybucyjne-i-transpozycja-operatorow.tex: c6c6a4acd43aa160438236599faceab0bbe95bad
chapters/pl/distribution_theory/06-dystrybucje-o-zwartym-nosniku.tex: e3b0e34782710d3ab3c32b024c2680459382dbc4
chapters/pl/distribution_theory/07-splot-dystrybucji-i-regularyzacja.tex: 3a7c49fb086bc2ff9da2e3e8923991fc1e294087
chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex: 19604981bfd7bdb9f377169abf13b134244628d9
chapters/pl/distribution_theory/10-dystrybucje-temperowane-i-fourier.tex: c404a71c4f029968538eab07a92fd5a4ef14516e
chapters/pl/distribution_theory/16-transformata-dystrybucji-o-zwartym-nosniku.tex: d165f9fbe2b766891a19e01333d1a4c114ea65b1
chapters/pl/distribution_theory/22-dystrybucje-na-rozmaitosciach.tex: 53b560518e54d33d10a044086330201a76d402e4
