# AM2-26–28 — częściowy odbiór interaktywny (04.12.2026)

Odtworzono pięć listingów w Pythonie z Plotly 6.5.2 i asercjami; pominięto fig.show(). Wszystkie pliki HTML wygenerowane. Test Chromium/Playwright przez osadzenie HTML. WebGL niedostępny, także z flagami ANGLE/SwiftShader.

| Rozdział | HTML | Wynik |
|---|---|---|
| AM2-26 | am2_26_lagrange.html | PASS danych, naprawiono tytuł |
| AM2-26 | am2_22_constrained.html | PASS danych, poprawiono aktualizację tytułu |
| AM2-27 | am2_23_gradient.html | PASS danych i callbacków |
| AM2-28 | am2_28_darboux.html | PASS generowania i numeryki |
| AM2-28 | am2_28_riemann.html | PASS generowania i numeryki |

AM2-26: dla wszystkich 361 stanów sprawdzono równanie elipsy i wyznacznik gradientów 2 sin(theta)-cos(theta). Sześć programowych aktualizacji danych dla 0,27,90,180,270,360 stopni dało oczekiwane współrzędne punktu. Wykryto brak aktualizacji tytułu: _fullLayout.title.text pozostawał 'Click to enter Plot title'. Dla drugiego wykresu 46 promieni: wartości na brzegu zgodne z f=(x-2)^2+y^2, próbki wewnętrzne mieszczą się między ekstremami. Cztery aktualizacje R=.25,1,2,2.5 dają właściwe punkty i wartości min/max. Przetestowano poprawkę argumentu aktualizacji układu {'title.text': ...} w obu wygenerowanych dokumentach dla trzech kroków każdego suwaka: oczekiwany tekst i _fullLayout.title.text zgodne 6/6. W źródle zastosowano tę poprawkę dla obu listingów oraz dodano prawidłowy tytuł początkowy det=-1.000. Commit 34c349f64fde2d68a2e1dad0be3cccb9d5f4fb40; blob 1cd153aad0f5821ea3a8bfd3e9ff50893472daad -> b377530426ceb0cb125cc572a360f818c49e9faa. Zmiana tylko prezentacyjna w listingach; bez zmian matematyki, etykiet i odsyłaczy. Test poprawki wykonano przez bezpośrednią aktualizację argumentów API, nie pełne ponowne wygenerowanie poprawionego źródła ani fizyczny ruch suwaka. Wymagany aktualny CI/PDF.

AM2-27: sześć rzeczywistych zdarzeń input, kąty biegunowe 1,90,179 i azymuty 90,180,360 stopni; punkt na sferze, trzy wektory tworzą układ ortonormalny, wektor normalny równy punktowi p. Brak pageerror.

AM2-28: przy podziale 2x2 i f=(1+x+y)/3 dolna suma Darboux=1/2, górna=5/6, środkowa suma Riemanna=2/3 (równa całce). Dolna bryła i górna siatka są na tym samym rysunku co powierzchnia; osobny wykres sumy Riemanna zawiera znaczniki środków komórek. Inicjalizacja 101 i 57 śladów bez pageerror.

Wszystkie pięć dokumentów zainicjalizowało Plotly bez pageerror, lecz renderowanie 3D, fizyczna obsługa suwaków i integracja czytnika Atlasu pozostają niepotwierdzone. Formalnego E3 nie nadawano. Dodatkowy wniosek: wzorzec dict(title=...) w args aktualizacji suwaka należy skontrolować także w poprzednio audytowanych listingach, zwłaszcza AM2-20 i AM2-23.
