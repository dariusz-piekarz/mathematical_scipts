# AZ1-36 — formalny odbiór zakresowy (15.12.2026)

- PR #71, head 89e0b555eb8607d63ddb2fccb28604af3f8bd480, rzeczywiście sprawdzony merge tree 5a4d598ae6c77ebf5c1ffe2de1b44a9d1d6fa1fa, baza 68df1a026b4dab0fa6ef83bc36340504b36fe8ea. Aktywny blob 1e646c4b27adfb1de2d23f45969f8b704c361a0d; zachowane 2+1, 16/16 jednostek R3/S3, 12/12 dowodów, 5/5 sekcji. Korekta wyłącznie składu.
- 49561657401 PASS; AZ1-01–36, shared-listings, stabilne AUX/TOC; manifest/migracje 49561657183 PASS.
- 49561657479 PASS; indeksy bazowy i kandydata, zakresowy gate bez blokad; 34 atlasref (17 celów), 28 lokalnych odsyłaczy, 17 etykiet; regresja resolvera zakresowego PASS. Nie jest to globalny odbiór wszystkich odsyłaczy. Artefakt 16890872052: books=AZ I, full=false, rtpc_required=false, changed_documents=AZ1-36, brak blokad terminologicznych i referencyjnych, brak nieindeksowanych suplementów. Nie zastępuje audytu grafu niejawnego.
- 516 stron; artefakt 16891960319; SHA256 2a2e306c56795c9932278e9d671c2fb56a7a199db42dd205933bf818df9194fc. Oględziny 14/14 stron poprzedniego PDF i ponowny odczyt strony 505; porównanie renderów 516/516: wyłącznie strona 505 zmieniona, bez overfull i niezdefiniowanych odsyłaczy w końcowym logu.
- E3 formalnie przyjęte w zakresie 0/0 samodzielnych przykładów; rachunki w dowodach objęte 2+1. DG-01 formalnie przyjęte dla wskazanego bloba. Globalne S nadal otwarte.
- Aktualna przypięta baza 8da23bf3dac2d32e4e7d899b4ede6287524ada98; przyrost od bazy sprawdzanej dotyczy wyłącznie RTPC-29. Cztery rejestry po odjęciu wpisu AZ1-36 i liczby rozdziałów inwentaryzacji identyczne strukturalnie z aktualną bazą. Jawni właściciele 9/9 zgodni z preflight; dziewięć niejawnych rozliczono w poprzednim odbiorze. Kwerenda pełnej historii pozostaje ograniczona.
- Bloby dziewięciu jawnych właścicieli:
  - `chapters/pl/mathematical_analysis_ii/05-iloczyny-nieskonczone.tex`: `a1569fa962b101008294c753851b3e89e5e78db9`
  - `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex`: `99a844b81bb8d224104e155350ca3988dcb67e85`
  - `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex`: `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0`
  - `chapters/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex`: `6a7235de1819226b60878f91af8cbda40b2aefe2`
  - `chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex`: `6222a5802e34522ed653c221130382be4ec78243`
  - `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex`: `0d5943891f4f73a96bde6b81d0f84c0c32684ed4`
  - `chapters/pl/complex_analysis_i/09-analitycznosc.tex`: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`
  - `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex`: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`
  - `chapters/pl/complex_analysis_i/35-aproksymacja-holomorficzna.tex`: `77600e9a5edabf27eb4a0bfd8ee4fd0dfa71ad0c`
