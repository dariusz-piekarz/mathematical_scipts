# Audyt kontrolny skryptu NCL — rozdziały 09–10

Data: 2026-11-29. Gałąź robocza: `biblioteka-matematyczna-iteracja-6`.

## Dowody walidacji

- NCL CI: [46257315821](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46257315821), commit `01a9162dd0ebf2088423a7a6f080ece2fa89ca94`, zakończony sukcesem.
- Artefakt [15308368471](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46257315821/artifacts/15308368471), pobrany i sprawdzony: PDF 269 stron, log LaTeX.
- Cztery testy regresyjne NCL: sukces.
- Atlas: [46256924033](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46256924033), oba zadania zakończone sukcesem (indeks i testy, UI).
- W sprawdzonym PDF rozdział 9 obejmuje strony pliku 229–248 (drukowane 222–241), rozdział 10 strony pliku 249–269 (drukowane 242–262).
- Przegląd układu 41 stron przez miniatury wyrenderowane z PDF; dodatkowo pełny podgląd rysunków 9.1, 10.1 i 10.2 na stronach pliku 248, 251 i 258.
- Nie stwierdzono nachodzenia elementów, uciętych diagramów ani oczywistych błędów układu. Kontrola logu bez trafień dla niezdefiniowanych odsyłaczy, powielonych etykiet, brakujących znaków, przepełnionych poziomych pudełek i problemów z zakładkami.

## Zakres matematyczny i ograniczenia

Rozdział 9 obejmuje MLL, MALL, eksponenty, IMLL, eliminację cięcia, pełność IMLL, poprawność semantyki kategorialnej oraz sieci dowodowe. Dostateczność kryterium Danosa–Regniera jest przytoczona z literatury.

Rozdział 10 obejmuje kraty ortomodularne, projekcję Sasakiego, poprawność i pełność OL i OML, stany, operatory gęstości, kontekstowość, reprezentację krat, kraty rzutów oraz efekty. Pełne dowody twierdzeń Gleasona, Pirona, Solèra oraz części egzystencjalnej twierdzenia Wignera pozostają poza zakresem rozdziału; podano odsyłacze do literatury.

Status: **walidacja techniczna i wizualna rozdziałów 09–10 pozytywna dla wskazanego artefaktu**. Nie utożsamiamy wyniku CI ani kontroli układu z niezależnym formalnym sprawdzeniem wszystkich dowodów. Wspólny workflow logiki jest osobnym zadaniem; jego wynik należy sprawdzić dla aktualnej rewizji.

Nie rozszerzano zakresu o zadania do samodzielnego rozwiązania.

## Kontrola po poprawkach matematycznych

- Rewizja NCL: `210d7e1ab00c0dc2bb6d34fc6db2ed5ab9c9f39f`, [CI NCL 46258485853](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46258485853): 6/6 testów, kompilacja, kontrola końcowego logu i publikacja artefaktu — sukces.
- [Wspólny CI logiki 46258459987](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46258459987) i [Atlas 46258460013](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46258460013): sukces na rewizji `456c38855a597228a3744f7b59e29891ec733467` zawierającej ostatnie zmiany treści NCL. Następna zmiana dotyczyła testów NCL.
- [Najnowszy artefakt 15309521119](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46258485853/artifacts/15309521119): 269 stron, PDF 1738228 bajtów.
- Ponowny przegląd miniatur stron pliku 229–269 i powiększeń diagramów na stronach 248, 251 i 258: bez widocznych usterek układu. Kontrola pobranego logu nie wykazała wskazanych wyżej błędów.
- Kontrola matematyczna domknęła dowód przemienności par, usunęła zbędną hipotezę o ciele w twierdzeniu o braku naturalnego kopiowania, ujednoliciła zakres wartościowań OL/OML i doprecyzowała hipotezy jednoznaczności Wignera. Testy obejmują kwadrat Peresa–Mermina, kratę sześciokątną i przełączenia sieci dowodowych.

Status: **NCL-09 i NCL-10 zaakceptowane technicznie i redakcyjnie w ramach ustalonego zakresu, z odnotowanymi wcześniej ograniczeniami dowodowymi.** Audyt matematyczny obejmował ręczne przeglądy i poprawki wybranych dowodów, a nie formalną weryfikację każdego twierdzenia w niezależnym asystencie dowodów. Wynik nie oznacza nowego audytu szczegółowego rozdziałów 01–08. Nie scalano gałęzi z main.
