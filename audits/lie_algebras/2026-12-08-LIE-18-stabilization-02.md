# Rozdział 18 — druga stabilizacja teorii i sceptyczny odbiór przykładów (08.12.2026)

Odrębny odczyt źródła `drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex` (blob 345bb948899fe7f5afeb6530775abd174b14824d) po pierwszej stabilizacji `audits/lie_algebras/2026-12-08-LIE-18-stabilization-01.md` (blob fd2c0d33b6dbaac48a78820683f542e1aad8850f). Porównano osiem bezpośrednich zależności: wszystkie zgodne. TeX niezmieniony. Ocena teorii nie stanowi jeszcze odrębnego sceptycznego odbioru 2+1.

## Druga stabilizacja teorii

| Zakres | Kontrola dowodowa i rozstrzygnięcie |
|---|---|
| 7–60 | Rzut stopnia zero działa na T, a nie przez założoną wcześniej injektywność iota; właściwość I nie zależy od PBW. Dla dowolnego celu A mapa F zeruje cały ideał dzięki multiplikatywności, nie tylko rozpiętość generatorów. Przejście do ilorazu i jednoznaczność poprawne. W odpowiedniości modułów zgodność skalarów jest jawna; także V=0 jest dopuszczalne, ponieważ definicja AL-11 nie wymaga niezerowości elementu jednostkowego w algebrze zerowej. Homomorfizmy zachowują słowa przez iterację działania, stąd całe U. PASS. |
| 62–136 | Sprawdzono indukcję po uporządkowanych parach liczb naturalnych, w tym nieskończony zbiór indeksów bez konieczności dobrego uporządkowania J. Każdy nieuporządkowany skończony ciąg ma sąsiednią inwersję; zamiana zmniejsza miernik, składniki nawiasu mają niższy stopień. Przy rozłącznych parach zastąpienia nie usuwają liter drugiej pary. Dla nakładania się par porównanie N(LuvR) i N(LvuR) odbywa się w krótszym kontekście, więc nie zakłada dowodzonej niezależności dla LabcR. Suma trzech nawiasów znika z tożsamości Jacobiego oraz antysymetrii również w charakterystyce 2; alternowanie zapewnia zerowanie relacji z powtórzoną literą. Zastosowanie N do generatorów ideału w dowolnych kontekstach pokrywa cały ideał dwustronny. N zachowuje uporządkowane słowa, co wymusza niezależność ich klas. Wniosek o injektywności nie zakłada jej przed PBW. Przypadek pustej bazy poprawny. PASS. |
| 138–166 | Iloczyn klas nie wymaga homogeniczności ideału I. Dla stopnia zero F_{-1}=0, więc zmiana reprezentantów w tym czynniku jest zerowa. Równość komutatorów w F_1 zapewnia przemienność obrazów generatorów w stopniu 2, wystarcza do faktoryzacji przez S(g). Mapy stopniowane są dobrze określone, klasy uporządkowanych słów o dokładnej długości tworzą bazę ilorazu dzięki PBW i nierosnącej długości redukcji. Argument dla nieskończonej bazy używa rzutu liniowego, nie wymaga, aby był homomorfizmem algebr Liego: własność uniwersalna S dotyczy przestrzeni liniowych. Kanoniczność wynika z definicji na generatorach. PASS. |
| 194–249 | U(h)→U(g) wysyła uporządkowane jednomiany na różne elementy bazy; nie potrzeba, aby h było ideałem lub dopełnienie podalgebrą. Współczynniki stoją po prawej i to gwarantuje prawą wolność. Zbilansowanie lewego działania odbywa się względem U(h), a centralność K zapewnia zgodność skalarów. Konstrukcja odwrotna dla sumy prostej ma skończony nośnik, zachowuje relacje i oba złożenia. Przy indukcji ograniczenie jest złożeniem z h-liniowym m→1⊗m, zaś przedłużenie uf(m) respektuje zbilansowanie przez U(h)-liniowość f. Jednoznaczność wynika z generowania przez tensory proste; przypadki h=0, h=g, M=0 pokryte bez dodatkowych warunków. PASS. |
| 251–296 | Hipotezy pola i półprostoty są jawnie ograniczone do tej sekcji. Moduł K_lambda istnieje dla dowolnego funkcjonału lambda, bez całkowitości czy dominacji, ponieważ nawias w b⁺ leży w n⁺. Własność uniwersalna z 12 obejmuje właśnie dowolną lambda i moduł cykliczny; wektor indukowany jest niezerowy dzięki wcześniejszej bazie, nie poprzez postulowanie niezerowości modułu Verma. W odwrotną stronę anihilator wektora zawiera generatory n⁺ i jest podalgebrą; h_i rozpinają h. Obie mapy zachowują określone generatory, więc złożenia są identycznościami. Waga monomianu wynika z relacji komutatorowej, a wektory bazowe nie znikają. Porównanie współczynników w rozwinięciu wektora wagowego dowodzi rozpiętości właściwej podrodziny bez założenia wspólnego t rozróżniającego wszystkie wagi. Wysokość jest nieujemną liczbą całkowitą tylko dla istniejącego rozkładu beta; liczba rozkładów skończona. Dziedzina funkcji partycji i beta spoza kraty rozróżnione. Dowód w 12 opiera się na prezentacji Serre'a, nie na 18. PASS. |

