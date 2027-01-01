# DG4-05 — izolowany odbiór techniczny i przekazanie centralne

Data: 01.01.2027, etap 114. Snapshot wejścia: `94ad4ca4ae57145892055b505c8710eeba40f807`.
Kandydat: [DG4-05](DG4-05-kandydat-dirac-i-indeks.tex), blob `7a068fc896348b25129a25b09a16d33fa66d7b47` (1104 wiersze), identyczny z etapem 113. Nie zmieniano źródła ani jego zależności.

## Zakres odbioru i odtworzenie

Zachowano [odczyt E3/DG-01](DG4-05-E3-DG01-2027-01-01.md) z etapu 112 oraz [DK-01](DG4-05-DK01-2027-01-01.md) z etapu 113 (39/39 jednostek R3 i 39/39 S3, lokalna rewalidacja delty). Nie powtarzano tych audytów. Odbiór jest lokalny autorski, nie niezależną recenzją ludzką.

Wejścia:

- `books/pl/differential_geometry_and_topology.tex`: `032f7312468b17391d7219f6505833eb9cdaa47d`. Użyto autentycznej preambuły do włącznie pierwszego `\begin{document}`; babel ma już opcję `provide=*`, bez korekty preambuły.
- `latex/pl/code-listings.tex`: `272631f441b09f5b53048026970490ebcef0d39d`. Wspólny blok listingu zgodny z wstawionym w masterze.
- `books/pl/linear_algebra.tex`: `d8209f5c1cca96c4ae4614b8e022e725bc6acb0c`. Do izolacji przyjęto istniejący mechanizm tekstowy `\providecommand{\atlasref}[2]{#2}`, **nie** produkcyjny resolver.
- Kandydat zapisany byte-for-byte jako `candidate-source.tex`; sprawdzono jego Git blob po kompilacji.

Do preambuły DG dopisano wyłącznie:
```tex
\providecommand{\atlasref}[2]{#2}
\setcounter{chapter}{4}
\input{candidate-source.tex}
\end{document}
```
Zastosowano pdfTeX 1.40.26 (TeX Live), lokalne pliki formatu i mapy fontów `tex-config/pdflatex.fmt`, `tex-config/pdftex.map` z poprzedniego odbioru na tej samej instalacji. W izolowanym katalogu roboczym:
```sh
export TEXMF="{/usr/share/texlive/texmf-dist/,/usr/share/texmf,/etc/texmf,/var/lib/texmf}"
export TEXFORMATS="$PWD/tex-config:"
export TEXFONTMAPS="$PWD/tex-config:"
latexmk -pdf -g -halt-on-error -interaction=nonstopmode -file-line-error candidate.tex
pdftoppm -r 120 -png candidate.pdf pages/p
```

## Wyniki techniczne

| Kontrola | Wynik |
|---|---|
| latexmk, dwa przebiegi pdfLaTeX | PASS, kod 0, wszystkie cele aktualne |
| Końcowy log: błędy, ostrzeżenia, overfull/underfull, brakujące znaki i niezdefiniowane odsyłacze | 0 |
| PDF | 11 stron A4, 362951 bajtów |
| Etykiety AUX | 15/15 zgodnych ze źródłem, bez duplikatów |
| Odsyłacze lokalne | 13/13, 13 adnotacji named link, wszystkie nazwy obecne w AUX i słowniku celów PDF, zgodne numery stron |
| Tekst PDF | 11/11 stron z tekstem, 0 znaków zastępczych, ?? i bloków tekstowych poza stroną |
| Odczyt wizualny | 11/11 stron, 1/1 TikZ (str. 2), bez ucięć i kolizji; wzory, nagłówki, numeracja i strzałki czytelne |
| Linki bibliograficzne | 4 adnotacje URI, 2 różne adresy URL, w tym jeden link przełamany; kontrola zapisu w PDF, nie dostępności sieciowej |

