# AA-25–26 — centralny odczyt R3/S3 (08.12.2026)

Ref 1c1c09c18f3c298722925960235f7b8cd29ea91d. Źródła pod chapters/pl/abstract_algebra:
- AA-25 25-skonczone-podgrupy-pgl2.tex, ebe32d859d5edbd97fec65bb2d9ab9623740fba6, 1–462.
- AA-26 26-binarne-grupy-wieloscienne.tex, 8832d1b950abf907cb065ae0a49c4c3c8d901d7f, 1–667.

Odczyt sformułowań, przykładów i tekstu poza proof. P = brak zidentyfikowanego defektu w danej osi zgłoszenia (nie formalny PASS), D = defekt. Pozostałe jednostki bez formalnego odbioru.

## AA-25

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA25-01 | 17–47 | P | D | Ustalić v∈C²\\{0}, [v]=Cv, [A] jako klasę A∈GL₂(C) względem niezerowych macierzy skalarnych; w działaniu ([A],[v])↦[Av]. Współrzędne v=(v₁,v₂)^T, gdy v₂=0 przypisujemy ∞. Przed izomorfizmem PSL₂(C) określić homomorfizm SL₂(C)→PGL₂(C), A↦[A], jego jądro i surjektywność (wyjaśnienie już częściowo podano). |
| AA25-02 | 49–55, 84–106, 107–133 | P | D | G_p={g∈G:g·p=p} dla p∈P¹(C); w równaniu orbit r liczba orbit wyjątkowych, i=1,…,r, O_i⊆P¹(C). W zliczaniu ustalić zbiór par {(g,p)∈(G\\{1})×P¹(C):g·p=p}. W tabeli n dodatnie całkowite, n≥2 dla dwuściennej. Realizowalność zapowiedziano i wykazano później, nie jest to brak dowodu. |
| AA25-03 | 137–159, 245–252 | P | D | Ustalić k,n∈Z z podanymi ograniczeniami i przywołać konwencje C_n,D_{2n} z AA-01/06; w przykładzie n≥1, j=0,…,n−1, z∈C∪{∞} z konwencją działania na 0,∞ ustaloną w definicji. Dla ζ podać i jako jednostkę urojoną, nie indeks. |
| AA25-04 | 254–259, 260–299 | P | D | W lemacie przed użyciem wskazać SO(3)={R∈M₃(R):R^TR=I₃,det R=1}, SU(2)={U∈M₂(C):U*U=I₂,det U=1} lub kanoniczne definicje; obraz przez naturalny homomorfizm do PGL₂(C). Wyodrębnić mapę π:SU(2)→SO(3) daną sprzężeniem na V i identyfikację V≅R³; V, x,y,z∈R, normę z ujemnego wyznacznika i konwencję sprzężenia ustalić tak, by AA-26 mogło odsyłać do tej konstrukcji. „Jednostkowa macierz H∈V” zastąpić „H∈V o normie 1”, nie macierz identycznościowa. Wskazać t∈R. |
| AA25-05 | 301–327, 329–409, 432–443 | P | D | Ustalić zbiory wierzchołków w R³, grupy macierzy w SO(3) i homomorfizmy permutacyjne na odpowiednich zbiorach (sześcian np. {±1}³, cztery przekątne przez początek). W dwudziestościanie iloczyn skalarny euklidesowy i X⊂R³ z niezależnymi wyborami znaków; Q₁,Q₂∈(G_X)_v. W końcowym wniosku naturalna reprezentacja h↦h na C² i G=ρ(H), gdzie ρ naturalny homomorfizm ustalony przy AA25-01. |

## AA-26

