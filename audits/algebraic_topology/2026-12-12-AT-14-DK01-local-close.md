# AT-14 — DK-01, sekcje 7–8 i domknięcie lokalne

12.12.2026. Przydział właściciela AT w planie 3ebbef7. Wejście 45b87fcd89d7a16c94021991b4e1db340c16cf5c; 30 grup doprecyzowań w daecc11e1dfc24e554c667d65765c97fe0c2521a (ebc452c503c5ef14a063d03266b6eae00b51aadb); sześć korekt końcowych w 843bfbc0b90ae792b3da0b3ab9ab893e5a94a373, blob 188fbf11d0160dedf6ca04ba03e632579f8c94cb. Historyczny odbiór [iteracja 99](2026-12-05-AT-14-E3-DG01-iteration-99.md) i [odbiór PDF](2026-12-07-AT-13-17-visual-acceptance.md); bez ponawiania całych E3/DG-01.

| Wiersze aktualne | Jednostka | Brak przed zmianą | R3 | S3 |
|---|---|---|---|---|
| 2990–3039 | Pierwszy kwadrat na trójkącie | porządek, porównanie kohomologii, restrykcja kocyklu do pojedynczego trójkąta | PASS | PASS |
| 3040–3083 | RP∞, RP^N | indeksy, konwencja dwumianowa, restrykcja w stopniu N | PASS | PASS |
| 3084–3116 | Parzystość | stopnie, zakres reguły Leibniza | PASS | PASS |
| 3117–3217 | Uwaga: Bockstein | współczynniki, dokładność kołańcuchów, naturalność, podniesienia, indeksy, przypadek q=0 | PASS | PASS |
| 3218–3236 | Sq¹Sq¹ | zakres m, baza jednomianów | PASS | PASS |
| 3237–3304 | Sq²Sq² | typy klas, indeksy, cofnięcia generatorów | PASS | PASS |
| 3305–3385 | CP∞ | typ klasy Cherna, zakres wzorów, przekrój, transwersalność, orientacja, indukcja i restrykcja | PASS | PASS |
| 3386–3418 | RP⁵ | typy klas, rozróżnienie wymiaru i parzystości | PASS | PASS |
| 3419–3465 | Cofnięcia | CW, klasyfikacja wiązki, UCT, zakres naturalności | PASS | PASS |
| 3466–3483 | Przypadek niejednospójny | grupa podstawowa, lokalne współczynniki, zakres | PASS | PASS |
| 3484–3501 | Granice wież | holim vs lim, zakres | PASS | PASS |
| 3502–3513 | Geometria algebraiczna | analogia a tożsamość konstrukcji | PASS | PASS |

Rewalidacja: na trójkącie wzór AW daje iloczyn wartości na dwóch kolejnych krawędziach; restrykcja ostatniego kocyklu jest kobrzegiem delta b dla b=(0,1,0), a b cup a ma wartość 1 na krawędzi [v1,v2]. Nie oznacza to zaniku na całym K. W RP∞ wzór dwumianowy wynika z wyboru i czynników Sq¹ w m czynnikach; dla RP^N rzut antypodyczny daje dwa arkusze nad otwartą komórką i zerowy brzeg modulo 2. Restrykcja w stopniu N także jest izomorfizmem. Sq¹ jest derywacją, nie homomorfizmem pierścienia. Bockstein: wolne unormowane grupy łańcuchów dają dokładność kołańcuchów; redukcje modulo 2,4 i identyczność w diagramie krótkich ciągów dają beta=rho beta_Z, a beta_Z rho=0. Dla q≥1 całkowity lift a ma wartości 0,1, delta lift/2 jest kocyklem, a na sympleksie daje (E−O)/2. Reguła parzystości diagonalnej daje binom(E,2)+binom(O,2) modulo 2; obie liczby E,O mają tę samą parzystość, więc tożsamość zachodzi. Pomocnicza kontrola JS dla 0≤E,O≤128 i parzystego E+O: 8321 par, 0 rozbieżności. Nie jest to dowód ogólny ani test repozytorium. Dla q=0 lift jest stały na składowych łukowych i Bockstein zanika. Wzory Sq¹Sq¹ i Sq²Sq² na jednomianach zweryfikowano, niezerowy przypadek na produkcie daje t⁴s²+t²s⁴ po obu stronach.

