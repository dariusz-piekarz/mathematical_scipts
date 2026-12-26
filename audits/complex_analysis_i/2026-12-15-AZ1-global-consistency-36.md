# AZ I — przyrostowy odbiór spójności S, 36 aktywnych rozdziałów

15.12.2026. Baza odczytu 940471507d9ce933db8f2241829d966353e95ffd (9548 wpisów, truncated=false). PR #71 scalony d8ef8bc85a500bf0c6843a4965800a97199a2f4a. Blob AZ1-36 1e646c4b27adfb1de2d23f45969f8b704c361a0d.

## Zakres i zachowanie świadectw

- Master, katalog, manifest i cztery rejestry: zgodna kolejność 36/36. Bloby w rejestrach E, DG i inwentaryzacji zgodne z aktualnym drzewem 36/36.
- 378 wcześniejszych przypisań S: 343 zgodne, 35 różnic wyłącznie master (7ac90714ec1df59072953c05566dc7db5e9cb94f -> 6c937d73db89de5068a3908d726ba513c86fdbc4). Usunięcie jednego input AZ1-36 odtwarza poprzedni master bajtowo. Brak innych rozbieżności.
- AZ1-36: 17 etykiet, 28 lokalnych odsyłaczy (bez odsyłaczy w przód), 34 atlasref (17 różnych kwalifikowanych celów). Dziewięć jawnych plików właścicieli odczytano: wszystkie bloby zgodne z final-scope, 17/17 celów jednoznacznych, brak kolizji etykiet i bezpośrednich odsyłaczy zwrotnych do AZ1-36; odsyłacze AZ I prowadzą do wcześniejszych pozycji. Dziewięć niejawnych blobów zgodnych z preflight w aktualnym drzewie. Nie jest to dowód kompletności ani acykliczności globalnego grafu niejawnego.
- AM2-05 zachowuje skalarną teorię iloczynów, AZ1-36 teorię holomorficzną, czynniki kanoniczne i realizację efektywnych dzielników. AZ1-35 właściciel wyczerpania Rungego. Krotności, rozkłady lokalne i logarytm wykorzystują AZ1-09/07; AM2-35 nie jest używany. Archiwalny materiał o dzielnikach i Mittag-Lefflerze na krzywych nie konkuruje z zakresem AZ1-36; rozliczyć w AZ1-37. Zachowano preflight i raporty 2+1, bez powtarzania dowodów. Nie awansowano statusów GT-07, LST-05, AA-01. Pełny skan historii Git pozostaje otwarty.

## Przypisania AZ1-36 (19, w tym master)

- `chapters/pl/mathematical_analysis_ii/05-iloczyny-nieskonczone.tex`: `a1569fa962b101008294c753851b3e89e5e78db9`
- `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex`: `99a844b81bb8d224104e155350ca3988dcb67e85`
- `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex`: `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0`
- `chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex`: `6a7235de1819226b60878f91af8cbda40b2aefe2`
- `chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex`: `6222a5802e34522ed653c221130382be4ec78243`
- `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex`: `0d5943891f4f73a96bde6b81d0f84c0c32684ed4`
- `chapters/pl/complex_analysis_i/09-analitycznosc.tex`: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`
- `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex`: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`
- `chapters/pl/complex_analysis_i/35-aproksymacja-holomorficzna.tex`: `77600e9a5edabf27eb4a0bfd8ee4fd0dfa71ad0c`
- `books/pl/complex_analysis_i.tex`: `6c937d73db89de5068a3908d726ba513c86fdbc4`
- `chapters/pl/mathematical_analysis_i/06-ciagi-w-przestrzeniach-metrycznych.tex`: `75ac24ce5853af095b9d074e0860915ea283077e`
- `chapters/pl/mathematical_analysis_i/07-podciagi-ciagi-cauchyego-i-zupelnosc.tex`: `9fe0ffef4840bb26fa5191a8fd6c976ec5a6d7b8`
- `chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex`: `4b9c0d0e64d07e895df55dee35619bfa91183783`
- `chapters/pl/mathematical_analysis_i/15-funkcje-ciagle.tex`: `157d722f4814c0f2406340842e287a1b4643c05e`
- `chapters/pl/mathematical_analysis_i/18-ciagi-i-szeregi-funkcyjne.tex`: `fb727712c1894027040752ae8fe8dcfe1d577796`
- `chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex`: `18657333469cfc952e6b459c653db0bad836dc40`
- `chapters/pl/general_topology/07-zwartosc.tex`: `68938a73015cb1857de29369f0d6939d0420fb18`
- `chapters/pl/logic_and_set_theory/05-relacje-rownowaznosci-i-zbiory-ilorazowe.tex`: `581ac4c4921ccc5f55feb286c1b757e88698fc9d`
- `chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex`: `21bcc5baacf3af094ee75e096a953b20a2dea58a`

## Formalizacja

Zachowano CI/PDF 49561657401 (516 stron, artefakt 16891960319), manifest 49561657183, resolver zakresowy 49561657479 oraz formalne E3/DG-01 z AZ1-36-final-scope. W zakresie przyrostu nie wykryto nowego defektu. S 36/36 zakresowo. Zapis wyłącznie raportu, planu i kanonicznego S. Bez zmian matematyki, bez ponawiania E3/DG-01 i kompilacji. Pełny końcowy odbiór po uzgodnionych 50 rozdziałach.
