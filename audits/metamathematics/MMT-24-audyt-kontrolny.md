# MMT-24 — audyt kontrolny źródeł

Stan sprawdzony: d29eaba62338388c331201a4c46f020b13818eb5.

## Kontrola matematyczna
- Sprawdzono składnię, konwersję alfa, podstawienia i warunki świeżości w lemacie kompozycji.
- Twierdzenie Churcha–Rossera: sprawdzono redukcję równoległą, podstawienie, pełne rozwinięcie i przejście od diamentu do konfluencji.
- Normalizacja: sprawdzono formułę wagi kontrakcji, w tym zerowy współczynnik dla usuwanego argumentu i wielokrotność dla kopiowanego argumentu; podstawienie zachowuje deklarowaną wagę. W dowodzie o pierwszym redeksie rozpatrzono korzeń, abstrakcję i obie strony aplikacji. Indukcja leksykograficzna korzysta ze spadku wagi, gdy pierwszy redeks zakontraktowano, i spadku liczby pozostałych kroków porządku normalnego w przeciwnym przypadku.
- Lemat wyboru gałęzi: świeże znaczniki pozwalają odtworzyć redukcję po podstawieniu dowolnych argumentów bez ich uprzedniej normalizacji. Sprawdzono skończoność każdego prefiksu symulacji i argument o nieskończonej redukcji deterministycznej w przypadku rozbieżności programu.
- Kodowanie Churcha, poprzednik, kombinator Y, równoważność obliczeniowa i redukcja problemu stopu do istnienia postaci normalnej: nie wykryto nowej luki podczas przeglądu.

## Integralność
23 etykiety, 25 wystąpień odsyłaczy MMT-24; wszystkie mają cele. Brak duplikatów etykiet w dziewięciu rozdziałach MMT, brak błędów zagnieżdżenia środowisk w MMT-24. Rozdział włączono dokładnie raz po MMT-23. Brak ćwiczeń do samodzielnego rozwiązania w MMT-24.

Wynik: zero nowych usterek wykrytych w przeglądzie źródeł. Gotowość do MMT-25. Pełnego twierdzenia o standaryzacji nie dowiedziono; udowodniono potrzebne twierdzenie o normalizacji przez porządek normalny. Nie wykonano kompilacji PDF, CI ani formalnej weryfikacji dowodów.
