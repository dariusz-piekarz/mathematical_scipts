# GA-05 — pierwsza rozbudowa przykładów (29.11.2026)

Zakres wyłącznie przykładowy. Źródło przed: `83c546abd0d32d72b73cd6a9f515738b70c0743a`; po: `210d73b881c52ac86126ab29791cf0d52ea75c49`. Commit: `293608c91680be53c55bd3204a46e17132fdabfa`.

Przeczytano i rozbudowano 17/17 jawnych środowisk przykładów. Zakres zmian:

1. Dlaczego kierunek strzałki się odwraca?
2. Włókno może być punktem „podwójnym”
3. Rodzina gładka poza jednym parametrem
4. Powrót do zwykłej przestrzeni rzutowej
5. Dzielnik Cartiera to nie dowolne równanie
6. Punkt w $\A^n$
7. Granica prostej o ustalonym nachyleniu
8. Rozdmuchanie gładkiej powierzchni nie tworzy osobliwości
9. Gdzie widzimy informację o styczności?
10. Pełny rachunek transformaty ostrza
11. Węzeł: dwa różne punkty nad osobliwością
12. Taknod: po pierwszym rozdmuchaniu problem nie znika
13. Schematowe przecięcie a liczba gałęzi
14. Rozdmuchanie prostej w $\A^3$
15. Rozwiązanie izolowanej osobliwości stożka
16. Konkretny brak zgodności przy zmianie bazy
17. Dwa kolejne rozdmuchania ostrza $y^2=x^5$

Istotne uzupełnienia: przeciwobraz ideałów, iloczyn tensorowy i długość włókien, osobliwość rodziny xy=t, części stopnia zero i sklejanie Proj, lokalny argument o dzielniku Cartiera, izomorfizm algebry stopniowanej, specjalizacja algebraiczna zamiast nieokreślonej granicy nad ciałem, obliczenia schematowych przecięć, nasycenie ideałów transformat, komplet map, pełny drugi krok taknodu, jawna parametryzacja i odwrotność dla stożkowej, różnica włókien przy niepłaskiej zmianie bazy. Etykiety zachowano.

Kontrola symboliczna uruchomiona w Python/SymPy: 9/9 PASS (podstawienia ostrza, węzła, dwa taknodu, dwie mapy stożka, dwa etapy ostrza y²=x⁵, tożsamość parametryzacji stożkowej). Kontrola liczby przykładów i bilansu środowisk: PASS. Testy nie zastępują dowodów geometrycznych.

Nie zakończono kontroli przykładów w tekście ciągłym, uwagach i rysunkach; niezależny drugi przegląd, pełna kompilacja, PDF i CI nadal otwarte. E1 pozostaje otwarty, etap rozbudowy 17 wydzielonych przykładów zakończony. Ogólny audyt rozdziału niezmieniony.
