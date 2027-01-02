# AA-01–04 — sceptyczny odbiór pierwotnych napraw i uzupełniająca kontrola dowodów

Właściciel AA-DK01-R3S3-2026-12-08. Stan wejściowy e079ad9177c67f95f9cbec54b73a1eb772cc37a9, plan aadd4ae01189deac5503191a11138024d3592123. Odczyt wszystkich 58 środowisk proof na wejściu pod kątem kompletności lokalnych konstrukcji R3/S3, a nie powtórzenie historycznego E3/DG-01.

## Odbiór pierwotnego zakresu

Mapa 27 jednostek z raportu 32b5bae40a684cbe729b8a8b62a59215450141d8 pozostaje podstawą. Uzupełniono T2 AA02-T03 (789–798, kontekst 800–831) i E+1 AA03-E02 (397–413, kontekst 259–290,327–371). R3/S3 PASS lokalnie. AA02-T03 odrębnie sprawdzono ponownie po zapisach, w nowym blobie 794–803, z kontekstem 805–842: komutator jest elementem G, zbiór generatorów podgrupy pochodnej jawny, centrum i podgrupa pochodna normalne, nie utożsamia się zbioru samych komutatorów z generowaną podgrupą. Definicja zachowuje sens również dla grupy trywialnej. AA03-E02: jądro działania przez sprzężenie to centrum, a faktoryzacja ma wartości w Aut(G), nie jedynie Sym(G); nie wymaga skończoności G. 

Sceptyczny odczyt teorii: AA-01 (7 jednostek) — typy złożenia, rozwiązania lewo- i prawostronne, definicja permutacji i znak (n=1), rząd nieskończony, klasy modulo d (d=1), izomorfizm cykliczny; AA-02 (6) — działania na klasach, jednostki i ich grupa (gcd, n=2), uwaga Fermata, drugi izomorfizm (H nie musi być normalna), komutator i centrum; AA-03 (1) — lewe działanie, także na zbiorze pustym; AA-04 (3) — formalne wielomiany i współczynnik dwumianowy (a=0), definicja prostoty, twierdzenie o rzędzie 30 (rozłączne rodziny elementów). Odczyt bez dalszej korekty w 17/17 jednostkach. W połączeniu z poprzednimi fazami lokalne T2 i sceptyczny odczyt 17/17; E1 i E+1 10/10. Nie są to formalne statusy DK-01, DG-01 ani E3.

## Pokrycie środowisk proof na wejściu

| Rozdział | Środowiska proof | Zakresy proof (wiersze w refie wejściowym) | Wynik dodatkowego odczytu |
|---|---:|---|---|
| AA-01 | 12 | 85–104,128–158,245–267,289–334,484–490,509–521,605–619,635–652,660–671,681–705,714–727,736–750 | Bez nowej korekty; konstrukcje potęg, podgrupy generowanej, przeciwobrazu w Z, minimalnego dodatniego elementu i Bézouta mają jawny lub jednoznacznie dziedziczony kontekst. |
| AA-02 | 23 | 38–66,76–94,150–162,169–178,186–193,219–222,264–297,304–314,322–330,341–359,421–433,443–457,494–502,517–547,555–562,608–620,651–668,692–710,718–730,742–771,806–831,847–863,885–907 | Dwie korekty poniżej; pozostałe konstrukcje warstw, ilorazów, homomorfizmów i faktoryzacji mają właściwe typy i ramy. |
| AA-03 | 11 | 38–50,145–160,173–187,250–256,272–290,347–371,428–438,454–469,476–484,491–499,535–559 | Bez nowej korekty; stabilizatory, faktoryzacja działania, normalizatory, równanie klas i zliczanie par mają właściwe konteksty. |
| AA-04 | 12 | 46–58,66–113,167–176,194–241,252–301,354–364,376–399,423–470,478–485,608–640,697–722,731–759 | Dwie korekty poniżej; konstrukcje stabilizatorów podzbiorów, działań Sylowa i argumenty zliczające zachowują ustalone ramy. |

