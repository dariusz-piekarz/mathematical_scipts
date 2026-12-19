# ALG-18 — potwierdzenie sceptyczne (+1)

Źródło: 1878bf93e36c8f971384c0b2abef522c19889302 (2451 wierszy), identyczne z oboma czystymi odczytami stabilizacyjnymi. Weryfikacja 2026-12-05, przypięty stan ec06c0a0bbba422e2e8742aa93113d62226c1928.

## Próby podważenia wyników

- Płaskość nad PID: dowód nie zakłada skończonego generowania całego modułu; skończony świadek relacji tensorowej wystarcza. Nie rozszerza kryterium bezskrętności na dowolną dziedzinę. Domknięcie nad DVR: nawet gdy algebra otoczenia ma skręcenie, przeciwobraz ideału z lokalizacji daje iloraz bezskrętny; jednoznaczność dotyczy ustalonego podschematu włókna, a nie abstrakcyjnego typu izomorfizmu.
- Kryterium Hilberta: bez noetherowskości pierścienia po zmianie bazy wystarcza quasi-koherencja i skończone afiniczne pokrycie; argument o płaskim ograniczonym kompleksie zachowuje dokładność po niepłaskiej zmianie bazy. Odwrotność nad DVR wykorzystuje znikanie snopa skręcenia, a nie samą stałość wymiarów. Przykład nad niezredukowaną bazą poprawnie wyklucza nieuprawnione rozszerzenie odwrotności.
- Stożek normalny: algebra Reesa pozostaje bezskrętna względem k[t] nawet dla niezredukowanego A; iloraz przez t zachowuje wszystkie nieujemne stopnie. Przypadek I=A daje pusty stożek, I=0 daje X. Przykład ostrza wyklucza utożsamienie lokalnej wolności konormalnego z regularnością zanurzenia.
- Ciąg regularny: rozdzielono iniektywność przez filtrację i rachunek ilorazów potęg, następnie wykorzystano permutowalność wyłącznie w lokalnym pierścieniu noetherowskim. Indukcja po długości i stopniu nie odwołuje się do własnej tezy dla tego samego przypadku. Regularne zanurzenie nie wymaga regularności otoczenia.
- Deformacje pierwszego rzędu: warunek ker(eps)=eps M daje wolność również dla modułu dowolnego rzędu; klasyfikacja zanurzona odróżnia ideał od abstrakcyjnego typu algebry. Znaki działania derywacji są zgodne z definicją J_phi, w tym przy zmianie współrzędnej punktu podwójnego. Porównanie prezentacji przez P tensor Q nie zakłada niezależności, którą dowodzi.
- Wyższe rzędy: w dowodzie hiperpowierzchni nie zakłada się moniczności f; wystarcza jego niezerowość w dziedzinie P. Dowód przeszkody uwzględnia dowolne podniesienia x,y,z i dowolne poprawki przy t²: współczynnik przy y w (x²)z-x(xz) to t², więc sprzeczność pozostaje w każdej charakterystyce. Wniosek ograniczono do podniesień afinicznych.

## Niezależne kontrole obliczeniowe

- Liczba standardowych jednomianów stożkowej dla wszystkich stopni m=0,...,30: 2m+1 (31/31).
- Przestrzeń deformacji punktu podwójnego nad F_p, p=2,3,5,7: liczba klas po działaniu przesunięć współrzędnej odpowiednio 4,3,5,7. Zgodność z ilorazem przez (2x).
- Przeszkoda łączności: dla p=2,3,5,7 sprawdzono wszystkie 87 par współczynników stałych u_0,w_0 w pozostałości t²(y+u_0 z-w_0 x). Żadna para nie daje zera. Kontrola ilustruje rachunek symboliczny, nie zastępuje jego dowodu w dowolnej charakterystyce.

## Integralność

34 dowody, 13 przykładów, 11 sekcji; 66 unikatowych etykiet; 33 lokalne odsyłacze bez brakujących celów i bez odsyłaczy w przód; 22 różne cele kwalifikowane w 7 kanonicznych rozdziałach, wszystkie istnieją. Żaden z tych siedmiu rozdziałów nie zawiera bezpośredniego kwalifikowanego odsyłacza zwrotnego do ALG-18. Nie jest to globalna kontrola cykli.

Wynik: PASS, procedura stabilizacji 2+1 zakończona dla powyższego źródła. Nie wprowadzono zmian TeX. Formalne E3 i DG-01, integracja, kompilacja, CI i kontrola PDF pozostają otwarte. Nie nadano jeszcze statusów w centralnych rejestrach.
