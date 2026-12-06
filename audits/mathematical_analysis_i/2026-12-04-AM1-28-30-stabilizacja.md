# AM1-28–30 — odczyt stabilizacyjny, 2026-12-04

| Rozdział | Aktualny blob | Dowody | Przykłady | Stabilizacja |
|---|---|---:|---:|---|
| AM1-28 | 491bbb65395f466a2d0e4a5f6f3002b96d1030a3 | 6 | 5 | 1/2 |
| AM1-29 | f19a65822a1afaf68b2cb40dfa955afd4cb06c30 | 19 | 7 | 0/2 po zmianie |
| AM1-30 | 9d928a03a44d7771aef8f074f22ba3b216808c1d | 6 | 9 | 2/2 + kontrola sceptyczna |

AM1-28: pełny odczyt po zmianie, sprawdzenie argumentu sumy przedziałów zawierających wspólny punkt, lokalnej stałości na składowych, przypadku obu zerowych współczynników w rachunku rodzin funkcji pierwotnych. Tablica potęg: r=-1 wydzielony, całkowite r>=0 na R, całkowite r<-1 poza zerem. Sprawdzone znaki i dziedziny funkcji odwrotnych hiperbolicznych oraz przypadek ujemnego współczynnika afinicznego. Bez nowych korekt.

AM1-29: pełny odczyt. Uzupełnienie ograniczoności jest poprawne, ponieważ przy ustalonym dostatecznie drobnym podziale dodatnia długość jednej komórki i dowolność jej znacznika wykluczają nieograniczoność. W kryterium Jordana dostrzeżono brak jawnego zawężenia zewnętrznego zbioru elementarnego H do [a,b]; bez tego jego końce nie muszą należeć do dziedziny podziału. Dodano H := H∩[a,b], zachowujące inkluzje i niepowiększające długości. Commit 958ae6bc00e6d730db1083d8fa6857f9b49f2ade. Ponowny odczyt i porównanie całych plików potwierdziły wyłączność korekty i identyczny zestaw etykiet. Sprawdzono w szczególności komórki dotykające punktów wyjątkowych, oszacowania 2Bk|P|, przypadki całki o odwróconych końcach, brak pochodnych na końcach w Newtonie–Leibnizu, reszty szeregu Leibniza i log2 oraz argument niezupełności. Po zmianie wykonano kontrolę celowaną, nie zalicza się jej jako pełnego czystego odczytu.

AM1-30: pełny drugi odczyt niezmienionego bloba. Kontrola sceptyczna tego samego audytora: obie całki w formule przez części mają całkowalne przedłużenia; podstawienie bez iniektywności jest uzasadnione funkcją pierwotną i orientacją; w rozkładzie ułamków prostych redukcja modulo p po usunięciu najwyższych potęg działa przez względną pierwszość; rekurencja dla kwadratu ma dodatni niezerowy mianownik. Sklejanie gałęzi Weierstrassa przez stałe 2kπ/√3 i Lagrange'a poprawne także dla ujemnych przyrostów. W Nivenie symetria pochodnych, znaki dwukrotnego całkowania przez części i oszacowanie K^n/n! potwierdzone. Nie stwierdzono usterek.

21 jawnych przykładów skontrolowanych merytorycznie; bez nowych przykładów. Cztery rysunki sprawdzone źródłowo, nie w PDF. Formalny E3/DG-01, niezależny odbiór i CI/PDF pozostają otwarte. AM2 bez zmian.