| ID | Wiersze | R3 | S3 | Uzasadnienie i korekta |
|---|---|---|---|---|
| AA26-01 | 17–23, 24–45, 47–65 | P | D | Ustalić macierzowe definicje SL₂(C),SU(2) albo jawny odsyłacz do AA25-04. W dowodzie unitarności v∈C²\\{0}, norma euklidesowa, A,P∈M₂(C), S∈SL₂(C). Dla dodatnio określonej P skalar (det P)^(-1/2) jest dodatnim pierwiastkiem rzeczywistym. W 47–56 przypomnieć dokładną identyfikację V→R³ oraz ρ(A)=[A], nie utożsamiać map o różnych przeciwdziedzinach bez wskazania izomorfizmu. |
| AA26-02 | 83–105, 127–148 | P | D | Ustalić I=I₂, i∈C, n≥2 całkowite i A,J∈SU(2) zależne od n; prezentacja dotyczy abstrakcyjnych generatorów a,j odwzorowanych na A,J. W przykładzie Q₈ odróżnić ±I od skalarów; w lemacie o przeciwobrazach n≥1 dla C_n i jawnie określić model grupy diagonalnej {diag(λ,λ^{-1}):λ∈C,λ^{2n}=1}, sprzężenie w SL₂(C). |
| AA26-03 | 174–200, 202–208 | P | D | W definicji T,O,I_rot wskazać konkretne grupy stabilizujące zbiory z AA-25; w ciągach dokładnych C₂→2T/2O/2I przesyła generator na −I, wyjście przez π ograniczone do odpowiedniego przeciwobrazu i ustalony izomorfizm T≅A₄ itd. W lemacie o rzędach wskazać π(u)=g i m∈Z_{>0}. |
| AA26-04 | 266–273, 274–305, 306–313, 314–344 | P | D | Zespolone reprezentacje r_i^C:K→GL₃(C) przez te same rzeczywiste macierze, charakter χ_i(k)=tr(r_i(k)); automorfizm α∈Aut(K) i r₂∘α. W dowodzie k w zapisie kąta to całkowity parametr (odróżnić od elementu grupy), ℓ∈{1,2}; c ustalony pięciocykl. W dowodzie równoważności ustalić Z∈GL₃(C), X,Y∈M₃(R), D,L,Q₀ rzeczywiste 3×3. Odsyłacz tw:characters-basis sprawdzić w TR z uwagi na wcześniejszą migrację; nie deklarować, że jest uszkodzony bez sprawdzenia resolvera. |
| AA26-05 | 346–360, 402–412, 413–433, 435–473 | P | D | W klasyfikacji m,n całkowite, λ∈C. W stwierdzeniu kwaternionowym a,b,c,d∈R, mnożenie R-dwuliniowe i 1 jako jedynka, q jednostkowy w H; izomorfizm podać jako M:H₁→SU(2), H₁={q∈H:||q||²=1} z regułą macierzową (obecnie lokalna notacja M w dowodzie, potem używana poza nim). Zdefiniować R_q∈SO(3) jako macierz qxq^{-1} w bazie (i,j,k) i P jako rzeczywistą macierz permutacji współrzędnych. Nie powtarzać poprawnych obliczeń. |
| AA26-06 | 475–548 | P | D | Jawnie ustalić h,r,u∈H₁ oraz homomorfizm σ:H₁→SO(3), q↦R_q, różny współrzędnościowo od π∘M i sprzężony z nim przez P. Ustalić, że wszystkie „obrazy” w przykładzie są przez σ; przy grupie obrotów sześcianu podać mapę do S₃ jako permutowanie trzech nieukierunkowanych osi współrzędnych, jej jądro czterech zmian znaków. Modele kwaternionowe utożsamić z grupami w SU(2) przez M i opisane sprzężenie, a nie literalną równość zbiorów różnych typów. |
| AA26-07 | 552–560, 583–597, 598–647, 649–667 | P | D | Przywołać definicje przywiedlności, imprymitywności i prymitywności dla naturalnej reprezentacji. Wprowadzić C[X,Y]_d, d∈Z_{\ge0}, działanie H na tej przestrzeni (h·F)(v)=F(h^{-1}v), v∈C², χ:H→C^× homomorfizm grup (charakter jednowymiarowy). W stwierdzeniu o orbicie ustalić ℓ_L:C²→C jako C-liniowe, jądro L, F_O∈C[X,Y]_{|O|}, O niepusta skończona orbita. W przykładzie Dic_n ustalić osie Ce₁,Ce₂ i model A,J. W zapowiedzi potęgi symetrycznej wskazać Sym^d((C²)^*) oraz odsyłacz do kanonicznej identyfikacji z jednorodnymi wielomianami. |

Pozytywne: rozróżnienie typów izomorfizmu (AA-25) i sprzężoności (AA-26), pełnego przeciwobrazu oraz samej grupy, półniezmiennika i niezmiennika jest jawne. Nie znaleziono w ostatniej partii nowego jednoznacznego naruszenia R3. Wątpliwości zależnościowe: odsyłacze do DA-09, TR (characters-basis) oraz LA/AL (400: cel LA-27, tekst AL-26) wymagają sprawdzenia aktualnych aliasów, bez wnioskowania o ich niesprawności. Nie wykonywano pełnego odbioru obliczeń geometrycznych.

## Pokrycie i bilans

Wspólny wydruk sformułowań AA-25/26 bez widocznego obcięcia. Celowane proof: AA-25 107–133,260–299; AA-26 24–45,274–344,413–433,598–647. Pełny odczyt konstrukcji wewnątrz wszystkich proof pozostaje otwarty. 12 nowych zgłoszeń S3 (5+7), 0 R3+S3. Łącznie 145 zgłoszeń (134 tylko S3, 11 R3+S3). Pierwszy odczyt diagnostyczny 26/26, nie formalny DK-01. Bez zmian TeX, przydziałów, rejestrów i formalnych statusów. CI/PDF nie uruchamiano.
