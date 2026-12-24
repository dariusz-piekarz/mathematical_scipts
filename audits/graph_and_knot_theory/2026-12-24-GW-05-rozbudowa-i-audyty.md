# GW-05 — Skojarzenia, Hall, pokrycia i Hamilton

Pełny ponowny audyt dotychczasowych 9 dowodów oraz 4 przykładów.
Rozbudowa: trzy dowody i dwa przykłady (konstrukcja minimum
pokrycia wierzchołkowego z największego skojarzenia, końce
maksymalnego skojarzenia, pokrycie krawędziowe i identyczność
Gallai, dualność niezależnego zbioru/pokrycia wierzchołkowego,
porównanie trójkąta i gwiazdy). Rozróżnienie grafu skierowanego
od nieskierowanego w Hamiltonie powiązano z GW45.
Zaawansowane skojarzenia pozostają osobnym nowym GW46.

## M1 — 12/12 dowodów

1. Odwrócenie drogi powiększającej: w każdym
   wewnętrznym wierzchołku zmienia się dokładnie
   jedna incydentna krawędź skojarzenia, końce wolne,
   brak konfliktu z krawędziami poza drogą, różnica +1.
2. Twierdzenie Berge'a: M△N ma stopnie ≤2;
   każda nieizolowana składowa jest naprzemienną drogą
   lub parzystym cyklem; dodatni bilans wymusza
   drogę z jedną krawędzią N więcej. Końce rzeczywiście
   wolne również gdy M,N mają wspólne krawędzie.
3. Twierdzenie Halla: indukcja dla n=0,1; podział
   przez niepusty właściwy zbiór o równości, sąsiedztwo
   T poza N(S); przypadek nierówności ostrych i usunięcie
   pary a,b z gwarancją, że wszystkie pozostałe
   podzbiory nadal spełniają warunek.
4. System różnych reprezentantów: tagowane rozłączne
   części, wzajemne odwzorowania iniekcji/skojarzenia,
   indeksy rozróżniają identyczne zbiory.
5. Deficyt Halla: górne ograniczenie z liczby wolnych
   a, d≥0 i całkowite d≤|A|; dołączenie d nowych
   prawych uniwersalnych wierzchołków, usunięcie
   co najwyżej d krawędzi po nasyceniu A.
6. Twierdzenie Kőniga: orientacja nieskojarzonych
   krawędzi A→B i skojarzonych B→A; żaden b∈Z_B
   nie jest wolny, pary partnerów Z_A/Z_B;
   (A\Z_A)∪Z_B pokrywa każdą krawędź i zawiera
   po jednym końcu każdej krawędzi M, bez wolnych
   wierzchołków. Wniosek τ_V=ν.
7. Końce maksymalnego skojarzenia pokrywają wszystkie
   krawędzie (inaczej dodajemy następną), τ_V≤2|M|
   i ν≤τ_V dla wszystkich grafów.
8. Identyczność Gallai o pokryciu krawędziowym:
   największe skojarzenie rozszerzamy po jednej
   krawędzi przy wolnym wierzchołku; minimalne
   pokrycie nie ma krawędzi o obu końcach stopnia ≥2,
   składowe są gwiazdami, z każdej jedna krawędź
   daje skojarzenie rozłączne, liczba składowych
   =|V|−|F|. Obie nierówności i przypadek pusty.
9. Dopełnienie pokrycia wierzchołkowego jest dokładnie
   zbiorem niezależnym, co daje α+τ_V=|V|.
10. Konieczny warunek Hamiltona: po usunięciu
    zbioru S cykl rozbija się na bloki drogi z różnymi
    poprzednikami w S; podgraf rozpinający może
    mieć więcej składowych niż G−S, nigdy mniej.
11. Dirac: dolna granica rozmiaru składowej
    zapewnia spójność; końce najdłuższej drogi,
    wspólny indeks w dwóch zbiorach długości k−1,
    cykl na wszystkich jej wierzchołkach,
    dodatkowa krawędź ze spójności wydłużałaby drogę.
12. Ore: dodanie brakującej krawędzi o sumie
    stopni ≥n zachowuje hamiltonowskość, argument
    wspólnego indeksu po usunięciu tej krawędzi
    z cyklu; iteracja do K_n.

## M2 i DG-01/1, DG-01/2

