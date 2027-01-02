# LIE-27 — pierwsza stabilizacja, grupa 3/5, partia 1 (11.12.2026)

LIE-owner; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex, aktualny blob 2d3cfb4bb7d9d88f948a792d1c4b0374d67d2ff5, bez zmian. Odrębny odczyt wierszy 1048–1885 (838 wierszy, 8 dowodów), na podstawie zakresu repair-03a. Standardy i aktualne rejestry odczytano w zakresie zadania.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| 1048–1075, kontekst Weyla | PASS | PASS | Forma Killinga, rzeczywisty model korzeni, zgodność wzoru odbicia z realizacją, przedłużenie zespolone. |
| 1076–1091, działanie przesunięte | PASS | PASS | Dziedzina, przeciwdziedzina, aksjomaty działania i odwrotność. |
| 1092–1134, Casimir | PASS | PASS | Równość rho(h_i)=1, niezmienniczość formy, warunek konieczny dla niezerowego Hom bez implikacji odwrotnej. |
| 1135–1159, Bruhat | PASS | PASS | Długość, rozkład zredukowany, domknięcie kroków przez wszystkie odbicia, antysymetria. |
| 1160–1223, Hom i zanurzenie | PASS | PASS | Własność uniwersalna do cyklicznego podmodułu, ewaluacja, przypadek v=0, PBW i brak dzielników zera, właściwa kolejność ba. |
| 1225–1279, odbicie proste | PASS | PASS | Niezerowość monomu PBW, komutator sl2, brak korzenia o mieszanych znakach, anihilator podalgebrą; przypadki m=0 i m<0. |
| 1280–1554, wymiar Hom, krok 1 | PASS | PASS | Filtracja PBW, rzut na n-, derywacja symbolu, obniżenie stopnia dla składowych z h+n+, stopień 0. |
| 1280–1554, krok 2 | PASS | PASS | Parowanie Killinga, identyfikacja z wielomianami, znak [z,x], skończona eksponenta, niezmienniczość przez pochodną. |
| 1280–1554, krok 3 | PASS | PASS | Konstrukcja trójki sl2 dla wszystkich a_i niezerowych, surjekcja między dodatnimi wysokościami, eliminacja składowych w rosnącej wysokości, przypadek H_max=1, tożsamość wielomianowa. |
| 1280–1554, krok 4 | PASS | PASS | Waga symbolu, jedyny monom w generatorach prostych, proporcjonalność i odejmowanie obniżające stopień. |
| 1556–1629, znak odbicia | PASS | PASS | N=ell przez odbicia proste, pary korzeni odwracanych przez dowolne odbicie, dodatniość współczynnika, wkład pary, przypadek ujemny. |
| 1631–1670, krata i znaki | PASS | PASS | Całkowitość wartości na wszystkich korzeniach sprzężonych, rzeczywistość wag, regularność ścisłej dominacji. |
| 1671–1714, przestawianie potęg | PASS | PASS | Lokalna nilpotentność komutatora, iterowany Leibniz, dwumian operatorów, t=q+n, lewy ideał i a=0. |
| 1716–1771, przenoszenie zanurzeń | PASS | PASS | Przypadek n<0 przez składanie, n>0 przez obraz T, podnoszenie lub obniżanie wykładnika, niezerowy skalar k(m-k). |
| 1773–1885, istnienie Bruhata | PASS | PASS | Regularność lambda+rho, zredukowany rozkład, dodatniość kroków, pierwsza zmiana znaku różnicy, sprzężenie odbicia, przenoszenie po dalszych krokach; nie użyto konieczności Bruhata. |

Bez nowych defektów wymagających korekty; źródło pozostaje niezmienione. Sprawdzono 31/31 różnych ref/eqref, 8 wewnętrznych i 23 zewnętrzne; odczytano sformułowania zewnętrzne, porównano 9/9 blobów z repair-03a. Zależności:

- chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex: 00d7ba943406312085218c36b25ec1664bbd7e42
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 60631c157127233a44827c472ed5f17fa94b1344
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/lie_algebras/10-reprezentacje-wagi-najwyzsze.tex: 6acaf291bdbf941ce699c1afdfc920d43e271e8f
- chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex: 9bc75d67cb910f72920df49aa20a638275be8075
- chapters/pl/lie_algebras/14-mianownik-weyla.tex: 9701535887b55b1c76f65f20bda54bd4ddfcb965
- drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a

Kontrola statyczna JS: 56 unikatowych etykiet, 50 dowodów całości, 8 dowodów partii, stos środowisk i bilans klamer partii PASS. Pierwsza stabilizacja: 2/5 grup zamknięte, grupa 3 partia 1/3, 18/50 dowodów, pokrycie do wiersza 1885 z 5565. Pełne rundy 0/2, sceptyczny odbiór 0. Bez aktywacji i zmian formalnych rejestrów; resolver, archiwa, CLI, P2, CI/PDF otwarte. Następnie pierwsza stabilizacja grupy 3 partia 2, antyinwolucja, rzut PBW, forma i wyznacznik Szapowałowa (3 dowody).
