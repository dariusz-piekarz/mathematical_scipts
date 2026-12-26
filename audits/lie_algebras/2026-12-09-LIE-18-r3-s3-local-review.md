# LIE-18 — lokalny odbiór kompletności R3/S3 (09.12.2026)

Właściciel: LIE-owner. Szkic `drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex`. Punkt wejścia f312ff5129bff239e0d4b970b02478a004711d52, po odczycie 120b3b3f7429833f29d67324aac346e06fac639c (18 doprecyzowań, fbd58258812aaa47c133e6c8fb94b21774b64420), końcowy blob 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a (3 doprecyzowania, fbe0bf6887c34dd9fd7211b547420bcae586f19a). Razem 21 zamian w tej partii, 86 łącznie z poprzednią. Odczyt zmienionego zakresu, porównanie z wcześniejszym odbiorem merytorycznym 2+1 teorii i 1+1 przykładów w 2026-12-08-LIE-18-skeptical-theory-review.md, naprawami 2026-12-09-LIE-18-r3-s3-repair.md i preflight 2026-12-09-LIE-18-dependency-r3-s3-preflight.md. Poniżej końcowa ocena kompletności, nie deklaracja wykonania nowych rund 2+1/1+1.

| Jednostka / wiersze | R3 | S3 | Kontrola zmienionego zakresu |
|---|---|---|---|
| Kontekst 5–9 | PASS | PASS | dowolne K i wymiar g, unitalne K-algebry i K-liniowe homomorfizmy, nawias A^-; char. 2 nie wykluczona |
| lie:def:enveloping 11–26 | PASS | PASS | potęgi tensorowe nad K i stopień 0, I w T(g), q i iota, rzut na K dowodzi właściwości I; bez założenia injektywności |
| lie:thm:enveloping-universal 28–45 | PASS | PASS | typ F i f~, argumenty tensorów, t,s w T(g), jądro i iloraz; warunek f~ iota=f wystarcza |
| lie:cor:enveloping-modules 47–60 | PASS | PASS | struktury V/W i zgodność działania K, End przed użyciem, id_V także dla V=0; centralność i generowanie przez słowa zapewniają odpowiedniość |
| lie:thm:pbw 64–128 | PASS | PASS | indeksy, funkcjonały, porządek i puste słowo, L/R oraz D; indukcja na N0² i Jacobi bez dzielenia; nie zmieniono reguł redukcji |
| lie:cor:pbw-embedding 130–136 | PASS | PASS | x w g; niezależność jednomianów długości 1, także g=0 |
| lie:def:pbw-filtration i konstrukcja gr 140–152 | PASS | PASS | pi, F_n nad K, F_-1=0, p,q,r całkowite; av+ub+ab ma wymagany stopień lub jest 0 na brzegu, łączność i jedynka |
| lie:thm:pbw-associated-graded 154–166 | PASS | PASS | izomorfizm stopniowanych K-algebr z jedynką, baza dowolna, n całkowite; rzut na skończony nośnik liniowy, nie musi być homomorfizmem Liego |
| Konwencja zanurzeń 170 | PASS | PASS | dla każdej rozważanej algebry osobno |
| lie:ex:pbw-abelian 172–175 | PASS | PASS | jawna niezależność x,y i całkowite wykładniki, PBW daje bazę; g=0 daje K |
| lie:ex:pbw-heisenberg 177–192 | PASS | PASS | lokalne K char. 0 i U(n3), stopnie filtracji, relacje niezmienione; zachowano poprzednią weryfikację rachunku |
| Zanurzenie U(h) 196 | PASS | PASS | powrót do dowolnego K/g, rozłączne indeksy baz, obrazy jednomianów PBW dają injektywność |
| Prawa wolność 198 | PASS | PASS | skończony nośnik współczynników w U(h), prawa strona i jednoznaczność z bazy PBW |
| lie:def:induced-module 200–217 | PASS | PASS | typy M, a,u,m, bilansowanie (au)r, działanie K przez k1; struktura modułu wynika na tensorach prostych |
| lie:thm:induced-pbw 219–235 | PASS | PASS | typ pary i sumy prostej, u_bm ma skończony nośnik; bilansowanie i złożenia, składowa 1 zapewnia injektywność |
| lie:thm:induced-universal 237–249 | PASS | PASS | typ Hom, restrykcja V, złożenie z m→1⊗m, F z dziedziną i przeciwdziedziną; U(h)-liniowość i zbilansowanie |
| Kontekst Verma 253–258 | PASS | PASS | char. 0, algebraiczne domknięcie, półprostota i skończony wymiar, h*, przestrzenie korzeniowe, jednowymiarowy K_lambda; nawias działa zerowo |
| lie:thm:verma-induced 260–276 | PASS | PASS | dowolna lambda, ustalony generator docelowy v, odrębne v_lambda i v~, U(n^-); cykliczność i warunki z 12, złożenia identycznościowe |
| lie:cor:verma-pbw-weights 278–294 | PASS | PASS | alpha w Phi+, f_alpha w odpowiedniej przestrzeni, v w M, całkowite wykładniki, formuła działania t; niezerowość dzięki bazie |
| Krotności wag 296 | PASS | PASS | beta w h*, przestrzeń wagowa, rodziny N0^{Phi+}; porównanie współczynników, wysokość i skończoność, P tylko w dziedzinie funkcji partycji |

