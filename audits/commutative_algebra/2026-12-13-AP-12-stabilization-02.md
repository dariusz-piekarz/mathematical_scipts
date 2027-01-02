# AP-12 — druga stabilizacja nowej teorii (13.12.2026)

AP-owner, wyłącznie nieaktywny szkic. Odrębny odczyt po zamknięciu 01b, wejście 65b66e00682be2438a880698669de8beecf13dff, blob d32e48e529ffb7b83c3980b3450654034f134ccb. ITER6 14f3ce2772edb95d9ec56fd1c1d6e74ea8454723: AP-02 8e3db6109456cea2e30f50360be24672cff09d8e, AP-03 fab27aff85f00ad8f51f064afce1b47192234ec9, AP-05 51bad8d07f7e4f166b579dc60ff226485972984e, AP-11 ea461bc46df2ee3918db1955a1c3111c77b18405, AA-16 a814f9d6e56f33f7d7f580702c134fde3919cf07, DA-19 c3e85218031137391ea4d146570e58e951f454d8 — 6/6 identycznych blobów na obu drzewach. Dwa pierwsze środowiska proof występują znakowo w aktywnym DA-19; nie ponawiano ich dowodów.

| Jednostka | R3 | S3 | Kontrola drugiego odczytu |
|---|---|---|---|
| Wprowadzenie eliminacji | PASS | PASS | Typy podpierścieni, ideału generowanego i kontrakcji; skończona reprezentacja i operacje ciała; porządek leksykograficzny dla skończonych zmiennych, także jedyny jednomian przy pustym zbiorze. |
| ap:st:groebner-contraction | historyczny | PASS kontekstu | Zgodność zakresu z AP-11: dzielnik LM dla każdego niezerowego elementu; porządek eliminacyjny i ograniczenie. Bez ponawiania historycznego dowodu. |
| Definicja nasycenia | PASS | PASS | n=0 i h=0, wspólna potęga dla różnicy, przemienność dla mnożenia przez a; zero w ideale. |
| ap:lem:saturation-elimination | historyczny | PASS kontekstu | Lokalizacja dla niezerowego h w dziedzinie, nowa zmienna t, przypadek h=0 poza lokalizacją. Bez ponawiania historycznego dowodu. |
| Algorytm nasycenia | PASS | PASS | t pierwsza, P[t] ma przynajmniej jedną zmienną nawet gdy X puste; skończone G plus 1-th, porządek obliczalny, AP-11 Buchberger i kontrakcja; h=0 daje ideał jednostkowy. |
| Kontekst modułów | PASS | PASS | K, A, n, m i r jawne; A^0=0, standardowe bazy, zakres założeń do końca. |
| ap:def:syzygy-module | PASS | PASS | f w M^m, homomorfizm A^m do M, jądro jest podmodułem; m=0 daje 0. Nie wymaga skończoności M. |
| ap:st:syzygy-finite | PASS | PASS | AP-03 dotyczy skończenie generowanego modułu nad noetherowskim pierścieniem; A jest taki przez Hilberta, modułem jest A^m, nie dowolny M. |
| Kontekst ważonych jednomianów | PASS | PASS | Niezerowe g, LM i LC określone, wszystkie pary i współrzędne typowane, jeden porządek, brak par s=0/1. |
| ap:thm:groebner-syzygies | PASS | PASS | Redukcja S ma resztę zero; AP-11 daje LM(qg) <= LM(S) < L dla niezerowych q; LM iloczynu w dziedzinie. W syzygii tylko maksymalne iloczyny dają wkład do T, ich współczynniki sumują się do zera. i=min J, L_ij dzieli T; znak -c_j daje c_j/LC(g_j) przy współrzędnej j, suma przy i daje c_i/LC(g_i); każdy korekcyjny q ma wagę <T po przemnożeniu. Odejmowanie pozostaje w jądrze, dobre uporządkowanie kończy redukcję. s=0 oraz s=1 rozliczone osobno. |
| ap:thm:syzygy-transfer | PASS | PASS | U i V określają obrazy baz, oba złożenia mają właściwe typy; phi_f U=phi_g i phi_g V=phi_f. Obie rodziny w jądrze; dla a w jądrze Va w Syz(g), a=U(Va)+(id-UV)a. H dowolny generator, puste listy i zerowe f zgodne. |
| Algorytm śledzenia generatorów | PASS | PASS | AP-11 usuwa zera i zachowuje listę aż do zwrócenia zbioru; śledzenie pozycji pozwala wybrać reprezentanta każdej końcowej wartości, również przy powtórzeniach. Tożsamość dla całej reszty daje phi_f(b_new)=r. Kolumny U i V mają rozmiary m×s oraz s×m; dzielenie f_i w I daje resztę zero, dla pustej bazy f_i=0. Skończoność i efektywność dzielenia oraz Buchbergera zachowane; q_ijk i H obliczalne. |

Druga stabilizacja: 10/10 nowych jednostek (w tym 3/3 nowych numerowanych dowodów), 2/2 historyczne dowody DA zachowane wraz z rewalidowanym kontekstem. R3/S3 12/12 w rozliczeniu łącznym; bez koniecznych korekt. 7/7 unikatowych etykiet, 4/4 lokalnych ref i 13/13 różnych kwalifikowanych celów istnieją fizycznie w sprawdzonych źródłach. Zakres przykładów pusty; nie nadano E3. Kontrola statyczna, bez checkoutu i wykonawczych walidatorów. Żadnych zmian TeX, aktywacji, formalnego przeniesienia DA, aliasów ani rejestrów produkcyjnych; CI/PDF/produkcyjny resolver otwarte.

Następnie odrębny sceptyczny odbiór nowej teorii, bez powtarzania odebranych dowodów DA; następnie uzgodnienie właściciela, formalna migracja i techniczny odbiór.