Odczyt wizualny obejmuje w szczególności schemat parowania dodatnich przestrzeni własnych McKeana–Singera, gradacje, kroki 1–6 dowodu lokalnego wzoru indeksowego, wzory (5.1)–(5.7), dwie sekcje i bibliografię na końcu. Strony 5–8 skontrolowano osobno ze względu na wielostopniowy argument Mehlera i Getzlera, a 9–11 ze względu na argument sygnatury i rachunek klas w wymiarze osiem.

Sumy SHA-256 artefaktów roboczych (identyfikacja konkretnego przebiegu, nie deklaracja deterministycznego PDF):
```
2f6929fa1c5b4bae9075668e855feaaa1da2c97ed46e789111eafa3f45a7948d  candidate.pdf
360d0bdaa18de9178dca5c5d746b9c47e2d513591f79f9567fc60cbad945aa3a  candidate.aux
b0741902d19bb590d860475977d15f3488e3cf486d21245a8a976c7031791f28  candidate.log
3b18bc3f7985f4e644d210da88490f91af0e6a51aff047aae854d77c069922ec  candidate.fls
870cb9829aa67262481aa00b385dbbbedc2accf9ed1a9a524523bf440f4cb452  candidate.tex
```
Pomocniczy PDF nie jest wydaniem tomu i nie jest publikowany w repozytorium.

## Zależności i status produkcyjny

Ponownie sprawdzono 9/9 kwalifikowanych wystąpień i 5/5 blobów zależności; każda wskazana etykieta występuje dokładnie raz w odczytanym źródle:

| Kwalifikowany cel | Właściciel/źródło | Status źródłowy |
|---|---|---|
| `DG4-08::thm:hodge-asd-index` | `b0a59202372a419ed869e2b4fe341b055310c229` | fizyczny kandydat |
| `DG-15::prop:hodge-symbol` | R28 `1e39f9c86340a5aa8259f8a8635ee278db8bf2cc` | archiwalny |
| `LA-27::ch:lin31-spinory` | `a9707a48758aed713e8fb96018e9d0701cd6ee62` | fizyczny |
| `LA-27::prop:lin31-spin-chiral` | LA-27 jak wyżej | fizyczny |
| `DG-14::prz:euler-p1-CW-26` | R27 `e4685386ab2ad555ad4c175cb2ab6d864d59296d` | archiwalny |
| `LA-27::prz:lin31-spin2` | LA-27 jak wyżej | fizyczny |
| `DG-14::ch:chern-weil` | R27 jak wyżej | archiwalny |
| `DG-16::cor:dirac-dodatni-scalar` | R28 jak wyżej | archiwalny |
| `DG4-01::eq:hodge-signature` | `2dec6bac83201eb9cbf8d5266a86d445d6e88f27` | fizyczny kandydat |

Cztery cele archiwalne (DG-14 ×2, DG-15 ×1, DG-16 ×1) pozostają po stronie właściciela podstawowego DG zgodnie z etapem 106. Fizyczna obecność celów nie oznacza produkcyjnego rozstrzygnięcia resolvera.

Katalog `catalog/books.json` (blob `da550864725f4c023c3e1c8a8bfa89b7f0077ed1`) nie zawiera aktywnego DG4. W snapshotcie brak dedykowanego workflow DG4; odczyt `global-geometry-topology-audit.yml` i `global-geometry-topology-structure.yml` wskazuje na istniejące tomy i audyt przekrojowy; historyczne `graph-and-knot-gw28.yml`, `gw29.yml` i `gw30.yml` dotyczą starych rozdziałów GW, a nie tego kandydata. Nie uruchamiano ich jako substytutu właściwej bramki.

**Wynik: PASS izolowanego odbioru technicznego DG4-05.** Kandydat zamrożony roboczo dla integracji centralnej: produkcyjny resolver, regresja po aktywacji, właściwa bramka CI, PDF całego tomu i formalne statusy E3/DG-01 pozostają otwarte. Zachować udokumentowane dowody merytoryczne, rewalidować wyłącznie zmienione wejścia. Bez aktywacji, zmian mapy etapu 98 i formalnych rejestrów.

Następnie: etap 115 — audyt naprawczy DG4-07 na istniejącym źródle; DG4-08 osobno.