R3/S3: 20/20 jednostek (18 teoretycznych i 2 przykłady); dziewięć dowodów zachowuje poprawność w zmienionym zakresie. DK-01 merytorycznie domknięta na powyższym blobie. Nie przypisujemy formalnego E3/DG-01 przed aktualnym odbiorem technicznym. Odczyt nie jest nową pełną stabilizacją 2+1; wcześniejsze dowody odbioru zachowane w zakresie wykazanej zgodności. Nie przeliczano przykładów.

## Zależności i kontrola statyczna

8/8 blobów zgodnych z preflightem:
- LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- LIE-05 b5b68e3ded6467214fa4012decc77bc2fb960f02
- LIE-06 503dadfefe755b62e34237a834c4329ce44ce1f1
- LIE-12 9bc75d67cb910f72920df49aa20a638275be8075
- LIE-17 e568b6d885c1c6ec65603f7f79d3b70ffd549618
- AL-10 f85a9195b0ac27177a3a4b3bb1a003cd969b7b8d
- AL-11 569958d13750da3a2c9b71d2fb2a898e44127988
- AA-18 e7569717f17b0b5c40307406b5f783a444989aa4

15 unikalnych etykiet, 27/27 różnych jawnych celów ref (9 wewnętrznych, 18 zewnętrznych), bez niezgodności begin/end. 9 proof, 2 przyklad. Nowy odsyłacz do definicji K-algebry w AL-11 istnieje. Nie wykonano checkoutu, generatora, P2, CI ani kompilacji.

## Preflight integracji

Na odczytanym stanie katalog, inwentaryzacja, M/E, manifest oraz książka zawierają 17 aktywnych rozdziałów. Szkic 18 jeszcze nieaktywny. Książka importuje wyłącznie representation_theory; odsyłacze nowego rozdziału wymagają także abstract_algebra oraz linear_algebra. Workflow aa-tg-validation.yml kompiluje pięć książek (AA,TG,DA,TR,LIE), lecz nie AL. Samo dodanie dwóch externaldocument i rozdziału nie wystarczy do kompilacji w czystym środowisku. Przed aktywacją uzgodnić rozszerzenie kontekstu kompilacyjnego o AL, filtry wejść, zależne workflow i odpowiednie regresje; sprawdzić wprost bieżącą konfigurację, nie wyłączać bramek. Integracja pozostaje otwarta. LIE-19 wg planu: kompleks Chevalleya–Eilenberga, d²=0, H⁰/H¹/H²; nie powielać pierwszego lematu Whiteheada w LIE-11.
