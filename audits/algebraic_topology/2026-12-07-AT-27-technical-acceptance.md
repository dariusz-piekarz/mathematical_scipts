# AT-27 — lokalny odbiór techniczny E3 i DG-01
2026-12-07. Aktualny blob AT-27: 15298d86fdf559ffdc4be7a585cbbbab858287d7. Teoria 10/10 sekcji, 14 dowodów, 2+1; przykłady 9/9, 1+1. Raporty: 2026-12-07-AT-27-stabilization-01-complete.md, 2026-12-07-AT-27-stabilization-02-sections-01-06.md, 2026-12-07-AT-27-stabilization-02-and-skeptical-complete.md. Bez nowych korekt TeX.

## Technika
- CI pary AT-27–28 47856741764 PASS (job 146759641517, commit 29d496d0b7a119328258b4a20eb4f2a766c7056d, artefakt 16077055298); regresje i dwukrotna kompilacja, bramki odsyłaczy i Overfull hbox PASS.
- Globalny AT 47857963652 PASS (job 146763967692, commit 5e13ca605a32862e12f92d8b93e06d3c17769f98); 219 regresji PASS, pełna potrójna kompilacja PASS, skaner 0 błędów i 2 ostrzeżenia dotyczące terminologii w AT-08 (linie 696, 1528). Nie osłabiano bramek. Notacja i terminologia na 8229b00 PASS (47862716730, 47862716782).
- Pobrano artefakt globalny 16077801301. PDF pełnego tomu 475 stron, AT-27 strony fizyczne 438–449 (drukowane 437–448); obejrzano rendery wszystkich 12 stron, 2 listingi, rysunek i diagramy, bez dostrzeżonych obcięć lub kolizji. Ostatnia strona częściowo wypełniona. Nie ma nierozwiązanych odsyłaczy ani przepełnionych poziomych pól według CI.
- Wykonano oba listingi Python: cycle/stalk_dimensions dla 4 promieni, compact_arc dla 5 wartości R, 5 kontroli odwrotności stereograficznej; PASS. Integracja statyczna preview.js (dopasowanie def stalk_dimensions i def compact_arc) i at-figures.js (promień 0.05–1, R 0.5–10, wzory i dane paneli) zgodna. Ręczne uruchomienie przeglądarkowe pozostaje odrębne.
- Archiwum sources/pl/topologia_algebraiczna(2).tex blob 16aec93ec6786de10d559621e77489b2c71d25fa: potwierdzono dziesięć odpowiadających sekcji i 12 historycznych etykiet; aktualny rozdział ma 14 etykiet i 13 unikatowych celów zwykłych odsyłaczy według poprzedniej kontroli. Zależności AT-23 i AT-25 zgodne z odbiorem merytorycznym. Odsyłacze pełnego tomu potwierdzone przez CI. Nie wykonywano odrębnego pełnego porównania matematycznego archiwum ani aktualnego pełnego resolvera aplikacji.
- AT-DG-AG 47856741726 FAIL, niezależna kontrola proweniencji (job 146759641534, 0.249 zamiast >0.4); aplikacja globalna niepotwierdzona, ostatni wskazany run 47857963846 anulowany. Nie stanowi to globalnego odbioru aplikacji.

## Decyzja
Lokalny E3 i DG-01 dla aktualnego blobu AT-27 według granicy odbioru AT-26. Globalny resolver aplikacji, audyt AT-DG-AG oraz ręczny odbiór przeglądarkowy pozostają otwarte. Następnie AT-28: audyt naprawczy pierwszych 4–6 sekcji.
