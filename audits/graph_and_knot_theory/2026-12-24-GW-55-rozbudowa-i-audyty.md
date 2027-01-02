# GW-55 — dyskretny rachunek form różniczkowych

Data: 24 XII 2026. Nowy rozdział po GW-16, przed GW-17.
Zakres: 5 sekcji, 3 definicje, 8 stwierdzeń, 2 wnioski, 10 dowodów, 1 przykład, 1 autorski rysunek TikZ. Rekonstrukcja Whitneya w stopniach 0 i 1; bez nieuzasadnionych twierdzeń o zbieżności.

## M1 — audyt matematyczny (cały rozdział)
- Kołańcuchy jako przestrzenie dualne łańcuchów, kobrzeg i kwadrat zerowy. Całkowanie form gładkich przez ograniczenia gładkiej triangulacji; zgodność znaków ze Stokesem, stopień 0 osobno przez twierdzenie podstawowe rachunku całkowego, stopień najwyższy i zerowy cel. Brak injektywności dla wszystkich form: skończony wymiar kołańcuchów 0 i nieskończony wymiar funkcji na rozmaitości dodatniego wymiaru.
- Komórki dualne barycentryczne: punkt dla trójkąta, dwa odcinki dla krawędzi, stożek nad cyklem ogniwa wierzchołka. Relacja ścian i rozłączność względnych wnętrz wynika z najmniejszego sympleksu łańcucha. Znak dla e: prawa do lewej, dla v: przeciwny do znaku incydencji e:v. Izomorfizm H^p z H_{2-p} po przejściu od łańcuchów do ilorazów.
- Środki okręgów opisanych: trójkąty ostrokątne, sześć niezerowych trójkątów na każdej ścianie. Kawałkami afiniczny homeomorfizm z podziału barycentrycznego zachowuje orientację. Długość dualna przez promień i twierdzenie Pitagorasa, połowa długości pierwotnej razy suma kotangensów. Pola dodatnie i addytywne.
- Metryka diagonalna: G0 pola dualne, G1 wagi kotangensowe, G2 odwrotności pól pierwotnych. Izomorfizm gwiazdy z pierwotnej do dualnej przestrzeni kołańcuchów, dokładna odwrotność, sprzężenie G_{p-1}^{-1}D_{p-1}^T G_p. Dualny kobrzeg wnosi znak (-1)^p, nie znak właściwy dla brzegu p-komórki. Twierdzenie Hodge'a z GW-16 stosowalne dzięki dodatnim iloczynom skalarnym. Nie utożsamiamy masy barycentrycznej z masą dualną.
- Rekonstrukcja Whitneya: zgodność ograniczeń stycznych na krawędziach, odtwarzanie wartości na wierzchołkach/całek po krawędziach, identyczność dW0=W1d0 przez sumę współrzędnych barycentrycznych, dodatnia określoność całkowych iloczynów skalarnych także przy rozwartokątności. Forma na dokładnych kołańcuchach daje tę samą macierz L na mocy wzoru energii GW-54, nie równość pełnych metryk na C^1.

## M2 — powtórny audyt sceptyczny
- Kontrola znaków przez niezależne zestawienie macierzy brzegowych pierwotnych i dualnych na sferach dwustożkowych z losowymi orientacjami krawędzi; oba złożenia brzegów zerowe. Sprzężenie porównane z wyrażeniem przez dualny kobrzeg i sprawdzone przez definicyjną równość iloczynów skalarnych.
- Sprawdzono, że dualność na kohomologii jest następstwem bijekcji jąder i obrazów, bez założenia równości samych znaków w obu stopniach. Brak brzegu i orientowalność jawne; brak twierdzeń o przypadku ogólnym.
- Niezależnie wyznaczono środek okręgu opisanego z równań kwadratów odległości dla 1500 ostrych trójkątów; porównano połowę kotangensa z odległością od boku i sumę sześciu pól z polem trójkąta. Kontrola rekonstrukcji Whitneya na trójkącie odniesienia przez dokładną arytmetykę wymierną. Osobno wyprowadzono widmo czworościanu z macierzy 4I-J. Uwaga o ograniczeniach ostrokątności odróżnia nieujemność wag od ścisłej dodatniości miar.
- Test GW55: 352 dokładne przypadki dualności/sprzężenia + 1500 przypadków metryki/Whitneya; trzy wektory niezależne o sumie zero i wektor stały dla czworościanu. Testy są kontrolą przykładów/modeli, nie zastępują dowodów.

