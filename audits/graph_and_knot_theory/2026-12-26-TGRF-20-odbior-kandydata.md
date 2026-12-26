# TGRF-20 — konfiguracje punktów, grupy warkoczowe i synteza

Nowy nieaktywny kandydat, blob
`3c8bb0802471640d82edd1bfb996f60f0d12863e`.
2 zachowane etykiety GW34 (mapa i przykład K4), 12 nowych,
5 dowodów, 1 przykład, 1 oryginalny TikZ.
Historyczny GW34 blob
`93fe722cd6bfa27dd622644423709b7688574ba7`;
dokładne pozostałe sekcje z 19 etykietami przeniesione
do nieaktywnego migration_parts/GW-34-TD4-synteza-operacji.tex
(blob `1cabd49f377849a1a548aa767ea22fe6802d9b8a`).
Jedyną redakcją poza wyodrębnieniem sekcji jest usunięcie pustej linii końcowej.
Stary GW34 pozostaje aktywny do rozliczenia właściciela TD4.
Mapa historyczna została zaktualizowana do pięciu tomów
i przejścia po wymiarach; zachowano oryginalny rachunek K4
oraz wszystkie znaczące zależności, kwalifikując cele
zewnętrzne zgodnie z obecnym routingiem GW.

M1: działanie grupy symetrycznej na przestrzeni bez
przekątnej jest swobodne. Rozłączne otoczenia współrzędnych
dają rozłączne translacje iloczynu i nakrycie k! warstw.
Obie przestrzenie są lokalnie spójne drogowo.
Podnoszenie dróg i homotopii daje monodromię,
z jawnie ustaloną kolejnością składania pętli.
Obraz to stabilizator składowej, nie automatycznie cała grupa
symetryczna. Pętle z zamkniętym podniesieniem to dokładnie
obraz czystej grupy, a podnoszenie homotopii dowodzi iniekcji.
Przedział: wszystkie ostre nierówności zachowane przy
homotopii liniowej, niemożność zamiany etykiet bez kolizji.
Okrąg: dokładnie (k-1)! cyklicznych porządków; ciągłe
parametry punktu początkowego i dodatnich przerw o sumie 1.
Średnia rosnących reprezentantów określa równomierne
położenie; zmiana punktu początkowego dodaje 1/k do średniej,
przesuwając listę docelową cyklicznie. Wszystkie przerwy,
w tym ostatnia, pozostają dodatnie. Otrzymujemy silną
retrakcję deformacyjną, zaś obraz czystej grupy ma indeks k.

M2: odrębna kontrola triodowego modelu. Maksymalna współrzędna
M>0, mnożnik dodatni i maksymalna nowa współrzędna <=1;
brak kolizji w centrum i na każdym ramieniu. Retrakt
sprowadza konfiguracje do zbiorów L_i z ustalonym końcem.
Zbiory L_i są domknięte względnie do retraktu; model
Y bez jednego końca jest z nim homeomorficzny, a przecięcia
to pojedyncze konfiguracje pary końców. Skracanie tylko
ramienia i jest ciągłe, zachowuje zakaz kolizji i ustala
przecięcia. Lemat o sklejaniu daje drugi silny retrakt
na sześciokrawędziowy okrąg. Jawna pętla trzech zmian
par końców podnosi się od (e1,e2) do (e2,e1).
Podnoszenie dowolnej drogi w spójnej bazie daje spójność
przestrzeni uporządkowanej; indeks 2 i obie grupy Z.
Sceptycznie zweryfikowano przypadek k=1, możliwość pustych
konfiguracji, brak utożsamiania grafu z przestrzenią
konfiguracji i rozróżnienie ciągłej interpretacji
warkoczy od klasycznej prezentacji Artina.
Rachunek K4: 6 krawędzi, 4 wierzchołki, b1=3,
masa transportowana 1/3, krzywizna Olliviera 2/3,
jednostkowa Formana -2, tetraedryczna sfera chi=2
i defekty 4pi. Różne pojęcia nie są utożsamiane.
Zestawienie wymiarowe zgodne z wynikami TGRF01–17,
nie przypisuje samym grafom pełnej klasyfikacji.

DG-01 dwa przejścia: k>=1, skończony graf i dokładne
dziedziny F_k, C_k, q, punkty bazowe, działanie i stabilizator,
grupy i homomorfizmy; dziedzina homotopii okręgu,
wybór reprezentantów, przypadki 0 i 1 parametrów;
ciągłe skalowanie na triodzie i lemat o sklejaniu;
wymiar realizacji, kodowanej rozmaitości i otoczenia.
E3/R3/S3: rozłączne sumy \bigsqcup, kompletne nazwy,
odwzorowania, grupy i lokalne/kwalifikowane odsyłacze,
bez całek. Obecne odsyłacze starych rozdziałów
rozwiązane w aktywnym GW; finalna migracja dopiero
po zatwierdzeniu wszystkich tomów i właścicieli.

test_tgrf20_configurations.py: 1600 dokładnych konfiguracji
okręgu z cyklicznym wyborem reprezentanta, 480 kroków
homotopii triodowej i jawna pętla wymiany — PASS.

Skład finalnego kandydata 216 stron, SHA256
`24cad28f68760e85a5454ca8e71eaec271a6017432e920413dcc9bf2191b5b82`.
Sprawdzono wizualnie cały rozdział (strony PDF 210–216),
po korekcie sumy rozłącznej i terminologii również
strony 211 i 215, stronę tytułową. Brak overfull i
ostrzeżeń referencji; odziedziczone komunikaty lokalnych
map fontów nie uniemożliwiają renderowania.
