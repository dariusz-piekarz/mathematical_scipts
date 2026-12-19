# OP16 — rozbudowa przykładów, 04.12.2026

Commit źródłowy d431dddbdf1fab2bbcc7411ff2ef0baf1c0b0b0a, blob 4a4002bdab13978c5988f93e984cfaf91e802d57. Poprzedni blob ec98918976b8e637d68f58d221b336df7eefc806.

Po odczycie rozdziału i raportu aktywacji oraz wprowadzeń OP17/18 uznano, że istniejący przykład widma przesunięcia dwustronnego nie ilustruje samodzielnie operatorów defektu, uzupełnienia Julii ani tożsamości teleskopowej. Dodano dwa przykłady E3 bez rozszerzania zakresu teorii.

1. T=[[0,a],[0,0]], 0<a<=1, b=sqrt(1-a²). Wyznaczono normę, T*T, TT*, oba defekty, przestrzenie defektu (dla a=1 różne proste), tożsamość przeplatania i pełną macierz Julii. Kolumny ortonormalne; ograniczenie dla a=1 permutuje trzy współrzędne pomiędzy przestrzeniami defektu. Kompresja kwadratu J_T to bI, a dla a=1 kompresja trzeciej potęgi niezerowa na e1. Konkretny przykład rozróżnia uzupełnienie unitarne od dylatacji potęg, potrzebne w OP18.
2. Przesunięcie ważone Te_k=sqrt(k/(k+1))e_{k+1}. Norma 1, lecz norma każdego niezerowego wektora maleje. Defekty diagonalne 1/sqrt(k+1), 1/sqrt(k), obrazy gęste i niedomknięte (y_k=1/k ma jedyne możliwe przeciwobrazy nienależące do l²). Potęgi T^n e_k=sqrt(k/(k+n))e_{k+n}, norma 1 dla wszystkich n, silna zbieżność do zera przez zmajoryzowanie szeregu. Jawne współrzędne W_Te_k i teleskopowe obliczenie normy 1, ortogonalność obrazów bazowych, model jako ograniczenie przesunięcia wstecznego do domkniętej niezmienniczej podprzestrzeni. Nie utożsamiać T z izometrią w rozkładzie Wolda.

Kontrola wstępna: poprawne blokowe wzory J_T, dodatnie pierwiastki z OP03, przeplatanie przez aproksymację na [0,1], sprzężenia przesunięć i przypadek F=0, wektor przybliżony dla przesunięcia dwustronnego, teleskopowa tożsamość i warunek izometryczności W_T. Wszystkie 9 dotychczasowych etykiet zachowane; 11 unikalnych etykiet, 14 ref, brak nierozwiązanych celów w sprawdzonych OP03/09/10/13/14/16, bilans środowisk poprawny. 547 wierszy. Istniejący test parsera OP16 wymaga podzbioru odsyłaczy, wszystkie zachowano. Nie wykonano lokalnego przebiegu testów, nie odebrano CI/PDF nowej rewizji. Licznik czystych stabilizacji 0/2.

Osobno: potwierdzono success AF31 47311852058, AF book 47311852069 i bramki standardów 47311852132 na rewizji 6ab68ac. Statusy migracji AF31–33 nie zostały w tym kroku zmienione; globalna walidacja aplikacji i CA/SCV otwarte.
