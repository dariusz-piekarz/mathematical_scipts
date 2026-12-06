# AT-21 — odbiór techniczny i formalny E3/DG-01 (2026-12-06)

Źródło: chapters/pl/algebraic_topology/21-indeks-pol-wektorowych-i-twierdzenie-poincarego-hopfa-z-brzegi.tex, blob bb002b19ebc2e7ad12bf5e410555a754394c85e4. Zależności merytoryczne, zgodne z odczytami 2+1:
- chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex: 739627de81c28127018f6d79883524c405fc19b5
- chapters/pl/algebraic_topology/18-homologia-morse-a-od-punktow-krytycznych-do-homologii-singular.tex: dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328
- chapters/pl/algebraic_topology/19-stopien-indeks-punktu-stalego-i-twierdzenie-lefschetza.tex: 3dff6b75494b2586fa14b30387a00c6f3881d2ff
- chapters/pl/differential_geometry_and_topology/13-geodezyjne-odwzorowanie-wykladnicze-i-zupelnosc.tex: b4b63a78e859a905f7fb728a2bc930c16c8afc87
- chapters/pl/differential_geometry_and_topology/15-twierdzenie-sarda-i-transwersalnosc.tex: 40ffa495e4fb898f11b031f73d6390667291f5d7
- chapters/pl/differential_geometry_and_topology/16-zanurzenia-i-otoczenia-podrozmaitosci.tex: 05d1387d7a72b8376d9bed945b36e469bd276824

## Dowody merytoryczne
Pełne pokrycie 6 dowodów, 8 środowisk przykładów i interaktywnej rodziny, 15 etykiet, 35 odsyłaczy. Zachowano zakres niezmieniony z raportów stabilization-completion i skeptical-repair-01; poprawione trzy fragmenty otrzymały dwa czyste odczyty (post-skeptical-stabilization-01 i -02) oraz odrębne sceptyczne potwierdzenie (post-skeptical-confirmation). Wszystkie raporty z 2026-12-06 dla AT-21. Nie wykonywano powtórnego audytu treści.

## Odbiór techniczny
- CI 47704874760, commit 6a95f83364371533f90dffa03f79408a0b09c7c2: oba zadania PASS. Job 146256993676: 95 preambuł, 0 nieaktualnych; 16 ukierunkowanych testów PASS; wykonanie oryginalnego listingu z rzeczywistym ipywidgets FloatSlider i matplotlib w trybie Agg, 31 wartości i klatek PASS. Sprawdzono składowe pola, normalne, okrąg zer i skalę. Nie jest to test przeglądarkowy. Job 146256993894: potrójna kompilacja, stabilne odsyłacze, brak overfull hbox, artefakt 16009843919. Bramka notacji i terminologii 47704874736 PASS.
- CI porównawcze AT–DG 47696116412 PASS. Regresje AT-21–22 i AT-21/DG-17 na Linux i Windows potwierdzone w logach 47704421899; 10 naprawionych niepowodzeń usunięto.
- Oględziny 9 stron AT-21 (347–355) PDF z artefaktu 16007710192, CI 47696137785, commit 0d95cee9c40e2f5045ee2bb575a1fa449ac198cf: PASS, dokument 374 strony. Porównanie GitHub między tym commitem a 6a95f83364371533f90dffa03f79408a0b09c7c2 (70 commitów) wykazało brak zmian źródeł i wejść kompilacji AT; zmieniono jedynie workflow AT, jego test i raporty, rejestry oraz niezwiązane źródła AL i szkic ALG. Porównanie od 6a95f83364371533f90dffa03f79408a0b09c7c2 do aktualnej sprawdzonej migawki f5b79faf0a1c5beac9bfae8bc5baf70458529658: tylko raporty i zmiany AL-19–20 oraz plan AL. Oględziny zachowują ważność, nie powtórzono ich dla identycznych wejść. 
- Pełna aplikacja 47704421899: 30 niepowodzeń spoza dwóch modułów AT-21, globalny AT 47704421948 FAIL. Te usterki nie są akceptowane jako PASS całej biblioteki; pozostają do naprawy przez właścicieli zakresów i globalnego odbioru.

## Decyzja
Odbiór lokalny AT-21: E3 i DG-01, na powyższym blobie, na podstawie merytorycznego 2+1 i potwierdzonych technicznych bramek właściwych rozdziałowi (analogicznie do AT-20). Globalny odbiór AT pozostaje otwarty. Nie zmieniano TeX, rysunków ani przykładów. Następny zakres AT-22.
