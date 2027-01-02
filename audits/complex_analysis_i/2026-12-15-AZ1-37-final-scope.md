# AZ1-37 — formalny odbiór zakresowy (15.12.2026)

- PR #76, head 473d564c78818e8552807d29e583ecf9b8467cfa; rzeczywiście sprawdzony merge tree f1ed2b8b2328d34e8d97db3834b295e9be6c2eed; baza CI b8426a2a235242fc8cc502b0acf147c7ff3a1694. Aktywny blob e8d4fdfb483b4feb7833b5ef88b1ee69b1172503. Zachowane 2+1, 15/15 jednostek R3/S3, 12/12 dowodów, 5/5 sekcji; dwie korekty terminologiczne rozliczone w integration-repair-01.md.
- 49599308001 PASS; AZ1-01–37, dedykowany ch37, shared-listings, stabilne AUX/TOC; manifest/migracje 49599307942 PASS. Routing tylko AZ I, RTPC validation skipped.
- 49599307988 PASS; indeksy bazowy i kandydata, zakresowy gate bez blokad; 22 atlasref (21 celów), 16 lokalnych odsyłaczy, 16 etykiet; regresja resolvera zakresowego PASS. Nie jest to globalny odbiór wszystkich odsyłaczy. Artefakt 16909001907, scoped-pr.json: full=false, books=AZ I, changed_documents=AZ1-37, references.passed=true, terminology.passed=true, blocking=[], unindexed_supplements=[], rtpc_required=false.
- 526 stron fizycznych; AZ1-37: strony drukowane 510–518 (518–526 fizyczne), oględziny 9/9 stron. Artefakt 16907623687; SHA256 2c012f9409e0088ff0f436e7d096a4b3d6b898ef5511f93ba467b1b30a4d7c17; stabilne AUX/TOC, brak overfull i niezdefiniowanych odsyłaczy w końcowym logu. Etykieta rozdziału w AUX: 37, strona 510. Oględziny miniatur wszystkich 9 stron rozdziału i poprzedzającej strony 509; bez widocznych problemów składu. Nie wykonywano porównania renderów poprzednich 517 stron.
- E3 formalnie przyjęte w zakresie 0/0 samodzielnych przykładów; rachunki w dowodach objęte 2+1. DG-01 formalnie przyjęte dla wskazanego bloba. Globalne S nadal otwarte.
- Aktualna przypięta baza b87eb2c4e46f117208ef4eb047b1e22def22287d; przyrost od bazy CI dotyczy tylko dokumentacji AT i RTPC (3 pliki), od pierwotnej bazy PR tylko dokumentacji AT i RTPC (4 pliki). Nie dotyczy źródeł, workflow ani rejestrów AZ I. Jawni właściciele 9/9 i 7 dodatkowych kontraktów z preflight: bloby zgodne 16/16. Pełny graf niejawny i pełna historia Git pozostają odrębne.

## Bloby zależności
- `chapters/pl/complex_analysis_i/09-analitycznosc.tex`: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`
- `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex`: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`
- `chapters/pl/complex_analysis_i/13-szeregi-laurenta.tex`: `94b44aa8876513d99ccc90cfa6c2c690ad460a47`
- `chapters/pl/complex_analysis_i/14-osobliwosci-izolowane.tex`: `83e42709cd35b5bf7ae58f3d12383da12ad61dbe`
- `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex`: `3069de24d94968db4b7f016c192c1badbea7f516`
- `chapters/pl/complex_analysis_i/35-aproksymacja-holomorficzna.tex`: `77600e9a5edabf27eb4a0bfd8ee4fd0dfa71ad0c`
- `chapters/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex`: `1e646c4b27adfb1de2d23f45969f8b704c361a0d`
- `chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex`: `add7183ff44a6b951818109fc2b00bd92425c367`
- `chapters/pl/abstract_algebra/16-moduly-homomorfizmy-ciagi-dokladne-i-moduly-rzutowe.tex`: `a814f9d6e56f33f7d7f580702c134fde3919cf07`
- `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex`: `99a844b81bb8d224104e155350ca3988dcb67e85`
- `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex`: `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0`
- `chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex`: `4b9c0d0e64d07e895df55dee35619bfa91183783`
- `chapters/pl/mathematical_analysis_i/15-funkcje-ciagle.tex`: `157d722f4814c0f2406340842e287a1b4643c05e`
- `chapters/pl/general_topology/07-zwartosc.tex`: `68938a73015cb1857de29369f0d6939d0420fb18`
- `chapters/pl/mathematical_analysis_i/18-ciagi-i-szeregi-funkcyjne.tex`: `fb727712c1894027040752ae8fe8dcfe1d577796`
- `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex`: `0d5943891f4f73a96bde6b81d0f84c0c32684ed4`
