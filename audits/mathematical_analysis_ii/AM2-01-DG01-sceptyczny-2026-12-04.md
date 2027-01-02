# AM2-01 — sceptyczny audyt DG-01 (+1), 04.12.2026

Blob 49f21b748fe650e4df659601e251e245fd9b34f0 zgodny z obiema stabilizacjami. Trzeci odczyt wszystkich definicji, dziewięciu dowodów, obu przykładów, rachunku normy euklidesowej i opisów rysunków, z próbą obalenia wniosków przez przypadki brzegowe i sprawdzeniem kolistości.

- ma2:thm:metric: ciągłość normy wynika z nierówności odwrotnej, nie jest założeniem; ograniczenie skalarów wynika ze zbieżności; brak konieczności zupełności E.
- ma2:thm:equiv: obie stałe są dodatnie; obie inkluzje kul i oba warunki Cauchy'ego; przeniesienie zupełności nie wymaga zwartości kul.
- ma2:thm:finite: zwartość sfery maksimum w K^d wynika z metryki euklidesowej, nie z dowodzonej równoważności norm. Iniektywność T zapewnia dodatniość minimum, wymiar zero oddzielony. Granice współrzędnych istnieją w zupełnym K; nie zakłada się zupełności E.
- prop:operator-norm12: kula domknięta zawiera zero także gdy E=0. Granica punktowa jest liniowa bez założenia ciągłości; jej ograniczoność udowodniona przed końcowym supremum. Zupełność F wystarcza, E może być niezupełna.
- ma2:thm:closed: zupełność podprzestrzeni wystarcza do domkniętości w niezupełnym otoczeniu; odwrotny kierunek wymaga zupełności E.
- lem:holder-seq12: Young udowodniony niezależnie od Minkowskiego; zerowy mianownik wyłączony, b=0 osobno, p=1 bez potęgowania przez nieskończoność; zbieżność sum iloczynów wynika z monotoniczności i ograniczenia.
- thm:seq-banach12: najpierw domknięcie na dodawanie przez wypukłość, dopiero potem Hölder i Minkowski. Dodatniość dzielnika sprawdzona. W dowodzie zupełności granica współrzędnych nie jest z góry elementem l^p: najpierw granica po m dla ustalonego J, potem monotoniczne sumy po J, następnie przynależność do przestrzeni. Dla p=infinity supremum dopiero po granicy punktowej. Domkniętość c0 i gęstość c00 z oszacowań ogonów; ciąg stały 1 oddalony od c00 co najmniej o 1.
- ma2:thm:bounded: dla S pustego implikacja odwrotna byłaby fałszywa; niepustość jest jawna. Nie używa się normy granicy przed udowodnieniem ograniczoności. W odwrotnym kierunku wystarczy ewaluacja w ustalonym s0.
- ma2:thm:continuous: zwartość daje ograniczoność funkcji, argument epsilon/3 uzasadnia ciągłość granicy jednostajnej bez dodatkowej hipotezy o jednostajnej ciągłości f_n.

Przykłady: normy 1, 2 i infinity spełniają aksjomaty, Cauchy–Schwarz stosowany do standardowego iloczynu skalarnego nad R/C; obcięcia 1/j są Cauchy'ego w normie supremum, granica ma nieskończony nośnik. Opisy rysunków zgodne z uprzednio sprawdzonym niezmienionym kodem. Nie wykryto koniecznych poprawek. Bez nowych przykładów.

W drzewie potwierdzono 11/11 zapisanych zależności z raportu stabilizacji I (AM1-06,07,09,15,18,20,21,25; GT-07; LA-09,12). Kontrola statyczna: 13 unikatowych etykiet, 7/7 lokalnych ref, 10 atlasref, prawidłowe prefiksy parsera AM1/GT/LA, stos środowisk PASS. Dwa TikZ, jeden listing language=Python.

Wynik merytoryczny 2+1 zakończony na tym blobie. Formalny DG-01 pozostaje otwarty do pełnej walidacji technicznej: indeks Atlasu, CI, PDF, WebGL. E3 nie przyznano: wcześniejszy rejestr przykładów wskazuje starszy blob i wymaga uzgodnienia wersji przed odbiorem. Nie wykonano pełnego CI ani kontroli renderu w tym przebiegu.