Wszystkie 9 jawnych dowodów i pozostałe jednostki teoretyczne odczytane. Brak koniecznych poprawek. Stabilizacja teorii 2/2; sceptyczny odbiór teorii nadal otwarty.

## Odrębny sceptyczny odbiór przykładów

Zgodność bloba źródła i zależności pozwala zachować udokumentowaną weryfikację rachunkową z audytu naprawczego oraz pierwszy czysty odczyt. Nie przeliczano rachunków.

- **lie:ex:pbw-abelian (172–175): PASS.** Sprawdzono, czy utożsamienie U(a)=S(a) nie wymaga dowodu PBW — wynika już z równości ideałów w tej samej algebrze tensorowej. W przypadku dwóch wymiarów x,y są bazą (suma prosta dwóch prostych), komutacja zapewnia multiplikatywność mapy wielomianów, PBW daje niezależność i rozpiętość, także nad skończonym ciałem, ponieważ użyto wielomianów formalnych, a nie funkcji. Przypadek a=0 poprawnie odróżniony od algebry zerowej.
- **lie:ex:pbw-heisenberg (177–192): PASS.** Hipoteza charakterystyki zero zgodna z przywołanym źródłem 02; niezerowe współczynniki 4 i 2 nie ulegają redukcji w tej charakterystyce. Zapis relacji ma właściwy kierunek dla porządku x<y<z, wyprowadzenie korzysta wyłącznie z relacji i centralności z. Rachunek jest odtwarzalny z zapisanych pośrednich równości; stopnie 4,3,2 są dokładne dzięki bazie PBW, więc klasa w F_4/F_3 jest niezerowa i ma podany reprezentant. Wniosek o nieprzemienności uzasadniony injektywnością iota oraz z≠0. Nie utożsamiono algebry stowarzyszonej z samą U.

Odbiór przykładów 1+1 zakończony merytorycznie, 2/2. Formalne E3 dopiero po integracji i odbiorze technicznym.

## Kontrola statyczna i zależności

6 sekcji, 9 dowodów, 2 przykłady, 15 etykiet, 25/25 różnych celów odsyłaczy znalezionych w odczytanych źródłach, 0 lokalnych duplikatów etykiet, 0 błędów zagnieżdżenia środowisk.

- `chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex`: 98ad29e456a50565615d318245de4735151ca760
- `chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex`: b65d87c07483a37724a0d43bec925a797496cb0f
- `chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex`: 9a3c6da0713be0cad3f5a0b2f4ac2997c261c6fb
- `chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex`: c9685c4eb2db414904ff47174ca616fe0172ea20
- `chapters/pl/lie_algebras/17-wzor-krotnosci-kostanta.tex`: 02c558c6f468eb4b15291f7868cfd64b7b8b5bed
- `chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex`: ef8d33f7f0434ce0daa74d8d07c01a9da19b6a9f
- `chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex`: ff1ca39cbd4b715c610635abe9ed8768206656d4
- `chapters/pl/abstract_algebra/18-iloczyn-tensorowy-modulow-i-jego-wlasnosci.tex`: be03b5ffdaef6e8833da46e147799df82b0c322c

Nie uruchamiano CI i nie odbierano PDF; importy AL/AA wymagają uzgodnienia przy integracji. Nie zmieniono aktywnych rozdziałów ani formalnych rejestrów. Następny krok: sceptyczny odbiór całej teorii i merytoryczne domknięcie standardu DG-01, bez ponawiania zakończonego audytu przykładów.
