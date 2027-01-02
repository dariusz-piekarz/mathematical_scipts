# DA-06 — ponowna kontrola kontekstów R3/S3

2026-12-09. Baza 1173d047c1831978c656bdf474f798c9adc38d2f. Odczyt wszystkich 1011 wierszy. 57 lokalnych operacji redakcyjnych; blob 198ea91818a471c83147d88461ff723a7eed6ed7 -> ca168982c03cb68b32384854434be84bec885320. Etykiety 30/30 i sekwencja 44 odsyłaczy zachowane. Manifest: SHA-256 i długość UTF-8 obliczone ponownie, algorytm kontrolowany na poprzednim wpisie.

| Zakres | Naprawy i lokalna rewalidacja |
|---|---|
| Model i całkowanie wymierne | Jawne ciało, derywacja, zmienna, stopień zera, indeksy ułamków prostych, ciało rozkładu, lokalne gałęzie i brak nowych stałych. Rozkład i test residuów bez zmiany. |
| Hermite i Rothstein–Trager | Typy wielomianów, NWD i zakres sumy, punkty regularności. Formuła wypadkowej i odtworzenie części głównych bez zmiany. |
| Risch | Jawne K, L, warunki hiperwykładnicze zgodne z DA-04, lokalne zmienne, indeksy, przestrzeń wielomianów i iniektywność P -> P'+cP z porównania stopni. Rekurencja części głównej i suma teleskopowa bez zmiany. |
| Redukcja Kovacica | Jawne zarodki, ciało rozszerzenia, równania różniczkowe i kontekst kryterium PV zgodny z DA-05. Reguła iloczynu i ilorazu bez zmiany. |
| Test wielomianowy | Typy omega, P, współczynników i stopni; test n>=0; n=0 oznacza bezpośrednią kontrolę P=1. Porównanie stopni i współczynników oraz argument o prostocie pierwiastków bez zmiany. |
| Przykłady | Typy obiektów i zgodny wybór gałęzi pierwiastka oraz potęg w ciele zarodków; wszystkie dotychczasowe rachunki zachowane. |

Jednorazowy lokalny odczyt zmienionych jednostek przy redakcji: zmiany kontekstowe zachowują hipotezy i równania. Rozróżnienie elementarności nad konkretnym ciałem i liouvillowskości jawne. Bez ponawiania historycznych E3/DG-01 i bez deklaracji pełnego nowego DK-01. Rejestry, inwentaryzacja i świeży CI/PDF pozostają otwarte.
