# LIE-27 — istnienie zanurzeń w mocnym porządku Bruhata (10.12.2026)

Właściciel LIE-owner. Migawka 0f10778ad5c814f8906add10e83a9e66bfed1696, blob wejściowy 8ad1780062860fe24f68d102c0064b4782648982, blob po zmianie 83c4b8e5964690bd11de22742be8a8bab5164188.

Dodano cztery dowody: znak dowolnego odbicia względem długości (liczenie inwersji i par korzeni), przestawianie potęg f_i przez lokalnie nilpotentną derywację, przenoszenie zanurzeń przez odbicia proste, istnienie zanurzeń dla każdego kroku Bruhata. Dodatkowo uzasadniono całkowitość i znaki wartości na wszystkich korzeniach. Wykorzystano metodę Humphreysa, GSM 94 (2008), sekcje 4.5–4.6, dla przypadku całkowitego regularnego. W połączeniu z poprzednim dowodem wymiar Hom jest równy 1 w kierunku u <=_B v. Nie korzysta się z dokładności BGG. Implikacja odwrotna pozostaje otwarta, wskazano twierdzenie o silnym powiązaniu wag, sekcje 5.1–5.2 i filtrację Jantzena. Zgodność złożonych zanurzeń do niezerowego skalara nie wymaga już tego wyniku zewnętrznego.

R3/S3 przy pisaniu: jawne zakresy wag, równość i przypadek pustego wyrazu, znak dla odbicia nieprostego, pary korzeni, przypadki m,t i n, bez dzielenia przez element algebry obwiedniej, regularność i całkowitość w całej orbicie, warunki przenoszenia zanurzeń i kierunek Bruhata. Nie jest to odrębny audyt. Kontrola statyczna: 13/13 różnych celów ref nowej partii, stos środowisk i bilans klamer poprawne, 24 unikatowych etykiet, 1619 wierszy z końcowym pustym, 18 bloków proof.

Zależności odczytane na migawce:
- chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex: 00d7ba943406312085218c36b25ec1664bbd7e42
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/lie_algebras/10-reprezentacje-wagi-najwyzsze.tex: 6acaf291bdbf941ce699c1afdfc920d43e271e8f
- chapters/pl/lie_algebras/14-mianownik-weyla.tex: 9701535887b55b1c76f65f20bda54bd4ddfcb965
- drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a

Kontrola właścicieli: wcześniejszy preflight LIE-27 i celowany odczyt LIE-01,05,10,14; nie deklaruje pełnego skanu archiwów. Bez aktywacji, nowych przykładów, formalnych E3/DG-01/DK-01 i zmian produkcyjnych rejestrów. Pełny resolver, skan archiwów, CLI, P2, CI/PDF otwarte. Następnie dowód konieczności Bruhata (przygotowanie potrzebnego fragmentu teorii formy kontrawariantnej i silnego powiązania), później grupa 4.