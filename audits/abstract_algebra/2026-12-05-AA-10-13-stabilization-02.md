# AA-10–13 — druga stabilizacja E i DG-01 (2026-12-05)

Snapshot fc8f2258a0db4093932c9566dfcf705b261aeff2. Ponowny pełny odczyt czterech kanonicznych źródeł TeX; wszystkie cztery bloby identyczne z pierwszą stabilizacją. Nie stwierdzono konieczności zmian matematycznych ani uzupełniania przykładów.

## AA-10
Blob 5fa370873608b7ff6220eb9c90ebb7d2fa6a21bc. 9 dowodów, 9 przykładów, 2 uwagi. Ponownie sprawdzono przypadek NWD(0,0), warunek zakończenia algorytmu, niejednoznaczność reszty, multiplikatywność normy na C i ścisłą nierówność Gaussa, Bézouta dla 252 i 198, dowód PID→UFD (ścisłość łańcucha, jednostki po skracaniu), pierwszość nierozkładalnych i minima krotności. W przykładzie (x,y) argument o stopniu całkowitym nie zakłada twierdzenia Gaussa z AA-11. Normy 4,9,6 i brak elementów o normach 2,3 uzasadniają nierozkładalność wszystkich czterech czynników w Z[sqrt(-5)]. Stabilizacja 2/2.

## AA-11
Blob 2f2acd42686a863c26294c0dcdf44ccad76a0954. 19 dowodów, 11 przykładów, 2 uwagi. Sprawdzono skończoność splotu współczynników, przypadek pierścienia zerowego, dzielenie przez odwracalny współczynnik także przy dzielnikach zera, jednoznaczność z porównania stopni, interpolację oraz jądro wartościowania. Relacja ułamków i niezależność działań poprawne. Zawartość korzysta z AA-10; usuwanie mianowników wykorzystuje pierwotność i pierwszość; dowód UFD oddziela stałe czynniki od dodatnich stopni i wchłania jednostkę. W Eisensteinie redukcja zachowuje stopnie obu czynników, a ich najniższe wykładniki muszą sumować się do n. Sprawdzono przykłady redukcji, rozkłady wielomianów i iloraz paraboli. Stabilizacja 2/2.

## AA-12
Blob 3b434de8c555b8ed7c86141e4f25947a94a77f74. 16 dowodów, 10 przykładów, 3 uwagi. Sprawdzono dwumian Newtona, przecięcie pierwszych (także I=R), argument Zorna z pustym łańcuchem, dodatkowy czynnik uwt w przechodniości relacji lokalizacji, obie tożsamości zapewniające niezależność działań, kryterium jądra i niezerowość lokalizacji. Kryterium przynależności do S^{-1}I, nasycenie, lokalizacja pierwiastnika i odpowiedniość pierwszych nie wymagają skracania dzielników zera. W ciele reszt skracanie odbywa się dopiero w dziedzinie R/P. Przykłady Z/6Z, Z/12Z, Z[1/2], pierścienia Laurenta (w tym F2) oraz ACC sprawdzono ponownie. Stabilizacja 2/2.

## AA-13
Blob b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76. 10 dowodów, 7 przykładów. Sprawdzono generowanie ideałów ilorazu i lokalizacji, przypadki zerowych modułów, indukcję po randze modułu wolnego, skończoną prezentację. W przykładzie m/m² redukcja odwrotności mianownika modulo m i porównanie części liniowych zapewniają bazę x,y. Dowód Hilberta prawidłowo rozróżnia L oraz L_j, pomija zerowe generatory i działa dla współczynników z dzielnikami zera, również przy D=0. Sprawdzono algebrę K[t²,t³], rolę generatora stałego w (2,x), pierwszość pierwiastnika ideału pierwotnego oraz obie inkluzje (x²,xy)=(x)∩(x²,y) i pierwotność drugiego składnika. Stabilizacja 2/2.

## Kontrola pomocnicza
- 54 środowiska proof, 37 jawnych przykładów, 7 uwag, 120 etykiet w czterech źródłach, 35 zwykłych i kwalifikowanych odsyłaczy; brak niezamkniętych lub błędnie zagnieżdżonych środowisk. Cele odsyłaczy i brak duplikatów w rozszerzonym zbiorze 457 etykiet potwierdzone w poprzednim audycie; nie ponawiano pełnego skanu zależności w tej iteracji.
- Niezależne obliczenia skończone: 19488 przypadków dzielenia wielomianu stopnia ≤2 przez liniowy wielomian z odwracalnym współczynnikiem wiodącym nad Z/mZ dla m=4,6,8 (sprawdzenie tożsamości f=qg+r i stopnia reszty); 8899 przypadków przynależności do pierwiastnika ideału (d) w Z/mZ dla 2≤m≤60 i d|m (porównanie potęg z podzielnością przez iloczyn różnych czynników pierwszych d). Zero rozbieżności. Kontrole te nie zastępują dowodów.
- Bez zmian TeX, etykiet, manifestu i rejestrów formalnych. Nie uruchamiano nowego CI ani kompilacji, nie oglądano PDF. Poprzedni raport pierwszej stabilizacji dokumentuje PASS algebry (47525432803), natomiast globalne bramki miały zgłoszenia spoza tego zakresu. Nie potwierdzano ich aktualnego stanu.
- Druga stabilizacja merytoryczna 2/2. Pozostaje odrębne potwierdzenie sceptyczne +1 i odbiór techniczny przed formalnym nadaniem E3/DG-01.
