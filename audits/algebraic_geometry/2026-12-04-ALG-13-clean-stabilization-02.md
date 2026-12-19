# ALG-13 — druga czysta stabilizacja, 04.12.2026

Źródło: chapters/pl/algebraic_geometry/13-snopy-quasi-koherentne-i-koherentne.tex, blob 104fae206491b106ef95928a1fb2da6f3437c015. Poprzedni odczyt: [pierwsza stabilizacja](2026-12-04-ALG-13-clean-stabilization-01.md). Ponowna analiza całego tekstu dostępnego z odczytu tego samego blobu oraz świeża kontrola struktury, sekcji 6, terminologii i zależności. Nie jest to niezależna recenzja ludzka.

## Kontrola matematyczna i redakcyjna
1. Lokalizacja i równoważność: sprawdzono, że odwracanie f jest dozwolone wyłącznie na D(f), zgodność przy D(g) zawartym w D(f), identyfikację modułów z jądrem bez założenia ich niezerowości oraz naturalność względem morfizmów. Ograniczenie do dowolnego afinicznego otwartego nie wymaga wcześniejszej równoważności. Skończoność pokrycia jest wykorzystana przy lokalizacji iloczynów.
2. Dokładność i prezentacje: kontrola jądra i kojądra w kategorii wszystkich snopów, a nie ilorazu sekcji bez snopifikacji; abelowość pełnej podkategorii, dokładność sekcji na afinicznym schemacie. Lokalizacja tensora: oba wzory odwrotne respektują relacje ułamków. W argumencie skończonej generowalności potęgi elementów pokrycia nadal generują ideał jednostkowy. W dowodzie skończonej prezentacji podniesienia u,v istnieją dzięki wolności źródeł; oba składniki v(L), (id-vu)(B^n) leżą w jądrze i generują je. Noetherowskość użyta tam, gdzie potrzebna do skończonego generowania podmodułów.
3. Obraz odwrotny: kierunek sprzężenia, reprezentanci granicy prostej, zgodność działań skalarów; lokalizacja względem q oraz p daje ten sam moduł co rozszerzenie skalarów na źdźbłach. Prawostronna dokładność i zachowanie prezentacji bez płaskości; płaskość jest wystarczająca do pełnej dokładności. Nie przyjęto milcząco zachowania koherencji na dowolnej bazie.
4. Obraz prosty: quasi-zwartość źródła nad afiniczną bazą oraz quasi-zwartość przecięć wynikają z odrębnych hipotez. Jądro różnic ograniczeń z dodatkowym skończonym pokryciem przecięć nie wymaga afiniczności przecięcia ani surjektywności ostatniej strzałki. Zlokalizowane sekcje sklejają się w kanoniczny izomorfizm snopów.
5. Projekcja i zmiana bazy: dla lokalnie wolnego snopa skończonego rzędu używa się skończonej sumy, a w przypadku afinicznym wyłącznie własności tensora modułów i quasi-koherencji. Sprawdzono kierunek kojednostki f* f_* → id, złożenie f'^*g^* → g'^*f^*, kierunek morfizmu porównawczego i jego identyfikację na generatorach. Płaskość A' zachowuje jądro, także bez surjektywności różnicy ograniczeń; A'_b jest płaski nad A. Nie użyto rozdzieloności f ani płaskości f zamiast g.
6. Snopy lokalnie wolne: rangi sumy, tensora i Hom oraz wymiar macierzy s×r. Wzór na odwrotność kanonicznego morfizmu działa także dla r=0, a niezależność od trywializacji wynika z jedyności odwrotności. Sprawdzono definicję R dla dowolnego W. Uwaga o wiązce korzysta z właściwego snopa dualnego w algebrze symetrycznej; pełna konstrukcja jest jawnie odłożona.

## Przykłady
Ponowna kontrola poprawności czterech kontrprzykładów w ramach pełnego audytu, bez dublowania osobnego direct_e3_review:
- Nieskończona suma prosta nad ciałem: suma nośników skończonej rodziny nie obejmuje wszystkich wektorów bazowych.
- Nieskończona suma rozłączna Spec(k[t]/(t^n)): rozdzieloność diagonalnej, niequasi-zwartość, rodzina jedynek nieanihilowana przez żadną potęgę t; lokalizacja iloczynu nie jest iloczynem lokalizacji.
- D(t) ∪ D(x): obliczenie A_t ∩ A_x, pierwszość (t), niepłaska specjalizacja t=0, niepuste włókno D(x), właściwy kanoniczny homomorfizm k[x] → k[x,x^{-1}], brak przeciwobrazu 1/x.
- Pierścień k⊕V: mnożenie, ideał kwadratowo zerowy, jedyny ideał pierwszy, jądro mnożenia przez (0,e1), brak skończonego generowania oraz brak koherencji snopa wolnego rzędu jeden.
Rachunki w dowodach oraz dwa diagramy sprawdzono merytorycznie na poziomie źródła. Nie stwierdzono konieczności nowych przykładów.

## Kontrola statyczna i zależności
27 różnych etykiet, 45 lokalnych odsyłaczy, 17 różnych celów atlasref — bez braków; poprawne zagnieżdżenie środowisk. Ograniczony skan terminologiczny bez trafień, nie zastępuje globalnego CI. Wszystkie pięć bezpośrednich zależności niezmienionych:
- ALG-04: 9b3bac7e71811d42190796d7a2b146ab56b8bdcf
- ALG-11: 93aa8bd601ce0de241ef7d63188e5ee7eb4566fc
- ALG-12: 7169351caa4cf73b17920bc909b0e9f07e80fc1e
- AA-13: f31233ac5cb0be578c1127610033d9b73c5a0ffb
- AA-18: f8a1f1824e4a4a1e73c115ac9c79fbb8cec251e7

Wynik: druga czysta stabilizacja 2/2; bez koniecznych poprawek i bez zmian TeX. E2 z direct_e3_review pozostaje bez zmian. Następny etap: odrębny sceptyczny audyt potwierdzający, następnie odpowiednie CI i wizualna kontrola PDF. Formalny odbiór DG-01 i E3 jeszcze nie nastąpił. ALG-14 nadal odłożony.
