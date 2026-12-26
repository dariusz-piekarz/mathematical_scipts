# LIE-19 — przegląd materiałowy: kohomologia Chevalleya–Eilenberga (09.12.2026)

Właściciel: LIE-owner. Migawka b0d14bb30d2607aeb289f5cb3c0350a7b1b49a7c. Zakres zatwierdzony w planie LIE: kompleks, d²=0, H⁰/H¹/H². Przygotowanie szkicu niezależnie od oczekującej integracji LIE-18; nie aktywować LIE-19 przed uzgodnieniem 18. Drugi lemat Whiteheada i klasyfikacja rozszerzeń abelowych pozostają w LIE-20.

## Inwentaryzacja i właściciele

| Źródło i blob | Własność materiału / zastosowanie |
|---|---|
| LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c | aa:def:lie-algebra, aa:def:lie-representation (tożsamość działania), aa:def:adjoint-lie, aa:def:lie-derivation, aa:prop:lie-derivations; interpretacja H¹ dla reprezentacji dołączonej, bez powtarzania dowodu ideałowości derywacji wewnętrznych |
| LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994 | aa:def:lie-one-cocycle oraz bezpośrednio następująca definicja H¹, aa:tw:lie-whitehead-one. W stopniu 1 CE musi dać dokładnie tę samą przestrzeń. Whitehead: K algebraicznie domknięte char. 0, g półprosta skończenie wymiarowa, M skończenie wymiarowy. Nie powtarzać dowodu ani rozszerzać hipotez przez domysł. |
| LIE-18, szkic 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a | lie:def:enveloping, lie:cor:enveloping-modules, lie:thm:pbw, lie:def:pbw-filtration, lie:thm:pbw-associated-graded; ewentualna rezolucja CE, nie warunek dla bezpośredniej definicji różniczki |
| AL-11 569958d13750da3a2c9b71d2fb2a898e44127988 | def:lin11-zewnetrzna, thm:lin11-potega-wedge-uniwersalna (dowolne V i charakterystyka), thm:lin11-zew-baza (skończony wymiar); nie utożsamiać Hom(Λ^n g,M) z Λ^n g*⊗M bez odpowiednich założeń |
| TOP-03 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1 | def:kohomologia-algebraiczna, thm:les-kohomologia; ogólny kompleks i kohomologia już zdefiniowane, odsyłacz kwalifikowany TOP-03::def:kohomologia-algebraiczna |
| DG/DF-06 759c102c9293c9d6028e69a14a95529740f3159c | starsza równoległa wersja ogólnej teorii, identyczna etykieta def:kohomologia-algebraiczna; nie stosować niekwalifikowanego odsyłacza między książkami |
| KAT-23 de7fcd06f5b70959f6e1a20e8a56da4feb2bf598; KAT-24 9cde627131db132316eaf3b358343638bbdfbed8 | cat:def:resolutions, cat:def:ext-tor; ogólna teoria rezolucji rzutowych i Ext; potencjalny pomost do LIE-18 |
| TOP-34 c40d47af6909530992eb90251f72a8f6949217b8 | kohomologia grup dyskretnych, nie algebr Liego; nie przenosić różniczki grupowej ani klasyfikacji rozszerzeń grup |

Przeszukano komplet 17 aktywnych źródeł LIE w zakresie słów kluczowych CE, kohomologii, kocykli, kobrzegów i Whiteheada; jedyne istotne trafienia w 11. Sprawdzono szkic 18 oraz powyższe zależności. Odczyt drzewa 7367 wpisów bez truncation, brak istniejącej ścieżki LIE-19. Odczyt historycznego AA-66 (blob c70d1424dee20274c65199e3a2da5c9806311043) potwierdza istniejący materiał H¹ i Whiteheada, bez pełnego kompleksu. Skan archiwalnych źródeł: sources/pl/differential_geometry_and_topology/05-algebra-abstrakcyjna(2).tex 2558bcd6ce5b11805f0e411806eba12d9f115665; 06-algebra-homologiczna(1).tex 9f918fd2db4028facbcc4db9bd13744454261726; sources/pl/algebraic_topology_candidate/34-homologia-i-kohomologia-grup.tex 1d1f9137c90ff56b7367cac10fa179a5dbe9f5da; sources/pl/teoria_kategorii.tex c977c4ec37b87581d631786e3388a78e2a3505e7; sources/pl/topologia_algebraiczna(2).tex 16aec93ec6786de10d559621e77489b2c71d25fa. Nie znaleziono pełnego CE w tych źródłach. Wyszukiwanie indeksowe Eilenberg/tex dało 0 wyników; nie jest dowodem kompletności innych historycznych refów i nie zastępuje odczytów źródłowych. Zakres poszukiwania: celowana inwentaryzacja, nie pełen skan całej historii Git.

