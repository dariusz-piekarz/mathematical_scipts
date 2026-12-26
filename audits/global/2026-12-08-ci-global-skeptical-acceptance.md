# Globalny sceptyczny odbiór infrastruktury CI — 08.12.2026

Baza robocza uzgodniona w cf77690cfb16fd392f993d3f7d8437d27fd57502: d9399e4e9e3717ed57c369efca9d3d62716ea72b (67 nowych commitów od poprzedniego uzgodnienia). 216 nakładanych zmian infrastrukturalnych, jeden wspólny workflow DA: identyczne zadania, uzgodnione wyzwalacze. Porównanie z bazą roboczą wykazało zero zmian TeX lub rejestrów. Aktualna gałąź robocza 4b55936d150aa00b459c4b83044210e3da44139a; 26 dalszych commitów od uzgodnienia, wymagana kontrola przed scaleniem.

## Usterki i naprawy

- Klasyfikator odrzuca niezarejestrowanego właściciela; kontrakt sprawdza aktualny katalog, cele, pokrycie wyjść i tryb zwykłego pliku znacznika.
- Próba 48075142777/48075187168: brak siedmiu deklaracji workflow_call, naprawiono 44e3115f72d664cbc4ddda48c1d9d67c80cf1bde.
- Po naprawie router 42 celów nadal startup_failure 48075422420/48075464410. Podzielono na trzy po 14 celów, zachowując dokładnie warunki i cele. 2/3 i 3/3 wykonane poprawnie. W 1/3 wykryto brak uprawnień statuses: write przy 7 wywołaniach GMT. Nadano wyłącznie w odpowiednich zadaniach. Naprawa b639e4c0375c3e190b89ad91168a9fdea6c2f8c0.
- Kontrakt 48076029720: PASS.
- Zdarzeniowy test bez zmiany struktury: router 1/3 48076096599 (classify PASS, 14 pominiętych), 2/3 48075805397 (classify PASS, 14 pominiętych), 3/3 48075805119 (classify PASS, 14 pominiętych).
- Pozytywna próba CAT na izolowanej gałęzi workflow-ci-router-probe-2026-12-08, 48075847297: classify PASS, dokładnie jeden wywołany job category-theory / validate, 13 pozostałych pominiętych; kompilacja w toku. Nie scalać gałęzi próbnej, zawiera tymczasowy komentarz preambuły i własny filtr branch.
- CI treści 48075047296: FAIL na terminologii AT30/31 oraz brakującym AA-aa:tw:localization-saturation w DA-10 (linia 417 w przebiegu). Obie bramki faktycznie zadziałały, nie złagodzono ich. Nie przypisuje się wyników do nowszych źródeł. Wymaga przekazania do właścicieli AT i DA/AA i ponownego odbioru.

Nie scalać przed odbiorem wykonawczym, sprawdzeniem aktualnych zmian i ustaleniem kontrolowanego uruchomienia produkcyjnego. Pierwsze szerokie scalenie może uruchomić wiele ciężkich workflow przez ich własne pliki YAML; nie stosowano skip-ci. Brak zmian matematyki i statusów audytowych.
