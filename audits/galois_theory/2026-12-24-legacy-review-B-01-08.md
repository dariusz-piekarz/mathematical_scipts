# TG01–08 — niezależny odczyt M, DG-01 #2, E3

Odczyt wszystkich 3985 wierszy wersji wejściowej `pre-global` (8 plików). Nie powtarzano testów numerycznych. Liczono środowiska proof i przyklad; poza nimi sprawdzono uwagi z argumentami, przykłady wplecione oraz dodatkowy dowód TG05.

|Rozdział|proof|przyklad|ocena|
|---|---:|---:|---|
|TG01|12|7|drobne hipotezy i terminologia|
|TG02|10|5|brak jawnego wniosku o rozdzielczych generatorach|
|TG03|5|4|matematyka poprawna; doprecyzowanie|
|TG04|11|7|matematyka poprawna; doprecyzowania|
|TG05|9|3|hipotezy i zależności do uzupełnienia|
|TG06|4|5|matematyka poprawna; odsyłacze|
|TG07|5|6|matematyka poprawna; doprecyzowania|
|TG08|5|3|hipoteza skończoności i przykład wyceny|
|Łącznie|61|40|bez błędnego głównego wyniku przy właściwych hipotezach|

## TG01
- 22: `K\subseteq L` podciałem to nieprecyzyjny skład składniowy: „niech K będzie podciałem L”. Jawnie ustalić homomorfizmy unitalne już tutaj, zamiast w TG02.
- 164: „przedstawiciel” zamiast „reprezentant”; zgłoszone też przez audyt globalny.
- 426–434: należy rozpocząć „Dla pierwiastka α wielomianu f w rozszerzeniu L/K...”; obecnie dla dowolnego α zapis f=(X−α)q nie jest uzasadniony.
- 464–481: w przykładzie K=F_p(t) zadeklarować p pierwszą, t przestępną oraz α w ciele rozkładu. Uzasadnienie Eisensteina poprawne.
- 538–541: argument wykładnika grupy i ograniczenia liczby pierwiastków poprawny, w tym F2; w dowodzie minimalności wielomianu i konstrukcji ilorazu, wieży, ciał rozkładu nie stwierdzono luk. Przykład dwóch pierwiastków kwadratowych uzasadnia niezależność stopni; pozostałe rachunki F4, stopnia 6 i Z/4 poprawne.

## TG02
- 119–125: konstrukcja domknięcia zawierającego zadane rozszerzenie algebraiczne L/K najprościej poprzez zastosowanie twierdzenia do L i przechodniość algebraiczności; obecne zdanie sugerujące metodę kolejnych pierwiastków pozostawia niepotrzebną lukę dla nieskończonego L.
- Po dowodzie 242–281 dodać jawny wniosek: skończone rozszerzenie generowane przez elementy rozdzielcze nad K jest rozdzielcze, gdyż każdy wielomian minimalny generatora nad pośrednim ciałem dzieli rozdzielczy wielomian nad K, zliczenie daje wszystkie [L:K] zanurzeń, a odwrotna implikacja wykazanego twierdzenia rozstrzyga. Stąd ciało rozkładu rozdzielczego wielomianu lub rodziny rozdzielczych wielomianów jest Galois (normalność przez odpowiednią część kryterium). To jest istotna brakująca jawna przesłanka dla TG02 w.504–510, TG05, TG06–08.
- 284 i 423: jawnie oznaczyć p pierwszą, t przestępną, α algebraiczną w odpowiednim rozszerzeniu, Ω zawierające L.
- 339–340: w kryterium normalności skończonej rodziny można określić dodatnie stopnie; dla L=K rodzina {X} wystarcza. 391–394: definicja Gal=Aut poza twierdzeniem (zgłoszona globalnie).
- 505–517: po cytacie o Frobeniusie dodać „endomorfizm ciała jest różnowartościowy, a na skończonym zbiorze jest więc bijekcją”, jeśli cytat nie podaje skończonego przypadku wprost.
- Pozostałe dowody: konstrukcja ideału właściwego i Zorna, indukcja wieży zanurzeń i izomorfizmu ciał rozkładu, kryterium normalności, normalny/nie-rozdzielczy przykład i konstrukcja F_q poprawne.

