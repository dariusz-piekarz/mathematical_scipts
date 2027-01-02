# AZ1-45 — przygotowanie, partia 4 (21.12.2026)

Baza `bb7c96ef7b377874657ac8848c78ca90a86ebaf5`, rodzic `9a8809cf45caa82243dfcaa91cca892da2d63ba7`. Równoległy odbiór HA-21 przed rozpoczęciem oraz DG4-13 w trakcie zachowane; bez zmian we wcześniejszym szkicu i planie AZ I. Szkic `drafts/pl/complex_analysis_i/45-interpolacja-holomorficzna.tex`: `53f75984cbddbb4a9d2b2d3255d813f9496ec531` → `37d7ea3e4d4efb43d0ec37882e82eb9e8101d204`. Wprowadzenie i §1–4 zachowane poza komentarzem pierwszego wiersza.

## Sekcja 5

- Definicje macierzowej klasy Schura (również macierze prostokątne) i blokowej macierzy Picka.
- Twierdzenie macierzowe: konieczność z radialnej normy wektorowego H² i kryterium mnożnika OP-25; wystarczalność jako dokładna specjalizacja macierzowego twierdzenia Aglera OP-27 przy d=1. Bez powtarzania operatorowej konstrukcji; wykorzystanie jej skończenie wymiarowej funkcji transferowej daje interpolant wymierny.
- Minimalna norma: blokowa macierz Grama, iloraz Rayleigha, osiąganie minimum, osobliwość macierzy przy niezerowych danych; powyżej minimum jawne perturbacje wielomianowe.
- Przykład dwóch węzłów i macierzy 2×2: dodatnia półokreśloność, rząd 3, ekstremalność, jawna nieskończona rodzina różnych interpolantów. Nie przenosimy skalarnego wniosku o jednoznaczności na macierzowy przypadek osobliwy.
- Akapit podsumowujący zakres i właścicieli.

## Stan przygotowania

Wszystkie pięć sekcji przygotowane. §5: 4 jednostki (definicja, dwa twierdzenia, przykład), dwa dowody. Całość: 22 jednostki (2 przykłady), 15 dowodów, 1796 wierszy. 28 etykiet, 32/32 kwalifikowane odsyłacze (23 cele), 34/34 lokalne. Parser/resolver lokalny na 52 dokumentach porównawczych PASS; skaner 0 kandydatów, self-test PASS, zagnieżdżenie środowisk i terminologia PASS.

12/12 wpisów właścicieli DG-01/E3 zachowanych w porównaniu od poprzedniego commitu. Nowe cele: AZ1-42 (średnie Hardy'ego), OP-25 (jądro Hardy'ego, macierzowe kryterium mnożnika), OP-27 (macierzowa interpolacja Aglera, d=1). OP-25 `26aac2c4549fe31d13f05c34edeacf6ce1b0498b`, OP-27 `65e93a6044b9e9cc12d3bd745c14f79d609b7f0f`: E3, DG-01 in_progress; przywołano i sprawdzono dokładne twierdzenia. LA-16: aktualny blob `fe3437900b1899f83fad97659bd94cd43aece2bc`, w obu rejestrach reviewed blob `77860af906f2b48f5d744d6cc52e762af83f8611`. Bieżące stwierdzenia eliminacji, dodatniości, kongruencji i uogólnionego Schura sprawdzone bez zmiany właścicielskiego rejestru; historyczny status nie jest świadectwem aktualnego bloba. Rozbieżność do rozliczenia zakresowego przy audycie naprawczym. Nie nadawano żadnego nowego statusu audytowego.

**Następnie:** jeden audyt naprawczy kompletnego AZ1-45, jeden E3/DG-01 oraz jeden R3/S3 według skróconej procedury. Potem aktywacja i zakresowy odbiór techniczny. Bez CI/PDF i aktywacji na etapie przygotowania; 48/50 aktywnych.
