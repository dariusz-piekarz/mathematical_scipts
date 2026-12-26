# AZ1-24 — sekcja 6, szkic części 2: równoważność pojemności

12.12.2026. Wejście 7299a646471381263cc4a3d63392e382a417cd2f, blob źródłowy 5e1c4cf7b9d0605236e72556afa74c0b5b7e94d2. Commit dowodów 9e9334dbc75722711f9f1a6b2700a021ba5d8054, doprecyzowanie odsyłaczy i ciągu regularyzacji 68c8b3ce4d810a663c36a9b71ba0642bcd70f3a8, blob końcowy 30205074f7fbdd4b8bb6860a18a5d4d53ac4bfee. Odczyt zwrotny: poprzednia treść bajtowo identyczna, 500 dodatkowych wierszy. Przydział właściciela AZ I bez zmian; szkic nieaktywny.

## Zapisane jednostki

- az1:lem:green-measure-energy-dual-norm: dla skończonej nieujemnej miary Radona o zwartym nośniku w B wykazano równoważność skończonej energii Greena i ciągłości funkcjonału całkowania w H^1_0(B), oraz dokładną tożsamość kwadratu normy z energią podzieloną przez 2π. Cztery kroki: gładkie gęstości i rozwiązanie Poissona (w tym odcięcie przy brzegu i przynależność do H^1_0); regularyzacja radialna miary, uśrednianie jądra w obu zmiennych i granica na przekątnej; skończona energia, zbieżność w normie Hilberta przez energię wzajemną; implikacja odwrotna przez odcięcie, jednostajne oszacowanie normy splotu i Fatou.
- az1:thm:green-dirichlet-capacity-equality: cap_{2,B}(E)=2π C_B(E). Dolna nierówność z normy funkcjonału miary probabilistycznej. Odwrotna przez rzut metryczny zera na domknięty wypukły zbiór prób, dodatnią dystrybucję skupioną na E, jej reprezentację przez miarę, obliczenie masy c i energii 2πc oraz normalizację do miary probabilistycznej. Osobno zbiór pusty, c=0 i brak miary skończonej energii. Nie użyto wartości punktowych reprezentantów Sobolewa ani założeń o gładkości E.

Dwie nowe jednostki (lemat i twierdzenie), dwa dowody; 26 dowodów w rozdziale. Bez nowych przykładów. Odczyt tworzeniowy i poprawki przed audytem, nie odrębna stabilizacja ani formalny odbiór.

## Zależności i technika

15 nowych wystąpień atlasref (13 różnych celów) w 8 źródłach: PDE-19 def:pde19-cap i lem:pde19-smooth; PDE-09 cor:pde9-Poincare-zero; ME-08 thm:dct i thm:fatou; ME-12 thm:fubini-12 i thm:tonelli-12; AZ1-21 az1:def:subharmonic-radial-regularization i az1:thm:subharmonic-regularization-monotone; AZ1-22 az1:thm:disk-green-complex i az1:lem:potential-positive-distribution-measure; DT-01 lem:cutoffs17; FA-13 thm:projection-convex13. Cele odczytane w źródłach. Statyka całego szkicu: 3336 wierszy według licznika tekstowego, 43 różne etykiety, 55/55 lokalnych ref, 66 atlasref (36 różnych celów); bilans nawiasów i stos środowisk bez błędów. Bez checkoutu wykonawczego: kontrole tekstowe przez API; produkcyjny resolver, pełna historia archiwalna, kompilacja, PDF, audyt naprawczy sekcji 6, stabilizacje i formalne odbiory otwarte. Bez aktywacji i zmian ITER6.

Następnie: sekcja 6, część 3 — płaskie kryterium Wienera, równoważność wersji całkowej, dyadycznej i logarytmicznej; sprawdzenie hipotez oraz zakresu dowodu twierdzenia regularności. Nie uznano jeszcze kryterium Wienera za udowodnione.
