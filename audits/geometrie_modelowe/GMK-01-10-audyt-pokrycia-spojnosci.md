# GMK-01–10 — audyt pokrycia i spójności, 22.12.2026

Baza 2313ede7077c6604ab0a257b5aa90e487c3233d2, gałąź draft/geometrie-modelowe. Dwa niezależne odczyty całości (pokrycie klasycznych zagadnień oraz spójność i kolejność), następnie naprawy i sprawdzenie nowych dowodów, przypadków granicznych i ilustracji.

## Pokrycie
- Już obecne: potęga punktu w GMK-06, równe odcinki stycznych w GMK-05, prawa rzutów i wysokości w trójkącie prostokątnym w GMK-06. Nie powtarzamy dowodów.
- GMK-07: twierdzenie Stewarta z syntetycznym rachunkiem na dwóch trójkątach, długości środkowej i dwusiecznej z podstawieniem.
- GMK-09: twierdzenie Varignona wraz z wzorem na pole.
- GMK-10: długość okręgu, pole koła (elementarny dowód przez przybliżenie obwodu i ściskanie miary), radiany, długości łuków, pola wycinków i odcinków koła (przypadki obu łuków), długości odcinków wspólnych stycznych i ich degeneracje, iloczyn potęgi punktu i wzór na długość cięciwy, kąty stycznej i cięciwy oraz dwu siecznych, zależności r² z Herona, odcinków stycznych i odległości wierzchołków od I, twierdzenie Eulera OI²=R(R−2r).
- Przegląd nie wskazuje potrzeby rozbudowy do konfiguracji olimpijskich (Simson, Feuerbach, Gergonne i podobne); fakultatywne pozostają trygonometryczna Ceva i tabela szczególnych kątów, których składniki wynikają już z materiału. Bez zadań.

## Spójność i hipotezy
- GMK-03: informacja o alternatywnym dowodzie równości kątów równoramiennego w stosunku do GMK-02.
- GMK-05: położenie środka okręgu bez użycia niezdefiniowanego jeszcze cosinusa, na podstawie wcześniejszego kryterium położenia rzutu. Nowa etykieta pozwala odwołać się do tego wyniku w GMK-10.
- GMK-07: przypomnienie definicji prostokąta i przekątnej przed użyciem, tangens przy definicjach sinusa i cosinusa; doprecyzowanie miar kątów.
- GMK-08: definicja jednokładności przed użyciem w dowodzie prostej Eulera.
- GMK-09: miara kąta wklęsłego, odsyłacz do definicji tangensa, poprawka polszczyzny.
- GMK-10: konsekwentne K(O,r) z GMK-04; jawne odsyłacze i oznaczenie dowodu alternatywnego. Definicje wycinka, miar, punktów przecięcia, długości i przypadki graniczne w nowych dowodach.
- Nie ma nieuzasadnionej zależności dowodowej między rozdziałami w przód; jawna zapowiedź późniejszego dowodu syntetycznego dwusiecznej pozostaje. Zachowano pierwotny porządek rozdziałów i etykiety, bez przebudowy całości.

## Odbiór lokalny
Testy uzupełniające: 1174 trójkąty (Euler, Stewart, r²), 1000 czworokątów (Varignon), 2000 konfiguracji długości wspólnych stycznych. Wszystkie zgodne z wzorami; nie zastępują dowodów. Reader 10 dokumentów, 148 etykiet, 109/109 odsyłaczy źródłowych, brak duplikatów i ostrzeżeń. PDF 94 strony, 175 klikalnych odsyłaczy bez celu poza dokumentem, skład bez ostrzeżeń; wizualnie sprawdzone nowe rysunki, strony i linie łamania. Odbiór lokalny; bez uruchamiania produkcyjnego CI i bez aktywacji na ITER6.
