# TWZ-20 — węzły wyższych wymiarów i przestrzenne

Nowy nieaktywny kandydat, blob `a289ea80c83f4884854193fe7de925503ffba076`.
7 sekcji, 20 nowych etykiet, 10 dowodów, 3 przykłady,
1 TikZ i tabela porównawcza wymiarów.
Rozróżnienie wymiaru osadzanego obiektu, kowymiaru
i grafu kodującego rozmaitość; przykłady w wymiarach
3,4 i dowolnym p+2, przykład gładkiego osadzenia
S³ w S⁶ z nietrywialnymi klasami.

M1: standardowe osadzenie i dyfeomorfizm
E = D^(p+1) × S^(q-1) z jawną odwrotnością
(x/r,y/|y|), r<1. Retrakcja promieniowa
przebitego otoczenia tubularnego jest
ciągła i ustala zewnętrze. Dualność Alexandera
(AT-11::thm:alexander-v4, sprawdzony zakres:
n≥2, zwarty właściwy niepusty zbiór,
skończony wielościan pozwala użyć kohomologii
singularnej) daje jedyną grupę w q-1.
Kowymiar 1: dwa składniki, bez nieuzasadnionego
wniosku o Schoenfliesie. Kowymiar ≥2:
spójność; transwersalność przedłużonego dysku
względem brzegu, j+1+p-(p+q)<0 dla j≤q-2,
daje zanik π_j. Haefliger: wyraźnie importowane
twierdzenie o nietrywialnych gładkich klasach
S³ w S⁶ (nie wniosek z homologii).
Wiązka normalna rzędu 2: orientacja,
klasyfikacja przez c1=e, H²(S^p)=0 dla p≠2,
dla orientowanej powierzchni klasa samoprzecięcia
w S⁴ zerowa, ewaluacja na klasie fundamentalnej
jest izomorfizmem. Meridian generuje H1:
ciąg pary i izomorfizm Thoma, dysk normalny
reprezentuje H2 względną. Skończona prezentacja
przez skończony CW zewnętrza. Każda pętla
ogranicza odwzorowany dysk w sferze; poprzeczne
przecięcia są punktami, wycięcie małych dysków
daje produkt sprzężeń meridianów, znaki ±1
pochodzą z lokalnego przekroju normalnego.
Sfera spójna i normalna orientowana pozwalają
przenosić meridiany. H2(G)=0 przez dołączanie
komórek >=3, które nie mogą tworzyć nowych
klas H2. Twierdzenie Kervaire'a: konieczność
udowodniona, wystarczalność przy p≥3 jako
twierdzenie zewnętrzne, nie zastosowana dla p=1,2.

M2: spinning Artina, zwykła konstrukcja bez
skręceń; para w brzegu produktu B^(p+2)×D²,
osadzony dysk A standardowy przy brzegu.
Brzeg D^p×D² daje S^(p+1), otoczenie S^(p+3),
kowymiar dwa. Van Kampen: usunięty standardowy
dysk ma grupę Z, interfejs S^(p+1) bez
standardowej S^(p−1) ma grupę Z i meridian
przechodzi na generator. Dla spinningu
U ma grupę G×Z_t, V grupę Z_m',
W grupę Z_m×Z_t, inkluzje identyfikują
m i m', zabijają t. Po eliminacji
dodatkowych generatorów pozostaje dokładnie G,
przy zachowanej klasie meridianu.
Trójlistnik nieabelowy na podstawie TWZ04,
daje nietrywialny 2-węzeł i wszystkie iteracje.
Moduły Alexandera: skończony CW,
wolne skończenie generowane moduły nad
noetherowskim Λ. W krótkim ciągu łańcuchów
iniektywność t−1 i iloraz oryginalnego
kompleksu. LES dla i≥2 oba sąsiednie
H_i(E), H_(i+1)(E) znikają; i=1
H2(E)=0 i surjektywne H1(E)=Z→H0(nakrycia)=Z
jest izomorfizmem, więc również t−1 odwracalne.
Po tensorze z Q PID, wolny składnik dawałby
niezerowy iloraz przez t−1, sprzeczność.
H1 nakrycia zależy od jądra abelianizacji
i sprzężenia meridianem, nie twierdzimy
analogicznej równości wszystkich wyższych
modułów przy zachowaniu grupy.
Powierzchnia orientowana: H1 dopełnienia Z,
H2 Z^(2g). Nieorientowana: komórkowa
różniczka (2,...,2), sprzężona ma obraz
2Z i jądro Z^(k−1); dualność daje
H1=Z/2, H2=Z^(k−1). Dla grafu skończonego
H^1 rzędu e-v+c przez drzewa rozpinające,
zredukowane H^0 rzędu c−1, przesunięcie
stopni przez dualność. Dla n≥4 dysk i
krawędzie w położeniu ogólnym nie przecinają
się, 2+1<n; nie utożsamiamy jednospójności
z izotopią osadzeń grafu. TGRF-11 pozostaje
właścicielem klasycznych grafów przestrzennych.

DG-01 dwa przejścia: p,q≥1, n≥3 dla grafów,
osadzenie nie dowolna immersja, brzegi
i kołnierze, orientacje, kategorie gładka/PL,
spójność, indeksy zredukowane, warunki
transwersalności względnej, Thom, działanie
Λ i skończone łańcuchy, warunki twierdzeń
zewnętrznych. Wszystkie odsyłacze lokalne
rozwiązane; AT-11 i TGRF-11 zweryfikowane.
E3/R3/S3: pełne nazwy twierdzeń, „kowymiar”,
„odwzorowanie”, „zanurzenie w sensie osadzenia”,
bez dowodów pozornych klasyfikacji, schemat
sklejania opisany jako schemat par, nie
dosłowna projekcja wysokowymiarowa.
Tabela rozróżnia wymiary, nie klasyfikuje osadzeń.
Brak całek.
Źródła pierwotne sprawdzone:
Kervaire, https://www.numdam.org/articles/10.24033/bsmf.1624/
(twierdzenie I.1, p≥3, cztery warunki);
Haefliger, https://annals.math.princeton.edu/1966/83-3/p02
oraz https://webhomes.maths.ed.ac.uk/~v1ranick/papers/haeflig5.pdf
(twierdzenie o sferach 4k−1 w 6k);
Friedman, https://arxiv.org/abs/math/0410606
(opis zwykłego spinningu). Dowody elementarne
w rozdziale opracowano niezależnie.
Testy: 100 par wymiarów, 500 losowych
współrzędnych standardowego zewnętrza
i odwrotności, dokładna nieabelowa reprezentacja
Wirtingera do S3, skończone modele modułu
Λ/(t²−t+1) dla działania t−1 PASS.
Nie stanowią dowodu twierdzeń klasyfikacyjnych.
Podgląd 189 stron, SHA256
52da3ec9068d9243eed1e21e8b0597387cfc1815e5d1480e81f75658257eb893.
Bez ostrzeżeń, overfull i błędów; strony
182–183 identyczne rastrowo z wcześniejszym
przejrzanym renderem, 184–189 ponownie
sprawdzone, schemat i tabela czytelne.
Pełny tom kandydacki po audycie globalnym.
