# DG4-07 — izolowany odbiór techniczny i przekazanie centralne

Data: 02.01.2027, etap 118. Migawka wejściowa ITER6: `205d177a710c35bce1fa7e2c21a21f01fb33de23`.
Kandydat: [DG4-07](DG4-07-kandydat-polaczenia-energia-i-instantony.tex), blob `f7001f4a59fc51d0ebb03823a7788af101a5c1ad` (761 wierszy), identyczny z etapem 117. Nie zmieniano źródła ani jego zależności.

## Zakres odbioru i odtworzenie

Zachowano [wspólny E3/DG-01](DG4-07-E3-DG01-2027-01-02.md) z etapu 116 oraz [DK-01](DG4-07-DK01-2027-01-02.md) z etapu 117 (R3 34/34 i S3 34/34, lokalny odczyt zmienionych jednostek; commit `169b8c34d851aa9cfa1738c80370b129e0048e3a`). Nie ponawiano odczytów matematycznych ani wcześniejszych asercji. Odbiór jest izolowany i autorski, nie niezależną recenzją ludzką.

Wejścia:

- `books/pl/differential_geometry_and_topology.tex`: `032f7312468b17391d7219f6505833eb9cdaa47d`. Preambuła DG, bez zmian, z opcją babel `provide=*`.
- `latex/pl/code-listings.tex`: `272631f441b09f5b53048026970490ebcef0d39d`, wspólny blok listingu.
- `books/pl/linear_algebra.tex`: `d8209f5c1cca96c4ae4614b8e022e725bc6acb0c`, istniejący tekstowy fallback atlasref, nie produkcyjny resolver.
- Kandydat zapisany byte-for-byte jako `candidate-source.tex`; zgodność Git blob potwierdzona przed i po kompilacji.

Do niezmienionej preambuły DG (przed pierwszym begin document) dopisano tylko:

```tex
\providecommand{\atlasref}[2]{#2}
\begin{document}
\setcounter{chapter}{6}
\input{candidate-source.tex}
\end{document}
```

pdfTeX 1.40.26 (TeX Live), lokalne pliki formatu i mapy fontów z etapu 114, ta sama instalacja. W izolowanym katalogu roboczym:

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
| latexmk, dwa przebiegi pdfLaTeX | PASS, kod 0, cele aktualne |
| Końcowy log: błędy LaTeX, ostrzeżenia, overfull/underfull, brakujące znaki i niezdefiniowane odsyłacze | 0 |
| PDF | 8 stron A4, 267132 bajty |
| Etykiety AUX | 10/10 zgodnych ze źródłem, bez duplikatów; wszystkie cele istnieją w PDF i wskazują właściwe strony |
| Odsyłacze lokalne | 4/4; 4 adnotacje named link, oczekiwane cele i numery stron zgodne z AUX |
| Tekst PDF | 8/8 stron z tekstem, 0 znaków zastępczych, ?? i bloków tekstowych poza stroną; prostokąty linków wewnątrz strony |
| Odczyt wizualny | 8/8 stron, bez obcięć i kolizji; poprawna numeracja i czytelne wzory; brak TikZ |
| Link bibliograficzny | 1 adnotacja URI do pracy BPST; sprawdzony zapis w PDF, nie dostępność sieciowa |

Przegląd stron po **ostatecznym** przebiegu, render 120 dpi: str. 1–2 (forma główna, iloczyn form, krzywizna i cechowanie), 3 (definicja ASD, lokalny przykład, energia), 4 (wariacja, formalne sprzężenie), 5 (klasy i stwierdzenie o energii), 6 (dowód, kwaterniony i krzywizna BPST), 7 (norma, całki oraz sklejanie), 8 (druga mapa, metryka, liczba Cherna i odsyłacz bibliograficzny). Wszystkie wzory i nagłówki pozostają w obszarze strony, bez brakujących symboli. Zweryfikowano wizualnie także odsyłacze (7.1), (7.2), 7.1.2 i 7.2.1.

Sumy SHA-256 artefaktów roboczych (identyfikacja konkretnego przebiegu, nie deklaracja deterministycznego PDF):

