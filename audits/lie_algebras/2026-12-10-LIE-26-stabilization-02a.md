# LIE-26 — druga stabilizacja grup 1–2 (10.12.2026)

Odrębny ponowny odczyt po domknięciu pierwszej rundy (raport 01d), wiersze 1–636, 17 jednostek, 7 dowodów.

| Jednostka / wiersze | R3 | S3 | DG-01 — wynik |
|---|---|---|---|
| Kontekst 5–18 | PASS | PASS | Ciało C, skończony wymiar, prostota i nieabelowość; definicja LIE-03 zgodna. |
| Laurent 23–62 | PASS | PASS | Symbol liczności przed użyciem, zakres całkowity, skończone nośniki, iloczyn współczynników z sumą m+n=k; trzyindeksowa suma jest skończona, co pozwala grupować czynniki; jednostka i baza. |
| lie:def:loop-algebra 64–82 | PASS | PASS | Algebraiczny tensor nad C, typy obu czynników i nawiasu; istnienie i jednoznaczność wykazane bezpośrednio w następnym stwierdzeniu. |
| lie:prop:loop-bracket 84–168 | PASS | PASS | Rozpiętość tensorów i funkcjonały współczynnikowe, własność uniwersalna LA-10 dla przestrzeni dowolnego wymiaru; P_j odzyskuje dokładnie x_j, więc również zero ma jedyne rozwinięcie. Nawias z sumy po m,n nie zależy od reprezentacji, dwuliniowy, na tensorach prostych odtwarza iloczyn R. Jacobi z potęgi m+n+p i Jacobi w s. |
| lie:prop:loop-grading 170–198 | PASS | PASS | L_m obraz liniowy, P_m jest lewą odwrotnością, suma prosta z rozkładu, nawias zachowuje dodawanie stopni; stopień zero izomorficzny z s. |
| Pochodna formalna 200–210 | PASS | PASS | Wzór na skończonej sumie, także m=0 i m<0; typ R do R, liniowość, t jako mnożenie po różniczkowaniu. |
| lie:prop:loop-degree-derivation 212–260 | PASS | PASS | Kwantyfikatory x,f jawne. Wzór z m+n dokładnie Leibniz dla nawiasu na tensorach jednorodnych. Własność przez rozpiętość. Równanie (n-m)x_n=0 i charakterystyka zero dają przestrzeń własną L_m; L_m niezerowa z P_m, jądro L_0. |
| Forma B 262–298 | PASS | PASS | Prostota daje półprostotę, kryterium Cartana nad ciałem charakterystyki zero i skończony wymiar. Reprezentacja dołączona spełnia hipotezy LIE-03. Skalar lambda niezerowy zachowuje symetrię, niezmienniczość i niezdegenerowanie. d_0 jeszcze operator. |
| Kontekst CE 303–319 | PASS | PASS | L skrót, centrum i rozszerzenia z wcześniejszych definicji; trywialne działanie, przestrzenie Z^2, B^2, iloraz i delta. |
| lie:def:loop-cocycle 321–342 | PASS | PASS | Współczynniki jednoznaczne, skończoność sumy; dla tensorów jednorodnych warunek m+n=0 oraz czynnik m. |
| lie:prop:loop-cocycle 344–419 | PASS | PASS | Antysymetria przez m na -m, naprzemienność nad C. Cykl CE z LIE-19, niezmienniczość i symetria B utożsamiają trzy wartości, suma mnożników 2(m+n+p) zanika przy delta. Polaryzacja zapewnia x z B(x,x) różnym od zera; para x⊗t i x⊗t^-1 komutuje, ale omega ma niezerową wartość. Kobrzeg -a([u,v]) zeruje się na parze. |
| lie:def:loop-central-extension 421–440 | PASS | PASS | c wektor bazowy nowego składnika, utożsamienie jako przestrzeni, jawne mapy i,pi i nawias; nie utożsamia się L z podalgebrą. |
| lie:prop:loop-central-extension 442–492 | PASS | PASS | LIE-20 konstrukcja z kocyklu i jej przekrój kanoniczny dają klasę omega po podanym utożsamieniu, trywialny moduł i brak wymogu wymiaru. Klasa niezerowa, więc nierozszczepienie. Centrum s jest ideałem i nie jest całym s; test y⊗1 daje wszystkie x_m centralne i zerowe. Dla centralnego z w rozszerzeniu surjektywny rzut daje centralny pi(z)=0; jądro dokładnie Cc i centralne. |
| lie:prop:loop-extended-derivation 494–531 | PASS | PASS | Nowy operator zeruje c; suma omega(d_0 u,v)+omega(u,d_0 v) znika na tensorach przez m(m+n)delta, a potem przez dwuliniowość. Zgodność Leibniza na składniku pętlowym i centralnym. |
| lie:def:loop-affine-extension 533–553 | PASS | PASS | Nowy jednowymiarowy składnik Cd i operator odróżniony od elementu d; nawias na sumie prostej jest określony dla wszystkich argumentów i ma wynik w rozszerzeniu. |
| lie:prop:loop-affine-extension 555–629 | PASS | PASS | Naprzemienność, trójliniowy J i znak przy transpozycji; sumy proste rozpinane przez d i rozszerzenie. Trójka wewnętrzna, jedno d (warunek derywacji), dwa d (d_0^2 minus d_0^2), trzy d. Ideał i nawiasy z definicji. Test centrum stopniem zero usuwa część pętlową (centralny czynnik m delta_m0 i działanie d znikają); test stopniem jeden usuwa współczynnik d dzięki niezerowości y⊗t. Pozostaje Cc, odwrotne zawieranie jawne. |
| Ograniczenie zakresu 631–636 | PASS | PASS | Brak tezy o uniwersalności lub H²(L,C), następny model dopiero po normalizacji. |

Wszystkie 17 jednostek i 7 dowodów przeszło drugi czysty odczyt. Nowe R3=0, S3=0, DG-01=0. Bez poprawek, bez nowych przykładów. Pierwsza stabilizacja 5/5, druga 2/5 grup, 17/41 jednostek i 7/20 dowodów; pełne rundy 1/2. Następnie druga stabilizacja grupy 3 (10 jednostek, 6 dowodów), potem grup 4–5 i sceptyczny odbiór.

## Migawka i zależności
Właściciel LIE-owner. Migawka 0cb48fb86ba2da82b64ba638dc769d7849853883. Źródło drafts/pl/lie_algebras/26-algebry-afiniczne-petli-witta-virasoro.tex, blob 14e272903e489cd17c496f6e70ac4f75dfcd7bfa (bez zmian).

- chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex: 00d7ba943406312085218c36b25ec1664bbd7e42
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 60631c157127233a44827c472ed5f17fa94b1344
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex: 4914539f93225e5a5af56eb6e6d122787408a420
- drafts/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex: cd88310719b98fd2386f6784a38ce08e8b934d7b
- drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex: 874dc9a53b47c5ff7da00e20798862e61823222a
- drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex: 3734c30e487ae00a694d1b50faf1248debc34ab4
- drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex: ea3399199936356d087948cc7cd398e89395a12d

11/11 blobów zgodnych. 66/66 ref/eqref, 2/2 atlasref znalezionych w kontrolowanych plikach. 40 unikatowych etykiet, brak kolizji z kontrolowanymi zależnościami; stos środowisk i klamry poprawne. Brak pełnego resolvera, pełnej kontroli archiwów i checkoutu wykonawczego (P2 otwarte; scan z oryginalnego modułu nie uruchomiono). CI/PDF nie uruchamiano przed odbiorem matematycznym. Bez aktywacji i zmian formalnych rejestrów.