## DG-01 — dwa przejścia
1. Obiekty, dziedziny, kowymiar i orientacje: C^p, d_p, I_p, P_p, D_c, *p, delta_p, Gp, Wp, Bp. Wymiar triangulacji, lokalne gładkie ograniczenia, jawne mapy parametryzacji. Rozróżnienie sympleksu, jego realizacji, komórki dualnej i macierzy. Miara punktu 1, długości i pola dodatnie w części ostrokątnej. Sympleksy niższego wymiaru zawarte w trójkątach, więc odtwarzanie Whitneya nie traci informacji.
2. Przejście po dowodach i odsyłaczach: definicja gładkiej triangulacji i ogniwo GW-13, energia GW-54, macierz sztywności i twierdzenie Hodge'a GW-16. Każde użycie sprawdzone w źródle. Sprawdzone ograniczenia naroży przy Stokesie, rozkład dualny jako regularny rozkład komórkowy i znaki, przejście do ilorazów, dodatniość, odwrotność i sprzężenia, warunki twierdzenia Hodge'a, niezależność orientacji Whitney. Doprecyzowano dziedziny i zmienne wszystkich 7 całek.

## E3/R3/S3
- Przykład czworościanu: pola dualne = pola barycentryczne wyłącznie w tym symetrycznym przypadku, wagi 1/sqrt(3), widmo 0 oraz 16/(3a²), sprawdzone zarówno symbolicznie, jak i numerycznie. Rysunek z dwoma trójkątami: rzeczywiste barycentra i środki okręgów opisanych w układzie euklidesowym; położenia obliczono ze współrzędnych; orientacja od prawej do lewej. Wyjaśniono granice przydatności obydwu konstrukcji.
- R3 polszczyzna, pełne nazwy, identyczność, niezdegenerowany, odwzorowanie/mapa zgodnie z kontekstem. Usunięto niefortunne określenie długości podpisanych, użyto długości ze znakiem.
- S3: jednostki geometryczne, znaki, normalizacje, przestrzenie i matematyczne różniczki; ręcznie sprawdzono 7 całek w rozdziale: wyraźna dziedzina, zmienna i miara/klasyczna różniczka. Wyeliminowano symboliczne całki bez podania zmiennej. Context scan GW55 i delta GW16: zero.
- Reader 55 dokumentów, 1303 etykiety, 1072/1072 odsyłaczy rozwiązanych; zero duplikatów, błędów i ostrzeżeń. Strict: 55/55 źródeł i zgodny katalog, zero błędów blokujących. Znany forward-reference GW16→GW55 (cel istnieje) jest zamierzonym odsyłaczem prospektywnym; wyłącznie ta zmiana w GW16 wymaga rewalidacji.
- CI i formalne rejestry: odbiór po dedykowanym workflow i wszystkich bramkach zakresowych. 
- Skład pełnego GW po zmianie, dwa końcowe przebiegi bez ostrzeżeń i błędów; 623 strony, 4253450 B. Kontrola obrazu wszystkich stron fizycznych 410–426 (GW16, GW55 i początek GW17): poprawne wzory, polskie znaki, odsyłacz GW16→GW55 i rysunek dualny. Bez nowych tekstowych usterek składu.

## Odbiór formalny
Źródłowy commit ITER6 0102b2d12251e5a4c90a60ca0511169e53b90416; blob GW55 ac70295f3b11445a2e56ab18a4747f829b0a5ce2; delta GW16 ec2514e8ba8ae464058cee9d8070df827b1bfcd3. Zdalny odczyt 12 zmienionych ścieżek potwierdził zgodność.
- GW55 dedykowane CI [51676103541] — 159739930411: modele, strict PASS.
- GW16 delta CI [51676103535] — 159739930249: dedykowane modele, poprzednie testy Hodge'a, strict PASS. Matematycznych audytów nie powtarzano dla jednowierszowego odsyłacza.
- Canonical [51676102906] — 159739928881 PASS, indeks i bramka nowych odsyłaczy; notation 51676103076 PASS, Polish 51676102796 PASS, scope contract 51676102814 PASS.
- Routery 1/3 51676103175, 2/3 51676103198, 3/3 51676103173 PASS. Graph-global structural 159740559900 oraz pełny PDF i samodzielny renderer wszystkich figur 159740559923 PASS; graph-algorithms 159740569696 PDF i 159740569701 finite models PASS. Weryfikacja odpowiada dokładnemu checkoutowi źródłowemu.
- Niezależne, wcześniej istniejące błędy: stale linear_algebra_manifest.json (job 159739929846), abstract_algebra_manifest.json (159739928885), algebraic_geometry_manifest.json (159739928374). TS manifest PASS. Nie są zmianami GW55. Globalny test aplikacji 51676102999 jest nadal w toku w chwili tego odbioru zakresowego; nie deklarujemy pełnego globalnego odbioru aplikacji.
- Status: GW55 accepted/verified/E3 w zakresie rozdziału; delta GW16 ponownie zweryfikowana; O nieoceniane.
