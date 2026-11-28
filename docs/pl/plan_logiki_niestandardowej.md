# Logika niestandardowa — plan

NCL jest osobnym skryptem logik nieklasycznych, nie synonimem analizy niestandardowej. Klasyczna składnia, semantyka i pełność pozostają kanonicznie w MOD; podstawowe pojęcia zbiorowe i rachunek zdań w LST.

## Zatwierdzony zakres końcowy (2026-11-28)

Priorytet: znaczenie matematyczne, teoria dowodu, algebra i zastosowania w informatyce teoretycznej, a nie encyklopedyczny katalog logik.

| Rozdział | Zakres | Status |
|---|---|---|
| NCL-01 | Logika rozmyta i zbiory rozmyte | istnieje |
| NCL-02 | Logiki wielowartościowe | istnieje |
| NCL-03 | Logika intuicjonistyczna | istnieje |
| NCL-04 | Algebry Heytinga | istnieje |
| NCL-05 | Logika modalna | istnieje |
| NCL-06 | Semantyka Kripkego i pełność logik modalnych | odebrany |
| NCL-07 | Logiki parakonsystentne i relewantne | rozpoczęty |
| NCL-08 | Logiki substrukturalne i algebry residuowane | plan |
| NCL-09 | Logika liniowa i semantyka kategorialna | plan |
| NCL-10 | Logiki temporalne (LTL, CTL, CTL*) | plan |
| NCL-11 | Logika dynamiczna (PDL) | plan |

NCL-07: 15–25 stron orientacyjnie; eksplozja, LP i FDE na podstawie NCL-02, implikacja, odzyskiwanie wnioskowań klasycznych, podstawy relewancji. NCL-08 i NCL-09: po 30–40 stron; rachunki sekwentów, reguły strukturalne, residuacja, eliminacja cięcia w określonym zakresie, powiązania z kategoriami monoidalnymi i teorią typów. NCL-10: 25–35 stron; NCL-11: 20–30 stron. Docelowo około 310–360 stron, orientacyjnie.

Logiki wyższego rzędu i infinitarne: sprawdzić pokrycie przez MOD, LTM, MM i teorię typów, nie dublować. Nie planujemy odrębnych rozdziałów o logikach deontycznych, epistemicznych, niemonotonicznych, kwantowych ani probabilistycznych; ewentualne krótkie wzmianki tylko w uzasadnionych miejscach. Rozdziały 01–05 zachowują dotychczasowe statusy audytów, których ten wpis nie rozstrzyga.

Każdy nowy rozdział: definicje, intuicje, semantyka, dowody, przykłady, kontrprzykłady, odsyłacze, audyty do stabilizacji i osobny odbiór kontrolny.

## NCL-06 — audyt stabilizacyjny, 2026-11-28

Źródło: commit [d809a36](https://github.com/dariusz-piekarz/mathematical_scipts/commit/d809a36bc57ca3bdae2da5f43212bb1dc00f70ce), blob `96f18e679642ace3773c47406886734e856fab3f`. Aktualny katalog i plik główny obejmują 6 rozdziałów, w odróżnieniu od historycznego globalnego snapshotu z 3 rozdziałami.

- Kontrola statyczna NCL-06: 3786 wierszy, 102 etykiety, 128 odsyłaczy z istniejącymi celami, bez odsyłaczy do późniejszych wyników wewnątrz rozdziału. W sześciu rozdziałach 523 unikatowe etykiety. Bilans środowisk, klamer i ograniczników matematycznych poprawny; 5 diagramów sprawdzonych na poziomie kodu.
- CI: [Logic and model theory validation](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46191946666) — in_progress podczas odczytu; wcześniejsze kroki kontroli importów, inwentarza, odsyłaczy i regresji zakończone sukcesem. [Kontrola terminologii](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46191946627) — sukces.
- Weryfikacja wizualna PDF nie została wykonana. Status stabilizacji i audytu kontrolnego pozostaje otwarty do potwierdzenia kompilacji, kontroli logów i osobnego odbioru.

## NCL-06 — odbiór kontrolny, 2026-11-28

- Źródło pozostaje niezmienione: blob `96f18e679642ace3773c47406886734e856fab3f`. Audyt kontrolny: 128/128 odsyłaczy, 523 unikatowe etykiety NCL, dodatkowe 7488 przypadków redukcji euklidesowej — bez wykrytych usterek.
- [CI 46191946666](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46191946666) zakończone sukcesem, w tym kompilacja NCL z odsyłaczami zewnętrznymi oraz kontrola PDF i logów. [Artefakt PDF i logów](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46191946666/artifacts/15282167754): NCL ma 188 stron PDF; rozdział 6 obejmuje strony PDF 154–188 (drukowane 149–183). Końcowy log nie zawiera ostrzeżeń ani błędów. Oględziny wszystkich 35 stron w układzie przeglądowym oraz pięciu diagramów w powiększeniu nie ujawniły usterek graficznych.
- NCL-06: zamknięty na wskazanym źródle po audycie stabilizacyjnym i kontrolnym. Kolejny planowany blok: NCL-07 — logiki parakonsystentne i relewantne. Nie zmieniano treści rozdziału przy odbiorze.
