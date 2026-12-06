# ALG-19 — sceptyczne potwierdzenie lokalne i odbiór merytoryczny E3/DG-01

Data: 2026-12-05. Źródło: `drafts/pl/algebraic_geometry/19-odmiany-abelowe-jakobiany-izogenie-polaryzacje.tex`. Blob `1fd41293caa8024a513e6275efa6aa979bbc5403`. Zależność: `chapters/pl/algebraic_geometry/15-dywizory-weila-i-cartiera-grupy-picarda.tex`, blob `5a42d552294d3f1057a226698d576a5c1132b152`. Obie wersje zgodne z lokalnymi stabilizacjami ccb393a i 0849e8c.

## Próby podważenia dwóch przykładów

- ga:ex:abelian-picard-infinitesimal — PASS. Potencjalny zarzut: trywializacja wiązki nie musi redukować się do identyczności na A. Jeśli jednak funkcje przejścia 1+epsilon a_ij są kobrzegiem jednostek v_i na tym pokryciu, redukcje v_i zgadzają się na przecięciach. Sklejają się w globalną odwracalną funkcję; po podzieleniu przez jej cofnięcie można założyć redukcję 1. Wtedy v_i=1+epsilon b_i, a równanie kobrzegu daje dokładnie addytywny kobrzeg a_ij, z odpowiednią konwencją znaku. Zgodne z twierdzeniem o kocyklach ALG-15 oraz lokalnym twierdzeniem o przestrzeni stycznej Picarda. Każdy punkt geometryczny D zabija epsilon; nie przeczy to niezerowej klasie na A_D. W charakterystyce 2 odwrotność nadal jest 1-epsilon a_ij; przy A punkcie H^1=0 i wniosek warunkowy o niezerowej klasie nie jest twierdzeniem o jej istnieniu. Nie stwierdzono koniecznej korekty.
- ga:ex:abelian-complex-elliptic-lattice — PASS. Sprawdzono jednoczesną zmianę reprezentantów z,w o lambda,mu z kraty: przyrost nE to E(lambda,nw)+E(nz,mu)+nE(lambda,mu), liczba całkowita. Zatem nie tylko zmiany pojedynczego reprezentanta są nieszkodliwe. Dla dowolnego n>0, także złożonego, test z generatorami wykrywa każdą niezerową klasę bez dzielenia przez nieodwracalne reszty. Każdy charakter grupy (Z/nZ)^2 do mu_n jest określony przez dwie dowolne wartości na generatorach, więc injekcja do grupy charakterów o tej samej liczebności jest izomorfizmem. Przy n=1 oba obiekty trywialne. Znak E(1,tau)=1 jest zgodny z przyjętą konwencją hermitowską; odwrócenie parowania nie zmienia doskonałości. Nie stwierdzono koniecznej korekty.

## Wynik

Lokalne 2+1 zakończone bez zmiany TeX. Merytorycznie przyjęto oba poprawione przykłady; pozostałe 15 przykładów i 53 dowody zachowują wcześniej udokumentowany odbiór (3ebbd03), z uwzględnieniem granic wyników zewnętrznych. Odbiór merytoryczny E3/DG-01 zamknięty w zakresie udokumentowanych kontroli. Nie powtarzano pełnego audytu rozdziału. Kontrola statyczna: 111 unikalnych etykiet, 46 lokalnych odsyłaczy rozwiązywalnych bez odwołań wprzód, środowiska poprawnie zagnieżdżone.

## Granice i następny krok

Nie nadano formalnych statusów E3 ani DG-01 w centralnych rejestrach. Szkic wymaga integracji do tomu II, aktualizacji rejestrów i manifestów, właściwego CI oraz wizualnej kontroli PDF. Globalny audyt spójności dopiero na końcu uzgodnionego planu. Wcześniejsze raporty dwóch pełnych stabilizacji opisują ukierunkowany odczyt na tle pełnego audytu naprawczego, nie niezależną ponowną weryfikację każdego dowodu; przy formalnym odbiorze należy zachować to ograniczenie dowodowe.