Powtórne sceptyczne przejście wszystkich 12 dowodów:
skojarzenie maksymalne (inkluzyjnie), największe
(liczebnie) i doskonałe (pokrywa wszystkie wierzchołki)
odróżnione; graf zerowy ma puste skojarzenie doskonałe.
Drogi w tej jednostce są proste. W Berge'u nie
utożsamiamy N\M z N; argument wspólnej krawędzi
wyklucza fałszywie wolny koniec. W Hallu w przypadku
równości S musi być niepusty i właściwy, dla T
w drugim przypadku indukcji warunek ostry dotyczy
tylko niepustych właściwych podzbiorów. W systemie
reprezentantów I∩X dozwolone dzięki tagom.
W Kőnigu przypadek pustego A0 daje Z_A=Z_B=∅,
a C=A; jeśli pozostały wolne B, nie są w C.
Konstrukcja C z osiągalności nie jest dowolnym
wyborem końców krawędzi M (przykład wykazuje błąd).
Pokrycia krawędziowe wymagają braku izolowanych
wierzchołków; graf zerowy ma jedno puste pokrycie.
W dowodzie Gallai minimalna liczność F daje
minimalność inkluzyjną; jeśli w składowej
jest droga długości ≥3, wewnętrzna krawędź
narusza minimalność. Jawny dowód postaci gwiazdy
z drzewa o średnicy ≤2; liczbę składowych
można obliczyć z |V|−|F|. Dowód dualności
pokrycia niezależności jest bijekcją, bez
założenia dwudzielności. Hamilton: C_n dla n≥3;
warunek składowych dotyczy także S=V. W Diracu
k≥3 przez δ≥2, indeks i z zakresu 1..k−1,
skrajne i dają dopuszczalne puste fragmenty
wewnętrzne, cykl nadal prosty. W Ore dodajemy
tylko brakujące krawędzie, stopnie nie maleją,
twierdzenie dotyczy n≥3. Odsyłacz do GW45
dotyczy turniejów, nie przenosi twierdzeń
Diraca/Ore na ogólne grafy skierowane.
Terminologia punkt artykulacji zgodna z GW04,
pełne nazwy twierdzeń, ν(G) zdefiniowana przy
pierwszym pojęciu skojarzenia, τ_V i τ_E
z jawnym istnieniem minimum. Brak całek.

Niezależne modele:
- 1100 grafów prostych (wszystkie n=0..5);
  815 z pokryciem krawędziowym, 285 bez pokrycia,
  4643 maksymalne skojarzenia, enumeracja wszystkich
  podzbiorów krawędzi jako niezależne oracle dla
  τ_E i ν, wszystkich podzbiorów wierzchołków
  dla τ_V i α, konstrukcja z największego skojarzenia.
- Historyczny niezależny model Hall/Hamilton:
  (5058, 315, 1096, 229, 6915), PASS.
- Niezależny historyczny model konstrukcji:
  (1100, 10313, 41754, 32445, 5058, 17808), PASS.
Wszystkie modele PASS; testy nie zastępują dowodów.

## E3/R3/S3

6/6 przykładów: przydział 3 osób/stanowisk,
rodzina powtarzających się zbiorów, K_{2,3} bez
cyklu Hamiltona, K_{3,3}/C5/K5 bez dwóch łuków
porównanie Diraca i Ore'a, konstrukcja C={a3,b1}
z deficytem Halla jeden oraz trójkąt/gwiazda
dla obu pokryć. Wszystkie odtworzone.
Ujednolicono terminologię z GW04 i GW45, jawne
hipotezy grafu skończonego/prostego, zakres
sum/indexów i liczby, oznaczenie maksimum.
Dotychczasowe rysunki/interaktywne ilustracje
pozostają; nie dodano sztucznie duplikatów.
Dedykowany workflow GW05 sprawdza jedynie
modele i strukturę, route exact bez obcej kompilacji.

Reader: 44 dokumenty, 893 etykiety, 710/710 odsyłaczy,
zero braków, duplikatów i ostrzeżeń. Strict strukturalny
PASS. Lokalny skład końcowy tylko GW po dwóch przebiegach:
464 strony, 3313446 bajtów, zero ostrzeżeń i przepełnień.
Odbiór wizualny fizycznych 94–102: czytelny układ,
niezmienione rysunki przy właściwych fragmentach.

Odbiór zdalny 356dc8f985bc4c61c6340fea6eac9d8cbbc86729: GW05 51630685238 models 159588939889 PASS; canonical 51630685175, notation 51630685200, language 51630685094, scope contract 51630685267 and scoped routers 2/3 51630685558, 3/3 51630685284 PASS.
Dedykowany job wykonał oba kroki testów, nie były pominięte.
Formalne zakończenie GW05.
