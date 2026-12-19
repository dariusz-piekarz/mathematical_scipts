# AT-21 — odbiór techniczny częściowy (2026-12-06)

Źródło AT-21: bb002b19ebc2e7ad12bf5e410555a754394c85e4, niezmienione; sześć zależności merytorycznych zgodnych z raportem sceptycznym. Odbiór merytoryczny: 2+1 PASS.

## Wyniki
- CI AT-21–22: 47696137785, commit 0d95cee9c40e2f5045ee2bb575a1fa449ac198cf, PASS. Trzy przebiegi LaTeX, brak niezdefiniowanych odsyłaczy, niestabilnych etykiet i overfull hbox w trzecim logu.
- Artefakt 16007710192: PDF 374 strony. Ponowny render i oględziny 9 stron AT-21 (347–355): układ i listing czytelne, bez zauważonych kolizji.
- CI porównawcze AT–DG: 47696116412, commit 6bae380f1e95788b8caaf29726dc396ad1b4268d, PASS. Bramka notacji i terminologii 47696116485: PASS.
- Pełna aplikacja 47696116468: FAIL (1419 testów, 40 niepowodzeń zarówno Linux, jak i Windows; różne liczby pominięć), reader-ui timeout. W AT-21 zidentyfikowano 10 nieaktualnych oczekiwań dwóch testów. W commit d6f09dc11eed616114587c2697c44b5a76a4ad49 zastąpiono je kontrolą 9 konkretnych fragmentów lematu i 15 fragmentów dowodu wygładzenia składania; wszystkie 24 odnaleziono w odpowiednich blokach aktualnego źródła. Nie osłabiono kontroli odsyłaczy, hipotez ani stopnia. Nie uruchomiono lokalnie pełnej suity; nowy przebieg jeszcze niepotwierdzony.
- Wcześniejszy test funkcji rysującej: 31/31 wartości parametru PASS; pełne wykonanie widżetu pozostaje niepotwierdzone z powodu braku ipywidgets.

## Stan
Nie zmieniano TeX ani przykładów. Odbiór techniczny pozostaje otwarty do potwierdzenia aktualnych regresji i wymaganych kontroli. Globalne CI ujawnia także usterki poza zakresem AT-21; nie zmieniano innych rozdziałów ani ich testów. Formalnie E2 i DG-01 in_progress, bez powtarzania odebranego materiału.
