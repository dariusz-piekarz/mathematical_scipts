# DT-23 — końcowy odbiór techniczny i E3, 04.12.2026

Źródło: chapters/pl/distribution_theory/23-zbiory-falowe.tex, blob 703b8352dcbf1393f36e2a4402c6f129c14b2ff1. Matematyczne 2+1 na blobie 52ebb4595399912f03b7ca47df1f9b432d143c88: [pierwsza stabilizacja](distribution_theory_ch23_stabilization_1_2026-12-04.md), [druga](distribution_theory_ch23_stabilization_2_2026-12-04.md), [sceptyczne potwierdzenie](distribution_theory_ch23_skeptical_2026-12-04.md). [Korekta techniczna i równoważność](distribution_theory_ch23_layout_2026-12-04.md): wyłącznie skład ostatniego diagramu. Wszystkie 11 zależności zgodne, 45 wejść kompilacji porównanych między commitem CI i aktualną gałęzią, bez różnic w tym zakresie.

- Commit CI 5f0987f5e533f38e0b210fe9ba512f29539147d1. [CI DT-23](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/47348870304), job 145095702995: wszystkie kroki PASS, w tym AF i DT-01–23, diagnostyka logu i archiwizacja.
- Bramka notacji 47348870178 PASS, DT/HA 47348870126 PASS, terminologia 47348870257 PASS.
- Artefakt 15849221528: pobrano PDF i log. PDF 215 stron, DT-23 s. 198–215. Log bez niezdefiniowanych poleceń, odsyłaczy i cytowań, powielonych etykiet, overfull hbox, brakujących znaków, brakujących odsyłaczy AF i powielonych identyfikatorów.
- Kontrola wizualna wszystkich 18 stron po renderowaniu: 198–201 lokalizacja i projekcja, 202–205 podstawowe działania, przykłady, diagram hiperpłaszczyzny i faza niestacjonarna, 206–209 zmiana współrzędnych, gęstość na podrozmaitości i kryterium iloczynu, 210–213 regularyzacja, ograniczenie WF, przykład przecinających się osi i diagram sumy kowektorów, 214–215 wartości brzegowe oraz ostatni diagram. Brak widocznych obcięć, nakładania wzorów i brakujących znaków. Diagramy na 204, 213, 215 wraz z podpisami czytelne. Ostatni diagram i podpis na tej samej stronie 215, brak zbędnej strony 216.
- Odbiór obejmuje 16 dowodów, 9 przykładów i 3 diagramy. Bez nowych zmian źródłowych.
- Zakres DT-23, nie pełne CI wszystkich tomów; oddzielny workflow pełnego AF 47348870163 zakończył się failure, mimo PASS kompilacji AF w workflow DT-23. Testy aplikacji w toku przy sprawdzaniu.

**DT-23: 2+1 PASS, CI PASS, kontrola wizualna PASS, E3.**

## Zależności matematyczne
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