58/58 środowisk odczytanych; liczba środowisk nie jest liczbą wszystkich jednostek DK-01. Nie nadawano formalnego PASS wszystkim konstrukcjom na podstawie samego pokrycia. 

## Cztery dodatkowe jednostki wymagające korekt

| ID | Wiersze wejściowe | R3 | S3 | Zapisana korekta |
|---|---|---|---|---|
| AA02-DK-P01 | 211–222 | bez nowej usterki twierdzenia | korekta | Wniosek o rzędach elementów grupy rzędu 2p: zastąpiono błędne wskazanie poprzedniego wniosku (dotyczy grupy rzędu pierwszego) jawnym odsyłaczem aa:wn:rzad-dzieli. |
| AA02-DK-P02 | 732–771 | uzupełnienie uzasadnienia przeciwdziedziny | korekta | W odpowiedniości podgrup utożsamiono H/N z podzbiorem warstw w G/N; jawnie K≤G/N, x,y∈q^{-1}(K), oraz N⊆q^{-1}(K), ponieważ q(n)=N∈K. |
| AA04-DK-P01 | 60–113 | bez nowej usterki twierdzenia | korekta | W działaniu C_p na krotkach określono j∈Z, odwrotność T^{p−1}, odróżniono generator t od odwzorowania T. |
| AA04-DK-P02 | 725–759 | bez nowej usterki twierdzenia | korekta | Działanie na X=G/H, bijekcja b:X→{1,…,p}, rho(g)=b∘T_g∘b^{-1}; wyjaśniono równość jąder, zamiast niejawnej identyfikacji Sym(X) z S_p. |

Pięć rzeczywistych zamian: AA-02 dwie, AA-04 trzy. Cztery dodatkowe jednostki rozlicza się osobno od 22 pierwotnych zgłoszeń; nie zmieniamy historycznego mianownika 145 bez konsolidacji. Pierwsza stabilizacja czterech dodatkowych jednostek jeszcze niezaliczona — odczyt po zapisie był kontrolą zapisu i zakresu, nie odrębnym czystym odbiorem. Zachowano pierwotne dane i argumenty matematyczne; nie dodano hipotez. 

## Stan po zapisie

| Rozdział | Blob końcowy | Commit źródła |
|---|---|---|
| AA-01 | 21bcc5baacf3af094ee75e096a953b20a2dea58a | bez zmian |
| AA-02 | add7183ff44a6b951818109fc2b00bd92425c367 | f04eb7eb5de9df30532c43c7abe7a2105dd7cdca |
| AA-03 | 11b4178f0c6a9959a97d7f23799c1a45c0f58a95 | bez zmian |
| AA-04 | f299ba1e7a1028e7aabf6c6e98b8aab5a3bdbb1c | 526bf3289398d32693b030034201aee944b1f343 |

Odczyt wspólnego stanu bf9f9d76e519836dd67e8d50915399e0151cf873: 4/4 bloby zgodne, 96/96 etykiet zachowane, sekwencje begin/end zachowane, 58 środowisk proof, nowy ref aa:wn:rzad-dzieli istnieje. Wszystkie 27 wcześniej mapowanych zakresów tekstowych są identyczne po zapisie (porównanie dokładnych ciągów). Zmiana w Cauchym nie zmienia działania T_p użytego w przykładzie, lecz precyzuje jego ramy; nowa reprezentacja na warstwach nie zmienia jądra. Zachować odczyty pierwotnych jednostek w tym zakresie; pełny formalny manifest zależności/P2 nie został wykonany. Nie powtarzano rachunków historycznych. 

DK-01 nadal otwarty: wymagane czyste odczyty 2+1 czterech dodatkowych jednostek, rozstrzygnięcie konwencji pustej półgrupy, uzgodnienie pełnej mapy formalnej i odbiór techniczny. Nie uruchomiono dodatkowego CI, nie sprawdzano PDF ani automatycznych przebiegów, nie zmieniano formalnych rejestrów i manifestów. 
