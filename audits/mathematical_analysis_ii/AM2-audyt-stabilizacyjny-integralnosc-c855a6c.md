# AM II — audyt stabilizacyjny integralności źródeł

Stan sprawdzony: `c855a6cc72a11f5e66f3374cdd51d46d637caaf3`.

- 38 rozdziałów, kolejność i lista włączeń zgodne z katalogiem.
- Trzy partie kontroli: 12, 12 i 14 rozdziałów; odpowiednio 265, 243 i 368 etykiet oraz 327, 376 i 552 wystąpienia odsyłaczy wewnętrznych.
- Łącznie 876 etykiet i 1255 wystąpień odsyłaczy. Nie wykryto duplikatów etykiet; cele odsyłaczy między partiami sprawdzono względem list etykiet pozostałych partii.
- Sprawdzono 132 unikalne pary identyfikatora rozdziału i etykiety w 39 rozdziałach innych skryptów; wszystkie cele istnieją.
- Brak wykrytych błędów zagnieżdżenia środowisk w źródłach rozdziałów (kontrola tekstowa po pominięciu komentarzy i listingów).

Wynik: zero nowych usterek wykrytych w zakresie integralności źródeł. Nie oznacza to pełnej weryfikacji matematycznej ani kompilacji.

CI AM II dla sprawdzonego commitu: run 46201627323, skipped. Dla ostatniej poprawki AM2-27: run 46201570010, skipped. Nie potwierdzono poprawnej kompilacji PDF ani kontroli wizualnej rysunków. Kolejny etap: audyt kontrolny matematyczny oraz rzeczywista walidacja PDF.