## Plan rdzenia LIE-19

1. Kołańcuchy: K dowolne ciało, g dowolna algebra Liego nad K, M lewy g-moduł. C^n(g,M)=Hom_K(Λ^n_K g,M) dla n≥0, C^n=0 dla n<0; C⁰ kanonicznie M przez ewaluację w 1. Naprzemienne wieloliniowe odwzorowania (w char. 2 nie wystarczy antysymetria). Ustalić jeden porządek argumentów i indeksowanie od 0.
2. Różniczka CE: dla f∈C^n, x_0,...,x_n∈g, suma po i (-1)^i x_i f(z pominięciem x_i) oraz po i<j (-1)^(i+j) f([x_i,x_j], pozostałe argumenty w pierwotnej kolejności). Dowieść liniowości, naprzemienności (bez dzielenia przez 2) i dobrego określenia; n=0 i puste sumy jawnie.
3. Dowód d^{n+1}d^n=0 dla każdego n≥0: rozdzielić składniki działania i nawiasu; dla par indeksów komutator działań kasuje składnik z działaniem nawiasu; mieszane składniki z rozłącznymi indeksami kasują się parami; dwa niezależne nawiasy również parami; składniki z trzech indeksów zredukować do Jacobiego. Udokumentować znaki z ustalonej konwencji, nie pisać jedynie „po bezpośrednim rachunku”. Alternatywnie jawny dowód przez różniczkę na module U(g)⊗Λ^n g, ale nie odwoływać się do niedowiedzionej dokładności.
4. Z^n=ker d^n, B^n=im d^{n-1}, H^n=Z^n/B^n; H⁰=M^g, H¹ zgodne z 11, dla działania trywialnego H¹=Hom_K(g/[g,g],M), dla dołączonego H¹=Der(g)/ad(g) (odnotować znak x↦[x,m]=−ad_m(x)). Przypomnieć istniejący Whitehead I z dokładnymi hipotezami. H²: jawna formuła d¹, d² na naprzemiennych mapach, kryterium kocyklu i kobrzegu; bez klasyfikacji rozszerzeń do 20.
5. Domknięcie zakresu: dla skończonego wymiaru g zanikanie C^n dla n>dim g; g=0, M=0 i działanie trywialne. Naturalność względem homomorfizmów modułów tylko jako uzasadnienie konstrukcji, bez powielania ogólnej teorii. Nie dodawać nowych przykładów bez zgody.

## Propozycja dalszego pomostu (nie wprowadzono)

Rezolucja Chevalleya–Eilenberga U(g)⊗Λ^n g i identyfikacja H^n(g,M) z Ext^n_{U(g)}(K,M). Uzasadnienie: wykorzystanie PBW z 18, przygotowanie Kategorii O w 27 i interpretacji funktorowej. Wymaga dowodu dokładności (filtracja według stopnia PBW + n, algebra stowarzyszona daje kompleks Koszula; redukcja w skończonym nośniku lub bezpośrednie uzasadnienie dla dowolnego wymiaru; nie używać kontrakcji dzielącej przez stopień w dodatniej charakterystyce). Właściciela kompleksu Koszula ustalić osobno przed ewentualnym dodaniem. Proponowane przykłady, bez zgody nie dodawać: jednowymiarowa algebra abelowa z dowolnym działaniem; trójwymiarowa algebra Heisenberga z trywialnym modułem K. Nie powtarzać przykładu z LIE-11; rozważyć odsyłacz.

## Stan

Przegląd rdzenia zakończony na wskazanym zakresie; brak TeX-u LIE-19, brak audytu R3/S3 nowego materiału, 2+1, 1+1, E3/DG-01, CI/PDF. Następnie tworzenie sekcji 1–2 (R3/S3 już przy pisaniu); potem pełny dowód d²=0 i niskie stopnie. LIE-18 pozostaje odrębnym zadaniem integracyjnym. Nie zmieniono istniejących rozdziałów ani rejestrów.
