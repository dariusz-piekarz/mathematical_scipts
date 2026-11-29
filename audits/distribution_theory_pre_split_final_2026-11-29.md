# DT — końcowa stabilizacja rozpoczętych prac przed podziałem DT/HA

## Zakres
DT-46–48 i DT-52–53, w tym dokończenie szczegółowego audytu Hardy'ego (7eb37b260d769783e40e3f28db526047160e4707) oraz BMO (434baa06cae8d3c2ed698046088d41debc6e512c). Wcześniejszy raport: distribution_theory_pre_split_control_2026-11-29.md. Nie aktywowano nowych rozdziałów.

## CI
Dla commitu 434baa06cae8d3c2ed698046088d41debc6e512c:
- AF/DT: run 46271334330, success.
- Terminologia: run 46271334280, success.
- Aplikacja: run 46271334237, success.
- Log regresji: 38/38 plików.
- W logach AF i DT nie znaleziono komunikatów undefined references, multiply defined, overfull, missing character ani wierszy błędu rozpoczynających się od !.

## Kontrola PDF
Artefakt 15314088473 został pobrany i rozpakowany. DT: 309 stron. Wyrenderowano rzeczywisty PDF (PyMuPDF) i obejrzano sześć arkuszy zawierających strony 263–283 włącznie, obejmujące całość DT-52 i DT-53 oraz fragmenty sąsiednich rozdziałów. Nie zauważono kolizji wzorów, obciętych wierszy ani przekroczeń marginesów w przeglądzie układu całych stron. Nie jest to kontrola każdego glifu w powiększeniu. Wersja ta obejmuje ostatnie poprawki obu rozdziałów.

## Stan przed migracją
Porównanie 434baa06 z 83e82ec4d49b7ca0fa0ad65488f4ee00b2359d8a: trzy późniejsze commity dotyczą workflow AF-16 oraz materiałów OP-11; nie zmieniają źródeł DT ani katalogu książek. Gotowość dotyczy stabilizacji rozpoczętych prac, nie oznacza realizacji wszystkich planowanych rozdziałów lub niezależnego audytu wszystkich istniejących rozdziałów DT. Następnym etapem jest przygotowanie mapy migracji, odsyłaczy i osobnych kompilacji DT/HA. Podział nie został jeszcze wykonany.