CP∞: w mapie afinicznej z_j≠0 współczynnik rzutu wektora v na prostą tautologiczną to conjugate(w_m)/||w||², w zerze pochodna poprzeczna jest rzeczywistym izomorfizmem; hipotezy thm:euler-zeros-16 (odczytano na blobie AT-11 86ce39eb155ae126f3da4c4a03d806e0618a2f0a) są spełnione, orientacyjny znak znika modulo 2. Parowanie z klasą fundamentalną i indukcja od punktu daje wartość 1, więc wszystkie potęgi u są generatorami w odpowiednich stopniach. W RP⁵ skorygowano mylące rozróżnienie: Sq²(t⁴) zanika również w RP∞, ponieważ binom(4,2)=6. Rozróżnienie czystej przeszkody wymiarowej uzasadnia już występujący kwadrat t⁶=Sq³(t³), którego współczynnik to 1, a zaniku z parzystości Sq¹(t⁴)=4t⁵. Zmienione zastosowanie sprawdzono lokalnie, bez rozszerzania zakresu teoretycznego. W RP² UCT w stopniu 1 ma zerowy składnik Ext z H_0=Z; homomorfizmy Z/2→Z/4 wysyłają generator na 0 lub 2, obie redukcje zerowe. Lokalne współczynniki są wyznaczone przez działanie pi_1; granica homotopijna i zwykła nie są utożsamiane. Sześć końcowych korekt (w tym brakujący początek display) odczytano na aktualnym blobie.

## Uzgodnienie zakresów i blobów

Odczytano siedem wcześniejszych raportów, ich granice i łańcuch wejść/wyjść są zgodne. Wszystkie następujące zakresy odnoszą się do aktualnego źródła; materiał poza zakresem kolejnej partii zachowano znakowo.

| Zakres | Raport | Końcowy blob |
|---|---|---|
| 1–714 | [sekcje 1–2](2026-12-12-AT-14-DK01-sections-01-02.md) | 8e7c52600158b371259d252a02d3b6dace42f997 |
| 715–926 | [sekcja 3](2026-12-12-AT-14-DK01-section-03.md) | d9a0b25f419448016beef620e4f802af13216b51 |
| 927–1409 | [sekcja 4](2026-12-12-AT-14-DK01-section-04.md) | d9f995f06e036b18bd951d43ec525dda7fa15243 |
| 1410–1734 | [sekcja 5](2026-12-12-AT-14-DK01-section-05.md) | c433c8a1c150dc4d3ee7d0800e788b5b1959969c |
| 1735–2099 | [sekcja 6 partia 1](2026-12-12-AT-14-DK01-section-06-part-01.md) | 1fcdbfe82b4e67dd9d3af616b1149ff231512e12 |
| 2100–2629 | [sekcja 6 partia 2](2026-12-12-AT-14-DK01-section-06-part-02.md) | 080b8a076824effcaf264cb25a207b565f09f6a9 |
| 2630–2989 | [sekcja 6 partia 3](2026-12-12-AT-14-DK01-section-06-part-03.md) | 45b87fcd89d7a16c94021991b4e1db340c16cf5c |
| 2990–3513 | niniejszy raport | 188fbf11d0160dedf6ca04ba03e632579f8c94cb |

Łącznie: 8/8 sekcji, 8/8 zakresów, 3513/3513 wierszy w konwencji split newline (z końcowym pustym wierszem), 10/10 środowisk proof, 15/15 przykładów, 17/17 etykiet. 193 grupy doprecyzowań i 51 korekt końcowych według raportów. Sekcje 1–6 bez zmian względem ostatniego odebranego bloba. Sekwencje label/ref/eqref/atlasref/begin/end identyczne względem wejścia bieżącej partii; stos środowisk oraz display pusty po statycznej kontroli. Lokalny DK-01 AT: 15/37 (poprzednio 14/37). Nie oznacza to zmiany formalnego rejestru.

Ograniczenia: brak wykonawczego checkoutu; ręczny odczyt, statyczne porównania i pomocnicze rachunki JS. Aktualne testy repozytorium, pełny resolver, CI/PDF, archiwa i rejestry nie zostały jeszcze rozliczone. Następnie techniczna kontrola przedodbiorcza AT-14, uzgodnienie zależności, testów i źródeł, aktualny CI/PDF, bez ponawiania odebranych dowodów. Właściciel AT pozostaje przy AT-14 do zamknięcia technicznego.
