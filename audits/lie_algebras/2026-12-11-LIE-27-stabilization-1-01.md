# LIE-27 — pierwsza stabilizacja, grupa 1/5 (11.12.2026)

LIE-owner; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex, aktualny blob eb4eec192637b71d21129426d8bf198735915fb4. Zakres 1–546, 5 dowodów, 9 grup jednostek. Odczyt odrębny od audytu naprawczego repair-01 i od końcowego raportu repair-04d-05-final. Odczytano AGENTS, standardy DG-01, DK-01, terminologię, CI, standardy przykładów, plany oraz rejestry w zakresie zadania. Nie zmieniono źródła. Nie uzyskano bezpośredniego odczytu starego blobu b600a017 jako ref; zakres sprawdzono w całości na aktualnym blobie, bez polegania na założeniu jego identyczności.

| Wiersze | Jednostka | R3 | S3 | Kontrola dowodu i szczegółowości |
|---|---|---|---|---|
| 1–54 | Kontekst i rozkład trójkątny | PASS | PASS | Niezerowa półprosta algebra nad C; wybór regularnego wektora, przeniesienie bazy, równość wymiarów, zastosowanie rozkładu trójkątnego. |
| 55–72 | Q+, porządek, wysokość | PASS | PASS | Monoid, antysymetria przez niezależność korzeni, wysokość dobrze określona. |
| 74–87 | U i działanie | PASS | PASS | Właściwa konwencja lewych modułów, zanurzenie PBW, zgodność działania po ograniczeniu. |
| 91–126 | Definicja O | PASS | PASS | Wagi dla dowolnego h-modułu, algebraiczna suma prosta, skończone generowanie, lokalna skończoność, morfizmy i przypadek zerowy. |
| 128–203 | Podmoduły i ilorazy | PASS | PASS | Działanie na klasach, interpolacja Lagrange'a na skończonym nośniku, istnienie h_0, przypadki puste, bezpośredniość sumy w ilorazie, izomorfizm przestrzeni wagowych. |
| 205–222 | Przesuwanie wag | PASS | PASS | Tożsamość reprezentacji i znak korzenia; uwzględniono xv=0. |
| 224–322 | Ograniczenie wag | PASS | PASS | Generatory wagowe, skończenie wymiarowe E stabilne względem h i n+, uporządkowanie PBW, dolne jednomiany i ograniczenie wykładników przez wysokość, M=0. |
| 324–438 | Noetherowskość | PASS | PASS | Filtracja PBW, jednorodny ideał gr I, twierdzenie Hilberta dla gr U, podnoszenie jednorodnych generatorów, indukcja z F_-1=0, przejście od ideałów do podmodułów wolnych i skończenie generowanych. |
| 440–546 | Abelowość | PASS | PASS | Zamknięcie na podmoduły i ilorazy, lokalna skończoność, sumy proste, obiekt zerowy, pełność, własności uniwersalne jąder i kojąder, kanoniczny izomorfizm koobrazu z obrazem i dokładność. |

Kontrola zależności: 18/18 różnych ref/eqref, 3/3 atlasref źródłowo; porównano 10/10 blobów z repair-01. Ponownie odczytano m.in. sformułowania o bazie układu korzeni, realizacji rzeczywistej, rozkładzie trójkątnym, PBW, algebrze stowarzyszonej, modułach nad U, bazie algebry symetrycznej, twierdzeniu Hilberta i kategorii abelowej. Pozostałe zastosowania korzystają ze zgodnego dowodu odczytu naprawczego. Nie wykonano produkcyjnego resolvera. Zależności:

- chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex: 00d7ba943406312085218c36b25ec1664bbd7e42
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 60631c157127233a44827c472ed5f17fa94b1344
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a
- chapters/pl/abstract_algebra/13-pierscienie-noetherowskie-i-twierdzenie-hilberta.tex: 8745f0b833ee65bba44655ce8f905f966d85a425
- chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex: 569958d13750da3a2c9b71d2fb2a898e44127988
- chapters/pl/category_theory/22-kategorie-addytywne-i-abelowe.tex: a3e3cb001eae475f6a5b1a9023e24296bfe4ba88

Kontrola statyczna JS: 5 dowodów w grupie, 50 w rozdziale, 56 unikatowych etykiet, stos środowisk i bilans klamer grupy PASS. Źródło bez zmian. Nie stwierdzono defektów wymagających korekty; czysty odczyt stabilizacyjny grupy 1/5. Pierwsza stabilizacja 1/5 grup, 5/50 dowodów i 546/5565 wierszy; pełne rundy nadal 0/2. Druga stabilizacja i sceptyczny odbiór nierozpoczęte. Bez aktywacji i zmian formalnych rejestrów; archiwa, resolver, CLI, P2, CI/PDF pozostają otwarte. Następnie pierwsza stabilizacja grupy 2/5 — Verma w O, obiekty proste, skończona długość, formalne charaktery.
