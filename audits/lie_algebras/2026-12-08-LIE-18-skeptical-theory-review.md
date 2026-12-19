# Rozdział 18 — sceptyczny odbiór teorii i merytoryczne domknięcie DG-01 (08.12.2026)

Źródło: `drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex`, blob 345bb948899fe7f5afeb6530775abd174b14824d. Poprzedni raport: `audits/lie_algebras/2026-12-08-LIE-18-stabilization-02.md`, blob b5e3a3cb36bfbb7959bcb3c97e38ed9bd642e055. Odrębny odczyt po dwóch czystych stabilizacjach. Wszystkie osiem bezpośrednich zależności porównano z raportem; bloby zgodne. TeX niezmieniony.

## Próby podważenia dziewięciu dowodów

| Etykieta i zakres | Krytyczna kontrola |
|---|---|
| lie:thm:enveloping-universal, 28–45 | Czy iloraz mógłby zerować jedynkę lub czy f musiałoby być zanurzeniem? Rzut stopnia zero zeruje ideał i zachowuje jedynkę, niezależnie od PBW. Do przedłużenia f wystarcza liniowość i zachowanie nawiasu; jądro F zawiera cały ideał, nie tylko generatory. Jednoznaczność z surjektywności q i własności T. PASS. |
| lie:cor:enveloping-modules, 47–60 | Czy zwykły moduł pierścieniowy mógłby mieć inną strukturę skalarną? Teza wprost wymaga zgodności skalarów; centralność daje K-liniowość operatorów. Homomorfizm zachowuje jedynkę i mnożenie, a odwrotność konstrukcji wynika z jednoznacznego przedłużenia. Dla V=0 definicja jedynki AL-11 dopuszcza zerową algebrę operatorów. Zgodność homomorfizmów uzasadniona bez uprzedniego PBW. PASS. |
| lie:thm:pbw, 64–128 | Czy indukcja używa własnej tezy lub wymaga dobrego uporządkowania całej bazy? Miernik dotyczy skończonych słów, nie indeksów. Rozpiętość T i niezależność słów wynikają z wieloliniowości i funkcjonałów współrzędnościowych, także przy nieskończonym J. W redukcji każdy składnik ma mniejszy miernik; wybór pierwszej pary porównano dla rozłącznych i nakładających się par. Dla nakładania różnicę sprowadzono do trzech komutatorów w kontekście o mniejszej długości: [[b,c],a]+[b,[a,c]]+[[a,b],c] = -[a,[b,c]]-[b,[c,a]]-[c,[a,b]]. Użycie Jacobiego nie wymaga dzielenia przez 2. Przy powtórzonym indeksie [u,u]=0 wynika z definicji 02. N anihiluje wszystkie iloczyny L(uv-vu-[u,v])R, a więc cały ideał, a na uporządkowanych słowach działa identycznościowo. To niezależność klas, nie tylko rozpiętość. PASS. |
| lie:cor:pbw-embedding, 130–136 | Czy zanurzenie użyte jest wcześniej w samym PBW? Nie: w PBW rozróżnia się elementy T i ich klasy iota(x). Dopiero niezależność słów długości jeden pozwala wywnioskować zerowe jądro. g=0 pokryte w PBW. PASS. |
| lie:thm:pbw-associated-graded, 154–166 | Czy niejednorodny ideał I uniemożliwia stopniowanie? Stopniowanie dotyczy gr U, nie U. W F_2/F_1 komutator generatorów znika; mapa z T zachowuje stopnie i zeruje ideał symetryzacji. F_n ma bazę wszystkich słów uporządkowanych długości ≤n. Dla nieskończonej bazy rzut na skończony nośnik nie musi zachowywać nawiasu: stosowana własność uniwersalna S dotyczy liniowego rzutu do przemiennej algebry symetrycznej. Izomorfizm na każdej składowej, również stopnia zero, uzasadnia bijekcję całej sumy prostej. Definicja mapy niezależna od bazy. PASS. |
| lie:thm:induced-pbw, 219–235 | Czy porządek dopełnienia daje wolność po właściwej stronie? Monomiany dopełnienia stoją przed monomianami h; współczynniki są zatem po prawej. Dowód działa również dla nieidealnej podalgebry h i dopełnienia niezamkniętego na nawias. Odwrotna mapa ma skończony nośnik, jest zbilansowana i liniowa. Oba złożenia sprawdzone na generatorach. Jednomian pusty daje injektywność m→1⊗m, także dla M=0. PASS. |
| lie:thm:induced-universal, 237–249 | Czy f musi być g-liniowe? Wystarcza h-liniowość, która na mocy odpowiedniości modułów daje U(h)-liniowość; to dokładnie warunek potrzebny do zbilansowania (u,m)→uf(m). F jest U(g)-liniowe na tensorach prostych, które generują grupę abelową; odzyskuje f i jest jedyne. PASS. |
| lie:thm:verma-induced, 260–276 | Czy konstrukcja zakłada dominację lambda, skończony wymiar modułu lub jego niezerowość bez dowodu? Nie: hipotezy o polu i g odpowiadają 06 i 12; 12 dopuszcza dowolny funkcjonał lambda. Baza indukowanego modułu daje niezerowy generator, zbilansowanie daje wymagane relacje. Odwrotny homomorfizm korzysta z h_i rozpinających h i e_i generujących n⁺, co potwierdzają odpowiednio lemat i twierdzenie w 06. Złożenia zachowujące generatory cykliczne są identycznościami. Wcześniejsza konstrukcja 12 używa prezentacji Serre'a, nie 18. PASS. |
| lie:cor:verma-pbw-weights, 278–294 | Czy wybór niezerowych f_alpha wystarcza do bazy? Tak, na mocy jednowymiarowości przestrzeni korzeniowych z 05 i sumy prostej z 06. Izomorfizm liniowy z U(n⁻) i PBW przenoszą bazę na M(lambda). Równość t(f_alpha w)=(mu(t)-alpha(t))f_alpha w wynika z relacji reprezentacji i definicji przestrzeni korzeniowej. Kolejne uporządkowane czynniki dają podaną wagę, końcowy wektor niezerowy dzięki bazie. PASS. |

