# AZ1-07 — przegląd materiałowy

Pozycja drukowana 10, stabilny ID AZ1-07. Właściciel AZ1, gałąź az1-integration-2026-12-08. Przydział: nowy szkic drafts/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex, plan lokalny i raporty AZ1. Wejście 0309990ea0f27eb62ac66d5f231b63293bdcc4ee. AZ1-11 lokalnie odebrany technicznie, aktywne dziewięć rozdziałów.

## Źródło i zakres

Z. Błocki, Funkcje analityczne. Wykłady dla sekcji teoretycznej, UJ 2007, https://gamma.im.uj.edu.pl/~blocki/publ/ln/fan_teor.pdf, §10, s. drukowane 22–28 (fizyczne 24–30). Odczytano obrazy wszystkich tych stron: 10.1 Cauchy–Pompeiu; 10.2 indeks; 10.3 lemat separacyjny; 10.4 twierdzenie globalne w dowodzie Dixona; 10.5–10.7 homotopia i rozszerzenie indeksu; 10.8 równoważne warunki analityczne. Istotna korekta źródła: w druku lemat 10.3 ma Ind=0 na C\K, co jest sprzeczne z lokalną stałością przy typowym K. Poprawnie: cykl w U\K, indeks 1 na K, indeks 0 na C\U. Takiego warunku używa dowód 10.8. Nie powielać literówki. Pełne twierdzenie o równoważności z jednospójnością topologiczną źródło domyka później; nie antycypować odwzorowania Riemanna.

## Plan sześciu sekcji

1. Cauchy–Pompeiu dla ograniczonego obszaru o regularnym brzegu i funkcji klasy C^1 w otoczeniu domknięcia; definicja pochodnej Wirtingera przez AZ1-02, orientacja, wycięte koło, lokalna całkowalność 1/|z| i granica całki po okręgu. Wniosek brzegowy dla funkcji holomorficznej. Znak w wersji powierzchniowej: minus 1/pi przy dodatniej mierze pola. Bez dystrybucyjnej tożsamości fundamentalnego rozwiązania w tej sekcji (odsyłacz do DT po sprawdzeniu właściciela).
2. Indeks zamkniętej drogi: całka, całkowitość przez wykładniczą i równanie różniczkowe na kawałkach, lokalna stałość i zanik na składowej nieograniczonej, przyrost ciągłego argumentu, addytywność i odwrócenie orientacji, indeks okręgu. Rozróżnić drogę kawałkami C^1 i krzywą ciągłą.
3. Łańcuchy i cykle z całkowitymi współczynnikami, całka i ślad; cykl indeksowo zerowy w U. Lemat separacji K w U: skończona siatka kwadratów, anulowanie krawędzi o przeciwnych orientacjach, zbilansowany graf rozkładany na zamknięte drogi. Uzasadnić K w obszarze indeksu 1 także dla punktów na krawędziach wewnętrznych; K puste i U=C osobno. Indeks 0 poza U. Nie utożsamiać sumy formalnej z sumą funkcji.
4. Globalne twierdzenie i wzór Cauchy'ego: trzy warunki równoważne dla cyklu; dowód Dixona przez przedłużony iloraz różnicowy. Jawna holomorficzność przekrojów na przekątnej z lokalnego szeregu Taylora, ciągłość łączna z lokalnego wzoru całkowego. Całka parametryczna z AZ1-11 po odcinkach parametryzacji (albo Morera/Fubini z kontrolą hipotez). Sklejanie na otoczeniu brzegu U, całkowitość i zanik w nieskończoności; także U=C (duże z poza śladem: odejmowanie członu indeksowego, indeks 0). Wzory dla pochodnych przez jądro Cauchy'ego i lokalną stałość indeksu. Bez residuów.
5. Indeks krzywych ciągłych: aproksymacja łamanymi zachowującymi domknięcie, odległość od śladu i niezależność wyboru przez iloraz dwóch aproksymacji; stabilność względem jednostajnej zbieżności, niezmienniczość homotopijna. Homotopia do stałej implikuje zerowy indeks poza U; całka holomorficzna po drodze zamkniętej homotopijnej zeru znika. Definicje topologiczne przywołać z AT-04, bez powtarzania teorii grupy podstawowej. Nie utożsamiać homologiczności zeru i ściągalności pojedynczej pętli.
6. Równoważność istnienia pierwotnych wszystkich funkcji holomorficznych, logarytmów funkcji niezerujących się, pierwiastków kwadratowych, zerowości indeksów poza U i spójności dopełnienia w sferze. Dowód dzielenia indeksu przez 2^k, lemat separacji dla rozkładu dopełnienia sfery, kryterium pierwotnej. Wszystkie pierwiastki n-te z logarytmu oraz warunek okresów f'/f dla danej funkcji. Jednospójność topologiczna implikuje te warunki; pełną odwrotność rozliczyć w rozdziale odwzorowania Riemanna lub wcześniej przez niezależny wynik topologiczny, jeśli potwierdzony w AT. Nie wykorzystywać AZ1-13–17.

## Właściciele i zależności na wejściu

- AZ1-01 a896caa7abb4b44ff4c91e52df44242587f041d0: obszary, drogi łamane, sfera.
- AZ1-03 9e0273918d6c218e0bdf3e3dd0b4a5f321543bf5: ma2:thm:complex-exp, gałęzie logarytmu, potęgi. Nie powtarzać definicji.
- AZ1-05 33a89d47427f9b8eb25141b7b898d630dbdea65a: az1:def:path, contour-integral, contour-estimate, contour-reparam, contour-concatenation, contour-primitive-criterion, circle-powers, circle-cauchy-kernel. Nie powtarzać kryterium pierwotnej.
- AZ1-06 68c16ad379255f512c872928efc2983a196a2b26: az1:prop:cauchy-green-disk, cauchy-goursat-triangle, local-primitive. Lokalny przypadek Greena nie zastępuje Cauchy–Pompeiu.
- AZ1-08 ef92fab91e4c586a2c6f4d2b47a7015d13536905: az1:thm:cauchy-integral-disk, cauchy-kernel-derivative, cauchy-higher-derivatives, morera.
- AZ1-09 f19902d8567bb532817c8e7b965e4466107565d5: az1:thm:taylor-disk, holomorphic-analytic.
- AZ1-10 59178ec593ffaa75288aaa78402276d215a3bef4: az1:thm:liouville.
- AZ1-11 85a8aaca49d7abd4f19894a71e52cb9022438b06: az1:thm:holomorphic-parameter-integral.
- AM2-40 589009f1b761c8139e03620ac0b8c0dd5dd98b28: ma2:thm:green-circulation. Nie powtarzać twierdzenia Greena.
- AT-04 c121a2d27a0a95276f4cfdc0dbe512fd38261c2f: def:homotopia-topologiczna, sec:homotopie-pi1. AT-20 1a7c8674c11d051da5763b690cf9ad06830a4cd6 odczyt etykiet: ogólny stopień i indeks punktu stałego nie są tożsame z całkową definicją indeksu drogi. Szczegółowy odczyt właściwych zależności przed pisaniem.

Tworzenie 0/6. Nie nadano statusów formalnych. Pełny skan archiwów i szczegółowy odczyt AT pozostają otwarte. Bez aktywacji AZ1-07, nowego CI lub zmian ITER6. Następnie tworzenie sekcji 1–2 po sprawdzeniu dokładnych hipotez zależności.
