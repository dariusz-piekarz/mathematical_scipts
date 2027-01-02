# GW-03 — Teoria Eulera: rozbudowa i ponowny pełny audyt

Rozdział po nowym GW-44, przed planowanym GW-45. Uaktualniono
wstęp do niezmiennych etykiet GW-01 i GW-02. Rozbudowa:
skierowane spacery, szlaki i drogi, słaba i silna spójność
(z konwencją pustego i jednowierzchołkowego grafu), orientacja
vs dowolny multigraf skierowany, jawny bilans łuków na przekroju
oraz niezależny dowód równoważności obu spójności dla
zrównoważonych stopni. Trzy nowe przykłady, bez dublowania
istniejących rysunków Eulera i interaktywnego modelu Hierholzera.

## M1 — matematyczny odbiór wszystkich dziewięciu dowodów

1. Parzystość stopni szlaku: pary końców wykorzystanych
   krawędzi w każdym wystąpieniu, pętle i zerowy szlak;
   dokładnie jeden niesparowany koniec przy obu różnych
   końcach otwartego szlaku.
2. Kryterium cyklu Eulera: nośnik, równość parzystości,
   zakończenie maksymalnego szlaku w początku, argument
   pierwszego wyjścia z nośnika użytych krawędzi,
   zachowanie parzystości po usunięciu zamkniętego szlaku
   i ścisły wzrost liczby użytych krawędzi przy wplataniu.
3. Otwarty szlak: dołączanie nowej krawędzi o własnym
   identyfikatorze, nawet gdy istnieją równoległe; odwrócenie
   kierunku i cykliczne przesunięcie zapisu, usunięcie
   dokładnie dodanej krawędzi.
4. Bilans przekroju skierowanego: każdy łuk wewnętrzny,
   w tym pętla, daje zero; zewnętrzny zero; wychodzący
   +1, wchodzący -1, krotność zachowana.
5. Silna spójność przy równowadze: zbiór osiągalny z u
   ma pusty przekrój wychodzący, bilans wymusza pusty
   przekrój wchodzący, słaba spójność daje cały zbiór V.
   Nie korzysta z twierdzenia Eulera (brak kołowego dowodu).
6. Skierowany obieg: w maksymalnym skierowanym szlaku
   poza początkiem istnieje niewykorzystane wyjście,
   a równość pozostałych stopni po zamkniętym obiegu
   zapewnia możliwość dalszego wplatania bez względu
   na orientację napotkanego niewykorzystanego łuku.
7. Skierowany otwarty szlak: znak d+ - d- w początku
   i końcu; łuk t→s zachowuje nośnik i równoważy stopnie;
   przesunięcie i usunięcie identyfikatora pomocniczego.
8. Orientacja eulerowska: d=d++d-, w tym pętla;
   każdą nieizolowaną składową orientujemy wzdłuż cyklu,
   izolowane mają oba stopnie zero.
9. Twierdzenie Robbinsa: most wyklucza silną spójność;
   DFS odwiedza wszystkie wierzchołki i daje drzewo,
   krawędzie niedrzewowe łączą przodka i potomka;
   krawędź rodzica niemostowa zapewnia wyjście z poddrzewa
   do ścisłego przodka, malejąca głębokość daje powrót
   do korzenia, a złożenie spacerów daje drogę.

## M2 — sceptyczny odbiór i sprawdzenie konstrukcji

Ponownie prześledzono wszystkie dziewięć dowodów oraz
algorytm Hierholzera (lista dwukierunkowa wystąpień i kolejka).
Uwaga o złożoności wymaga dokładnie k nowych wystąpień dla
wplatanego szlaku długości k; łącznie |E|+1, 2|E| pozycji
incydencji również z pętlą. Dla skierowanego obiegu
pozycje każdej listy wyjściowej liczone raz, ale warunek
istnienia niewykorzystanego wyjścia wynika z równowagi.
Nie utożsamia się grafu skierowanego z orientacją grafu prostego;
np. łuki przeciwne występują w pierwszym, nie w drugim.
Słaba/silna spójność rozpatrywana na nośniku, gdy są łuki,
nie na całym zbiorze wraz z izolowanymi wierzchołkami.
W przypadku otwartego szlaku kierunek łuku dodanego jest
przeciwny do kierunku szlaku, a jego usuwanie nie zmienia
identyfikatorów równoległych łuków. W twierdzeniu Robbinsa
założony graf prosty oraz spójny i co najmniej dwa
wierzchołki zostały zachowane. Przypadek jednego
wierzchołka jest objęty definicją silnej spójności.

