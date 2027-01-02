# LIE-27 — uzupełnienie dowodu grupy 3 (10.12.2026)

Właściciel LIE-owner. Migawka d73bb5109a352ff0b3f29763b1e6ee4f27e44c13, blob wejściowy 4e7cf25278a1d3c8bc999257e3b49f096e737c77, blob po zmianie 8ad1780062860fe24f68d102c0064b4782648982.

Zastany stan: grupy 1–3 zapisane; nie odtwarzano ich ponownie. Dodano jeden konieczny dowód ograniczenia wymiaru Hom modułów Verma przez 1 dla dowolnych dwóch wag (lie:lem:o-verma-hom-dimension). Nie korzysta on z kryterium Bruhata ani z rezolucji BGG. Cztery kroki: filtracja PBW i symbol; parowanie Killinga oraz derywacje na wielomianach; usuwanie składowych wyższej wysokości przez skonstruowaną trójkę sl2 (bez zakładania istnienia głównej trójki jako twierdzenia); jednoznaczny jednomian o wadze różnicy i odejmowanie symboli.

R3/S3 przy tworzeniu: jawne dowolne wagi, dziedziny i przeciwdziedziny, filtracja F_{-1}, stopień 0, przypadek rzędu 1, niezerowe współczynniki w części gęstej i wielomianowe przedłużenie, skończona eksponenta, zakres surjekcji operatora E. Nie jest to odrębny audyt naprawczy ani stabilizacja. Weryfikacja nowego zakresu: 13/13 różnych celów ref w sprawdzonych źródłach, stos środowisk i bilans klamer poprawne, 20 unikatowych etykiet. 1330 wierszy wraz z końcowym pustym, 14 bloków proof.

Zależności odczytane na migawce:
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 60631c157127233a44827c472ed5f17fa94b1344
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a

Nadal otwarte: równoważność istnienia homomorfizmu i nierówności w mocnym porządku Bruhata (nie wynika z odbić prostych); następnie grupa 4. Nie dodano przykładów, nie aktywowano szkicu, nie nadano E3/DG-01/DK-01, nie zmieniano rejestrów produkcyjnych. Pełny skan archiwów, produkcyjny resolver, wykonawcze CLI, P2 i CI/PDF otwarte. Celowana kontrola właściciela: LIE-12 (konstrukcja Verma, prosty iloraz, brak omawianego kryterium wymiaru Hom), wcześniejszy preflight LIE-27; nie deklarujemy pełnego przeszukania archiwów.
