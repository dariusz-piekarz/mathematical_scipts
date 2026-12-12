# AL-17 — pierwsza stabilizacja twierdzenia Perrona

Data: 2026-12-07. Blob 9a4e07619eda64faff518ce4a0813e0aefd56146. Odrębny odczyt po [audycie naprawczym](2026-12-07-AL-17-perron-repair-01.md). Bez zmian TeX.

## 17.8 — PASS

Niezależna kontrola oszacowania przez podobieństwo: dla u>0, D=diag(u) jest odwracalna, B=D^{-1}AD jest nieujemna, a suma i-tego wiersza B wynosi (Au)_i/u_i. Dla pary własnej Bz=lambda z norma maksimum daje |lambda| ||z||_inf <= max_i sum_j b_ij ||z||_inf. B i A są podobne; to potwierdza wynik bez dodatkowej hipotezy o odwracalności A. Równoważności stożkowe sprawdzono oddzielnie: test wszystkich e_j jest konieczny i wystarczający dzięki nieujemnym współczynnikom kombinacji. Przypadek n=1 i A=0 nie powoduje dzielenia przez zero.

## 17.9 — PASS

1. Niech S oznacza dodatnią część sympleksu. M>=nm>0, stąd m/M<=1/n i obcięty sympleks jest niepusty. Na nim mianowniki dodatnie, maksimum skończonej rodziny ciągłych funkcji ciągłe. Podpoziomica zawiera x0; poza nią f>M. Minimum istnieje globalnie i jest dodatnie.
2. Jeżeli Au<=ru i nie ma równości, to d=ru-Au jest niezerowy nieujemny; każdy element Ad jest dodatni. Po podzieleniu A^2u<rAu przez dodatnie współrzędne Au i normalizacji otrzymujemy f(w)<r. Sprzeczność. Nie użyto twierdzenia Perrona w dowodzie istnienia.
3. Niezależna kontrola dominacji: macierz C=r^{-1}D^{-1}AD ma dodatnie elementy i sumy wierszy 1, gdzie D=diag(u). Dla Cz=mu z i |mu|=1, współrzędna o największym module jest kombinacją wypukłą wszystkich z_j o tym samym maksymalnym module. Równość w nierówności trójkąta wymaga wspólnej fazy, więc wszystkie z_j są równe. Zatem mu=1, a przestrzeń własna jest jednowymiarowa. Potwierdza argument źródłowy, także dla zespolonych wartości własnych.
4. A^T dodatnia, widmo identyczne; dodatni v z A^T v=rv istnieje na mocy już udowodnionej części. Rzut P=u v^T/(v^T u) spełnia P²=P i AP=PA=rP. W szczególności obraz i jądro są niezmiennicze, rozkład bezpośredni i w drugim składniku brak r. Weryfikuje prostotę algebraiczną bez założenia diagonalizowalności A. Dla n=1 drugi składnik ma wymiar zero.
5. Wagi v_i x_i/(v^T x) są dodatnie i sumują się do 1; średnia ilorazów daje r. Jeżeli x>0 jest wektorem własnym, jego wartość własna to r. Jednoznaczność z dokładnością do dodatniego czynnika wynika z jednowymiarowości.

## Odbiór

2/2 sekcje, 2/2 dowody pierwszej stabilizacji PASS. Zachowano poprzednią kontrolę rachunkową przykładu (nie powtarzano). Bilans środowisk nowej części poprawny. CI AL/TS 47861460138 PASS na niezmienionym blobie. Formalny odbiór i wizualna kontrola PDF otwarte. Następnie druga niezależna stabilizacja, potem sceptyczny odbiór teorii i przykładu.
