# ALG-13 — pierwsza czysta stabilizacja i bezpośredni odbiór przykładów, 04.12.2026

Źródło kanoniczne: chapters/pl/algebraic_geometry/13-snopy-quasi-koherentne-i-koherentne.tex, blob 104fae206491b106ef95928a1fb2da6f3437c015 (bez zmian od pełnego audytu naprawczego). Ponownie odczytano pełne sześć sekcji, 15 dowodów, trzy definicje, cztery kontrprzykłady, uwagę o wiązkach, rachunki w dowodach oraz dwa diagramy na poziomie źródła. Nie stwierdzono konieczności zmian.

## Audyt matematyczny DG-01
- 1 (2 dowody): sprawdzono reprezentanty ułamków także dla dzielników zera, identyfikację źdźbeł na otwartym afinicznym, argument bez użycia dopiero dowodzonej równoważności, zgodność lokalizacji i sklejania, oba naturalne izomorfizmy. Sprawdzono poprzednią poprawkę dotyczącą zerowych modułów.
- 2 (5 dowodów): dokładność konstrukcji snopa i odzwierciedlanie dokładności przez równoważność; koobrazy, obrazy, sumy proste; oba homomorfizmy izomorfizmu tensorowo-lokalizacyjnego; skończona generowalność na skończonym pokryciu, tożsamość ker p0 = v(L) + (id-vu)(B^n) w obu kierunkach; koherencja i hipoteza lokalnej noetherowskości.
- 3 (3 dowody): konstrukcje sprzężenia na reprezentantach, współkońcowość otoczeń, skończenie wiele reprezentantów w relacji tensorowej; oba kierunki izomorfizmu na źdźbłach, zachowanie prezentacji bez płaskości i pełna dokładność wyłącznie przy płaskości.
- 4 (1 dowód): przeciwobraz przez diagonalną, quasi-zwartość przecięć bez założenia afiniczności, lokalizacja jądra różnicy ograniczeń; brak nieuprawnionego założenia surjektywności; puste przecięcia.
- 5 (3 dowody): naturalne morfizmy projekcji, skończona lokalna wolność i przypadek afiniczny, oba złożenia homomorfizmów tensorowych; kojednostka, składanie obrazów odwrotnych, właściwy kierunek porównania, zachowanie jądra przez płaskie rozszerzenie skalarów; kanoniczny opis na bazie bez zakładania quasi-koherencji celu.
- 6 (1 dowód): lokalna skończona prezentacja i bazy, rangi 0 oraz rangi zmienne lokalnie, macierze Hom, kanoniczny morfizm i jego odwrotność, sklejanie. Poprzednie uściślenie R=O_X(W) poprawne. Uwaga o wiązce: właściwe użycie algebry symetrycznej snopa dualnego; pełna konstrukcja odłożona jawnie.

## Odrębny zakres przykładów — direct_e3_review
1. Sekcja 2, Quasi-koherencja bez koherencji: skończony nośnik każdej kombinacji skończonego układu generatorów, wektor poza sumą nośników; quasi-koherencja i brak typu skończonego. Także pusty układ generatorów nie generuje modułu.
2. ga:ex:nonqc-pushforward: wszystkie składowe niepuste, brak skończonego podpokrycia, diagonalna zamknięta osobno na każdej parze składowych, jedyny punkt nad (t), sekcje jako nieskończony iloczyn. Dla dowolnego d wybrano n>d; żadna potęga t nie anihiluje rodziny jedynek, choć lokalizacja każdego czynnika jest zerowa. Nie mylić iloczynu z sumą prostą.
3. ga:ex:nonflat-base-change: quasi-zwartość i rozdzieloność f, quasi-koherencja snopa strukturalnego; A_t ∩ A_x = A przez pierwszość (t) i indukcję po potędze mianownika, również m=0 lub n=0. Specjalizacja t=0 niepłaska; D(t) znika, D(x) pozostaje. Porównanie k[x] → k[x,x^{-1}] jest iniektywne, lecz 1/x nie ma przeciwobrazu. Sprawdzono identyfikację morfizmu kanonicznego, nie tylko abstrakcyjnych modułów.
4. ga:ex:noncoherent-ring: łączność i jednostka pierścienia k⊕V, ideał kwadratowo zerowy, wszystkie ideały pierwsze, odwrotność przy niezerowej składowej skalarnej. Jądro mnożenia przez (0,e1) równe 0⊕V; działanie skalarne nie zwiększa sumy nośników generatorów. Wolny snop rzędu jeden ma skończoną prezentację, lecz jądro nie jest typu skończonego.

Odczytano także rachunki ułamkowe i tensorowe w dowodach oraz uwagę o wiązkach; nie znaleziono odrębnych nieoznaczonych przykładów wymagających rozbudowy. Rachunki mają jawne hipotezy i uzasadnienia; nie ma potrzeby dodawania sztucznych przykładów. Oba diagramy (równoważność afiniczna i kwadrat zmiany bazy) poprawne na poziomie źródłowym; render nie sprawdzony.

## Zależności i status
Bloby zgodne z poprzednimi raportami; wszystkie 17 różnych celów atlasref istnieją:
- chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex: 9b3bac7e71811d42190796d7a2b146ab56b8bdcf
- chapters/pl/algebraic_geometry/11-schematy-sklejanie-i-wlasnosci-lokalne.tex: 93aa8bd601ce0de241ef7d63188e5ee7eb4566fc
- chapters/pl/algebraic_geometry/12-morfizmy-schematow.tex: 7169351caa4cf73b17920bc909b0e9f07e80fc1e
- chapters/pl/abstract_algebra/13-pierscienie-noetherowskie-i-twierdzenie-hilberta.tex: f31233ac5cb0be578c1127610033d9b73c5a0ffb
- chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex: f8a1f1824e4a4a1e73c115ac9c79fbb8cec251e7

Kontrola statyczna: 27 różnych etykiet, 45 lokalnych odsyłaczy bez braków, środowiska poprawnie zagnieżdżone. Pierwszy pełny czysty audyt: 1/2 stabilizacji, sceptyczne potwierdzenie jeszcze otwarte. Odbiór merytoryczny przykładów: direct_e3_review, czysty, bez poprawek. Formalne E3, DG-01, aktualny CI i PDF pozostają otwarte. Nie przeprowadzano niezależnego audytu ludzkiego. Bez zmian TeX i bez ręcznego uruchamiania CI; ALG-14 nadal odłożony.