Niezależna kontrola Python (bez zależności zewnętrznych):
- 3140 skierowane multigrafy z do 3 wierzchołków,
  łuki do 6, krotności 0,1,2, pętle i brak łuków;
- 24798 dokładnych przekrojów (wszystkie podzbiory V);
  250 zrównoważonych multigrafów — spójność słaba vs silna
  sprawdzona przez niezależne osiągalności;
- 423 konstrukcje skierowanego zamkniętego obiegu
  i 898 konstrukcje otwartego szlaku: niezależny stosowy
  algorytm, dokładne identyfikatory łuków i zgodność końców;
- historyczna niezależna enumeracja: 3137 skierowanych
  i 462 nieskierowane multigrafy, 10688 zamkniętych
  i 21166 otwartych warunków końców, 462 testy orientacji;
- 771 spójnych grafów prostych, 7612 orientacji DFS,
  456 wplatań Hierholzera, 4320 odczytów incydencji.
Wszystkie PASS. Testy są świadectwem dodatkowym, nie
zamiennikiem dowodów ogólnych. Dedykowany workflow GW03
wyłącznie modele i strict strukturalny; jego wejście
jawnie przypisane GW do kontroli, bez wymuszania
kompilacji innych książek. Zachowano równoległą zmianę
wspólnego routera na aktualnym HEAD.

## DG-01/1, DG-01/2, E3, R3/S3

Pierwszy DG: typy V,A, przypisania końców, dziedziny
d+ i d-, zachowana krotność; określony skierowany spacer
długości zero, szlak bez powtórzeń łuków, prosta droga
bez powtórzeń wierzchołków, słaba i silna spójność.
Drugi DG: każda przesłanka obu kryteriów Eulera, równość
w przekroju, składowe i nośniki, wszystkie powroty w DFS,
argumenty zachowania kierunku przy skracaniu spaceru;
w szczególności nie traktujemy pętli jako dwóch różnych
krawędzi. Uściślono odsyłacz do bilansu/silnej spójności
w uwadze o skierowanym obiegu. Kontrola wszystkich
dziewięciu proof, trzech sekcji. Nie występują całki.

E3: 6/6 przykładów — multigraf pięciu krawędzi z pętlą
i stopniami (2,6,2), siedem mostów i stopnie (3,3,5,3),
jeden łuk i dwa przeciwne łuki, skierowany otwarty szlak
z krotnością/pętlą i stopniami (2,1),(3,3),(0,1),
dwa trójkąty z mostem lub wspólnym wierzchołkiem, konstrukcja DFS kwadratu z przekątną (cykl skierowany 1→2→3→4→1 i łuk 3→1).
Wszystkie odtworzone. R3/S3: pełne nazwy kryteriów,
odsyłacze do niezmiennych etykiet, brak obcych
terminów, konwencje grafu pustego i łuku. Reader
43 dokumenty, 844 etykiety, 688/688 odsyłaczy,
zero ostrzeżeń i duplikatów. Strict strukturalny PASS,
zero nieuzasadnionych ręcznych numerów rozdziałów.

Końcowy lokalny skład tylko GW: dwa przebiegi,
448 stron, 3220059 bajtów, zero ostrzeżeń i przepełnień.
Odbiór wizualny fizycznych stron 64–71, w tym 71 po
przykładzie konstrukcji DFS: czytelny układ, brak
nakładania rysunków, wszystkie rysunki przy właściwych
fragmentach. Produkcyjny PDF całego poszerzonego GW
zostanie odebrany po pełnym planie.

Odbiór zdalny 489f65664529e57db0c0ad981d5e3f243919340d: GW03 51626278220 models 159574207840 PASS; canonical 51626278313, notation 51626278281, language 51626278225, scope contract 51626278203 and scoped routers 2/3 51626278618, 3/3 51626278470 PASS.
Dedykowany job wykonał oba kroki testów, nie były pominięte.
Formalne zakończenie GW03.
