# HA-01 — audyt przykładów E (30.11.2026)

Blob po poprawce: 35c71cffd86cc11ba4df694887f9517cbfecc19c. Odczytano wszystkie cztery środowiska `przyklad` i ich powiązania w tekście.

- `ex:ha-half-range-linear`: sprawdzono przedłużenia parzyste i nieparzyste, współczynniki zerowe i niezerowe, oba całkowania przez części, wartości dla parzystych/nieparzystych indeksów oraz zbieżność bezwzględną i jednostajną pierwszego szeregu. Poprawiono argument o braku zbieżności jednostajnej drugiego szeregu: rozróżniono kwantyfikatory definicji zbieżności jednostajnej i wykazano dla każdego N dolne ograniczenie supremum przez L.
- `ex:dt-series-square-wave`: ponownie sprawdzono symetrię, całkę dla współczynników, rozdzielenie parzystych i nieparzystych n, pierwsze sumy częściowe i średnią granic jednostronnych w punktach skoku.
- `ex:dt-series-sawtooth`: sprawdzono całkowanie przez części, znak współczynnika, okresowe punkty skoku i niezależność całek od wartości na zbiorze miary zero.
- `ex:dt-series-quadratic`: sprawdzono parzystość, a0, dwukrotne całkowanie przez części, czynnik 4, test Weierstrassa i prawidłowe odłożenie identyfikacji sumy do zupełności z HA-03.
- Tekst ciągły: przegląd definicji przedłużeń półokresowych, normalizacji współczynników dla miar unormowanych oraz komentarzy o zupełności. Nie znaleziono dodatkowych odrębnych obliczeń przykładowych pominiętych w środowiskach.

Wszystkie cztery przykłady są teraz wystarczająco rozwinięte. Zmiana tekstu oznacza, że licznik czystych odczytów po ostatniej poprawce wynosi zero. CI i PDF dla nowego bloba wymagają potwierdzenia.
## Kontrola techniczna po poprawce

Pełna książka HA: [CI 46374012796](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46374012796) PASS; artefakt PDF 15355328923, 252 strony. Render strony 8 obejrzany: poprawiony argument o braku zbieżności jednostajnej jest czytelny, nie ma kolizji wzorów ani uciętego tekstu. Globalne testy aplikacji w przebiegu 46374012762 pozostają w toku; dlatego status E3 jest wykluczony. Z uwagi na poprawkę tekstową licznik czystych odczytów matematycznych E po tej zmianie pozostaje zerowy.