## TG03
- 24–47: ciało stałe, niezależność homomorfizmów i dowód Artina poprawne. W 134–142 można jawnie wskazać, że różnica rozwiązań ma nośnik zawarty w nośniku a, bo τ(0)=0; stąd anulowanie j0 naprawdę zmniejsza nośnik.
- 305: „rozdzielczość przechodzi na podrozszerzenia” wynika wprost z definicji (dla a∈E wielomian minimalny nad K ten sam).
- 351–360: dla dwóch pierwszych ciał stałych można jawnie wykonać ten sam argument inkluzja + zgodność stopni, który wykonano dla trzeciego. 417–420: normalność <τ> odpada, ponieważ σ τ σ^{-1}=σ²τ nie należy do <τ> (σ rzędu 3); obliczenie usuwa skrót.
- 464–469: ostatnie zdanie powinno wymagać normalności **i rozdzielczości**, a nie sugerować, że sama normalność wystarcza; przykład z TG02 daje nierozdzielcze normalne L/K i L^Aut=L. Notacja Gal dowolnego rozszerzenia wg audytu globalnego.
- Cała odpowiedniość, w tym surjekcja ograniczenia i przykład F_{p^12}, poprawna.

## TG04
- 42–57: niezależność bazy poprawnie wykazana. 183–200: d∈Q nie jest kwadratem, ale dla d<0 wybrać sqrt(d) w C; jawnie zaznaczyć wybór.
- 297–355: poprawny dowód elementu pierwotnego z rozłącznością par obrazów; wskazać przy pierwszym użyciu, że ograniczenia zanurzeń są wszystkimi zanurzeniami E przez TG02, już wyjaśnione niżej; nie potrzeba nowego twierdzenia.
- 173–178: zidentyfikować n=dr przed porównaniem współczynników (wynika z wieży), w tym znak normy (-1)^{dr}. 
- 593–595: „klasa modulo niezerowe kwadraty” w konkretnym przykładzie z d=5 jest poprawna; przy generalizacji wyraźnie ograniczyć klasę w K^×/(K^×)^2 do niezerowego wyróżnika, osobno przypadek 0.
- 638–657: wszystkie cztery wartości śladu/normy F4, przykład zmiany bazy i norm względnych, nierozdzielcza norma/ślad poprawne. Wyznacznik macierzy stowarzyszonej, przechodniość, niezdegenerowanie oraz surjektywność F_q sprawdzone.