```
67d13f29a99807ea676ff8003794448e46993f9361325e280237b2e0f909222a  candidate.pdf
302f48e54c4083cdd28b887d4da557059c6fc8b6fb8f3e1ac2ecc1da5bfea3c1  candidate.aux
822a4b84e0a3a2d502b11574a56f6391ea490eee40de1d900880bed1ec9a135c  candidate.log
b5ae999159978e19819fdc8da88b952675675b1fe4964724210a76c80c9d35f2  candidate.fls
584a426d84475f9b40af3e9632f8d437f666ba72d4458d8b372aa89b77bcc93a  candidate.tex
```

Pomocniczy PDF nie jest wydaniem tomu i nie jest publikowany w repozytorium.

## Zależności i status produkcyjny

9/9 kwalifikowanych wystąpień, 8/8 unikatowych blobów zależności identycznych z etapem 117; każda wskazana etykieta występuje dokładnie raz w źródle:

| Cel kwalifikowany | Blob źródła | Status źródłowy |
|---|---|---|
| `DG4-01::sec:hodge-four-manifolds` | `2dec6bac83201eb9cbf8d5266a86d445d6e88f27` | fizyczny kandydat |
| `LA-27::sec:lin31-struktura-spinowa` | `a9707a48758aed713e8fb96018e9d0701cd6ee62` | fizyczny |
| `GLR-01::glr:thm:ortogonalna-unitarna` | `d20341e4966ecfae714cda865aba909716e3f601` | fizyczny |
| `GLR-02::glr:ex:nawias-macierze` | `c91820801ff64bdadbde562bc3f93a3a194f60f5` | fizyczny |
| `DG-12::ch:koneksje` | `f48e3bf423b972633da5ea1c541e955cacf11a0c` | fizyczny |
| `DG4-01::sec:hodge-four-manifolds` | `2dec6bac83201eb9cbf8d5266a86d445d6e88f27` | fizyczny kandydat |
| `TOP-11::sec:klasy-char-16` | `86ce39eb155ae126f3da4c4a03d806e0618a2f0a` | fizyczny |
| `DG-14::thm:chern-weil-26` | `e4685386ab2ad555ad4c175cb2ab6d864d59296d` | archiwalne R27, resolver otwarty |
| `AA-26::aa:st:binary-quaternions` | `29434f168b60212bce0ec56c4c25914a075053c3` | fizyczny |

11/11 zachowanych przychodzących odsyłaczy źródłowo: TD4-07 (3), TD4-08 (1), DG4-08 (7); ich bloby są identyczne z etapem 117: odpowiednio `9806ce8fa982dc658671823d89bfcf7762fab04a`, `527eb18557a3a9dbe9d0cda2413afaaca801701d`, `b0a59202372a419ed869e2b4fe341b055310c229`. Jedna zależność archiwalna DG-14 (R27) pozostaje po stronie właściciela podstawowego DG.

Katalog `catalog/books.json` (blob `adbe1e96485b72fa369d2964abbd3b86ae21b369`) nie zawiera aktywnego DG4, a w spisie 337 plików workflow brak dedykowanego workflow DG4. Odczyt `global-geometry-topology-audit.yml` i `global-geometry-topology-structure.yml` potwierdza istniejący przekrojowy zakres AT–DG–AG, nie bramkę dla nieaktywowanego kandydata DG4. Nie uruchamiano tych workflow jako substytutu produkcyjnego odbioru.

**Wynik: PASS izolowanego odbioru technicznego DG4-07.** Zamrożenie robocze i przekazanie centralne do produkcyjnego resolvera, regresji po aktywacji, właściwego CI/PDF i formalnych statusów E3/DG-01. Zachować udokumentowane dowody merytoryczne, rewalidować wyłącznie zmienione wejścia. Bez aktywacji, zmian mapy etapu 98 i formalnych rejestrów.

Następnie: etap 119 — audyt naprawczy DG4-08 (przestrzenie moduli ASD) na istniejącym kandydacie, osobno.