## Jednostki poza środowiskiem proof

- 9–26: konstrukcja T/I, właściwość ideału, nawias komutatorowy i homomorfizm iota. Definicja nie zakłada injektywności.
- 140–152: filtracja wyczerpująca, dobrze określony iloczyn klas, przypadki p=0 lub q=0, łączność i jedynka. W iloczynach klas użyto reprezentantów w odpowiednich F_n.
- 196–217: zanurzenie U(h), prawa wolność i definicja indukcji. Działanie lewego U(g) respektuje relacje zbilansowania, a działanie K jest zgodne z zadanym działaniem na M. Przypadki h=0, h=g oraz M=0 nie powodują wyjątków.
- 253–258: jednowymiarowy moduł b⁺, jednoznaczność rozkładu t+n oraz zerowanie nawiasu przez funkcjonał.
- 296: przestrzeń wagi jest rozpięta przez dokładnie te elementy bazy, które mają daną wagę: porównanie współczynników działa dla każdego t, więc nie wymaga jednego elementu rozdzielającego wszystkie funkcjonały. Przy istniejącym rozkładzie beta dodatnie wysokości ograniczają sumę wykładników. Dla beta=0 tylko wszystkie zerowe wykładniki, dla beta poza kratą wag żadnego rozkładu. Funkcję partycji z 17 przywołano jedynie w jej dziedzinie.

Wszystkie powyższe argumenty przyjęte bez koniecznych korekt. Sprawdzono użyte definicje, kolejność i znaczenie symboli oraz kontekst hipotez. Nie stwierdzono lokalnego cyklu dowodowego; globalny audyt całego skryptu pozostaje odrębnym etapem. Nie ponawiano odczytu ani obliczeń dwóch przykładów: zachowano merytoryczny odbiór 1+1 z wcześniejszych raportów dla zgodnego bloba i zależności.

## Wynik

Teoria: 2+1 zakończone, 9/9 dowodów oraz jednostki poza proof. Merytoryczny zakres DG-01 i E3 domknięty dla szkicu. Kontrola statyczna: 6 sekcji, 9 dowodów, 2 przykładów, 15 etykiet, 25/25 różnych celów odsyłaczy obecnych w odczytanych źródłach, brak lokalnych duplikatów etykiet i błędów zagnieżdżenia środowisk. Nie potwierdzono jeszcze rozwiązywania tych odsyłaczy podczas kompilacji.

## Bloby zależności

- `chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex`: 98ad29e456a50565615d318245de4735151ca760
- `chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex`: b65d87c07483a37724a0d43bec925a797496cb0f
- `chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex`: 9a3c6da0713be0cad3f5a0b2f4ac2997c261c6fb
- `chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex`: c9685c4eb2db414904ff47174ca616fe0172ea20
- `chapters/pl/lie_algebras/17-wzor-krotnosci-kostanta.tex`: 02c558c6f468eb4b15291f7868cfd64b7b8b5bed
- `chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex`: ef8d33f7f0434ce0daa74d8d07c01a9da19b6a9f
- `chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex`: ff1ca39cbd4b715c610635abe9ed8768206656d4
- `chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex`: be03b5ffdaef6e8833da46e147799df82b0c322c

## Następny krok

Integracja odebranego rozdziału w aktywnym skrypcie z zachowaniem 01–17, wszystkich 15 nowych etykiet i aktualnego bloba merytorycznego; sprawdzenie katalogu, manifestu, importów AA/AL, lokalnego zakresu CI i PDF. Nie nadano jeszcze formalnych statusów DG-01/E3; nie uruchomiono CI ani kompilacji. Nie zmieniano aktywnego TeX-u ani rejestrów.