## TG05
- 16–29: definicja wieży powinna wskazać wspólne ustalone domknięcie algebraiczne K dla wszystkich E_i, oraz f niezerowy dodatniego stopnia, chyba że osobno dopuszcza się niezerowe stałe (trywialnie nie mają pierwiastków). Dla tw. „stopnia co najwyżej cztery” (406–430) albo ograniczyć się do 1≤deg f≤4 jak w kryterium, albo dodać deg f=0 osobno, bez używania ciała rozkładu stałej, którego TG01 formalnie nie zdefiniowało.
- 88–118: zdefiniować μ_n np. w ustalonym domknięciu i wskazać, że grupa rzędu n cykliczna na mocy TG01 dowodu wykładnika (dowód działa dla dowolnej skończonej podgrupy multiplikatywnej ciała) lub dać krótki analogiczny argument. Obecne wcześniejsze twierdzenie tylko dla całego F^× skończonego ciała; ogólny lemat w TG07 dopiero później.
- 120–128: lemat o rozszerzeniu Galois z grupą cykliczną rzędu p zakłada jawnie skończoność E/F; inaczej [E:F]=p wymaga późniejszej teorii nieskończonej (TG19).
- 185–214: dla trywialnej grupy/czynników abelowych rzędu 1 pomijamy powtórzenia, a grupy G=1 dają szereg długości 0; homomorfizm cyklicznego czynnika na Z/pZ jest przez redukcję wykładnika i surjektywny. Wystarczy odesłanie do AA17, już użytej w TG01.
- 240–247: jawnie wyjaśnić normalność L'/K' (to ciało rozkładu tej samej rodziny wielomianów po dołączeniu K'; char0), a przy iniekcji G'→G obraz L jest L przez normalność L/K. W 250–262, dla H_i normalnej w H_{i-1}, wskazać zastosowanie fundamentalnej odpowiedniości do Galois L'/L'^{H_{i-1}}, a nie tylko bazowego L'/K'.
- 312–331: rodzina zanurzeń jest skończona z TG02, a K'_i ciało rozkładu skończonej rodziny nad K'_{i-1} i zawiera K'_{i-1}; każdy σ ogranicza się do automorfizmu na poszczególnych ciałach rozkładu. Surjekcje w dwóch końcowych ciągach dokładnych wymagają normalności K'_i/K oraz K'_r/K, warto dodać wprost.
- 346–394: wyróżnik i znak poprawne. Dołączyć odsyłacz do formy śladu TG04 i ujednolicić disc(f) według audytu globalnego.
- 410–425: S_n dla n≤4 włożona w S4 przez ustalanie pozostałych punktów; dla V4 dopisać elementarne sprawdzenie iloczynu dwóch różnych podwójnych transpozycji jest trzecią. W 386–401 obie pomocnicze identyczności wynikają wprost z ω+ω²=-1, ω³=1; dopisać (ω−ω²)^2=ω²−2+ω=-3.
- Dwa dowody kryterium S5 poprawne, rachunek sprzęgania ścieżki poprawny przy standardowym składaniu od prawej, znaki i granice funkcji X^5−4X+2 poprawne; w drugim użyto Cauchy'ego; rozwinąć wszystkie kroki jedynie przez odwołanie do bezpośrednio wcześniejszego pełnego lematu zamiast powtórzonego skrótu w w.550–575.

## TG06
- 5–22: jawnie n=[L:K] przy pierwszym użyciu. Ujednolicić z TG02 i TG04 zapis algebraicznego domknięcia zawierającego L w w.85–90.
- 29–72: niezależność homomorfizmów powtarza lemat TG03 (dowód poprawny); dołożyć dokładne nawiązanie do aa:lem:artin-independence. 
- 83–95: dodać dokładny odsyłacz aa:tw:trace-norm-embeddings zamiast ogólnego rozdziału; normę/ślad w Galois uzasadnia poprawnie.
- 98–159: wszystkie indeksy p_j, przypadek n=1, znak i wybór b poprawne. Przykłady C, sqrt2, F4 oraz addytywne w char2 z prawidłowymi rachunkami. 303–312: wskazać im(1−σ)⊂ker Tr także dla dowolnego σ, bo permutuje G przez mnożenie; jest to istotna właściwa inkluzja przy niecyklicznej grupie. Konkretna kontrpróba sqrt3 poprawna.

## TG07
- 40–78: dowód rzędu g_p poprawny, można wyjaśnić, że ord(g_p) dzieli p^e, a (g_p)^{p^{e-1}}≠1, bo inaczej ord(h_p) dzieli q p^{e-1}. W zapisie v_p(m) jawnie zdefiniować wykładnik p w m.
- 95–217: oba twierdzenia cykliczne dowody poprawne, char nie dzieli n, μ_n(F) rzędu n i niezależność homomorfizmów. Pierwsze użycie „liczba całkowita odwracalna w F” doprecyzować jako n·1_F≠0; globalna notacja przewiduje to.
- 288–310: w przykładzie nierozdzielczym można jawnie wypisać relację po pomnożeniu przez wspólny mianownik: sum_{j=0}^{p-1} P_j(α^p)α^j=0 z P_j∈F_p[T], nie wszystkie zero; wykładniki p k+j w różnych klasach. Pozostałe argumenty poprawne.
- 426–449: działania na F^×/(F^×)^p: oprócz zmiany przedstawiciela a podkreślić niezależność wyboru całkowitego przedstawiciela j modulo p, bo [a]^p=[1]; aksjomaty wynikają z praw potęgowania w przemiennej grupie. Stwierdzenie „Nie jest to ani iloczyn prosty grup, ani iloczyn tensorowy modułów” zastąpić „Operacja mnożenia klas nie jest operacją tworzenia iloczynu prostego grup ani iloczynu tensorowego modułów”; sama grupa może rozkładać się jako suma prosta C_p.
- Sześć przykładów oraz klasyfikacja p, warunek złożonego n=4 i rysunek trzech cyklicznie przestawianych korzeni poprawne.

## TG08
- 90–96: jawnie założyć **skończone** rozszerzenie Galois E/F; przejście do stopnia p i forma śladu wymaga tego, względnie odwołać się do późniejszego twierdzenia nieskończonej teorii (niezalecane).
- 96–145: dowód odwrotny prawidłowy, znaki w zmianie indeksów i warunek normowania u śladem zgadzają się również dla p=2; wzory norm/śladu odsyłać dokładnie do aa:tw:trace-nondegenerate oraz aa:lem:galois-norm-product.
- 149–169: rozwinąć przykład F_p(t) bez wymagania wcześniejszej wyceny: b^p−b=(P^p−P Q^{p−1})/Q^p; dla deg P>deg Q pierwszy składnik licznika ma ściśle większy stopień, więc różnica stopni wynosi p(deg P−deg Q)≠1, dla deg P≤deg Q różnica stopni ≤0 (przypadek licznika zero osobno). Skrócenie licznika i mianownika nie zmienia różnicy stopni. Jest to elementarne wyjaśnienie „bieguna w nieskończoności”, którego formalna teoria nie jest potrzebna.
- 215–241: klasyfikacja poprawna; [a]=a+wp(F) należy zapisać jawnie, a F/W przestrzeń nad F_p, p jest liczbą pierwszą. Wszystkie trzy przykłady poprawne.

Nie występują całki. Weryfikacja literalnych odsyłaczy i pełnej globalnej notacji jest w osobnym raporcie global-notation.md; tutaj stwierdzono powyższe uzupełnienia merytoryczne, granularności i jawności konstrukcji. 
