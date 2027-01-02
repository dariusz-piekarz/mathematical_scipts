# AP — dodatkowe interfejsy i pierwsza partia archiwów

AP-owner; migawka 9690eb5217383a8ee78cee8a68923eb9f2866283. Odczyt strukturalny dziewięciu rozdziałów, dodatkowy celowany skan pięciu ALG oraz czterech źródeł monolitycznych/planów i 13 szkiców TeX. Porównanie tez i wskazanych argumentów, nie pełny audyt. Bez zmian źródeł matematycznych.

| Rozdział | Blob | Wiersze | Proof |
|---|---|---:|---:|
| ALG-03 | 0c592cd50458d9d4b24101e242012de536a46bf3 | 711 | 8 |
| ALG-12 | 4c9b9f130002c6e953c67ecc10573cfe143dc91c | 1997 | 15 |
| ALG-15 | 5a42d552294d3f1057a226698d576a5c1132b152 | 2723 | 26 |
| ALG-22 | eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31 | 1948 | 29 |
| CAT-23 | de7fcd06f5b70959f6e1a20e8a56da4feb2bf598 | 295 | 14 |
| CAT-24 | 9cde627131db132316eaf3b358343638bbdfbed8 | 451 | 23 |
| OP-24 | f00f43cac58153bb659eef778ccb0b0735707f70 | 1112 | 19 |
| DA-19 | c3e85218031137391ea4d146570e58e951f454d8 | 3089 | 22 |
| TR-03 | e5b1265c3025b297b1531df5a8dcdbb91837c40e | 302 | 6 |
| Razem | | 12628 | 162 |

## Granice własności i zachowanie wyników

1. ALG-03, w. 411 i nast. definicja elementu całkowitego/domknięcia całkowitego — kandydat do zastąpienia odsyłaczem AP-06. tw:normalize-cusp (429), tw:local-unique-max (82), kryterium Jacobiego, krotność i stożek styczny to zastosowania do krzywych. Pozostają w ALG; nie usuwać konkretnego rachunku normalizacji ostrza.

2. ALG-15 — trzy ważne czysto algebraiczne wyniki:
   - ga:lem:normal-affine-local (655 i nast.): dla dziedziny całkowite domknięcie równoważne całkowitemu domknięciu wszystkich lokalizacji pierwszych lub maksymalnych; dowód oczyszczania mianowników dla dowolnego zbioru multiplikatywnego. Oddzielić wniosek geometryczny o pokryciu afinicznym.
   - ga:thm:normal-local-dvr (759 i nast.): noetherowska lokalna dziedzina wymiaru 1 całkowicie domknięta w ciele ułamków jest DVR. Początek dowodu wybiera a i minimalne n z m^n ⊆ (a), z=b/a; zachować pełny argument. Wynik jest rzeczywistą przesłanką kryterium Serre'a w ALG-17, a nie duplikatem równoważności regularności i DVR.
   - ga:thm:normal-intersection-height-one (1150 i nast.): A = przecięcie A_p dla ht p=1 wewnątrz Frac(A), z konwencją pustego przecięcia; argument maksymalnego anihilatora. Nie utożsamiać z ogólnym kryterium (S2) w ALG-17; dopasować dowody w obu kierunkach. Kandydaci AP-15/18.
   - ga:thm:class-group-factoriality (1845 i nast.) jest wynikiem z Cl(Spec A), dowód używa dywizorów Weila. W AP można wykorzystać czysto algebraiczną równoważność UFD i główności ideałów pierwszych wysokości 1, lecz nie wolno wprowadzać zależności dowodowej AP od dywizorów ALG; na tym etapie pełna wersja pozostaje ALG. Nie stwierdzono w tej partii osobnego dowodu pełnej teorii Dedekinda (w tym odwracalności ideałów).

3. ALG-12: ga:lem:affine-flat (1252) oraz ga:thm:flat-stability (1371) zawierają algebraiczne argumenty o lokalizacji, składaniu i zmianie bazy; AP-05 może przejąć odpowiednie lematy modułowe bez języka źdźbeł/schematów. Właściwe kryterium wartościowaniowe pozostaje ALG. ga:def:smooth-standard (1560) definiuje standardowo gładką algebrę przez odwracalny minor, ga:st:jacobian-lifting (1761) dowodzi podnoszenia przez ideał o kwadracie zerowym i jednoznaczności dla n=r. Kandydaci AP-20. ga:thm:smooth-flat-geometric (1577–1606) jawnie cytuje Stacks Project jako wynik zewnętrzny; nie nadawać mu statusu istniejącego pełnego dowodu. Morfizmy i włókna geometryczne pozostają ALG.

4. ALG-22: kwadratowo zerowe rozszerzenia, prezentacje, obcięty i pełny kompleks kotangensowy, rezolucje symplicjalne, trójkąt przechodniości, zmiana bazy, klasy przeszkód i teoria deformacji pozostają w ALG jako specjalistyczny ciąg. AP-20 ma dostarczyć różniczki Kählera i formalną gładkość w języku algebr, bez przejmowania całego kompleksu. ga:thm:cotangent-smooth i ga:thm:cotangent-base-change pozostają na razie w ALG; przejrzeć interfejsy po ostatecznej mapie jednostek.

5. CAT-23: cat:thm:projective-characterization, cat:def:resolutions, cat:thm:resolution-existence, cat:cor:resolution-homotopy-equivalence i cat:thm:enough-injectives-mod pozostają w CAT. CAT-24 cat:def:ext-tor (141–151) obejmuje nieprzemienny R i właściwe strony modułów. cat:thm:tor-balanced (210–228) uzasadnia obliczenie przez rezolucje płaskie i naturalność, cat:cor:tor-flat (229–235) daje zanikanie wyższego Tor dla płaskiego argumentu. Definicja płaskości i dowód rzutowy ⇒ płaski odsyłają już do AA-18. Zachować AA/CAT jako właścicieli ogólnej teorii. AP używa tych wyników, nie powiela ich i nie zakłada przemienności w CAT. Nie przenosić istniejącego ogólnego Ext/Tor do AP.

6. OP-24 def:op24-koszul (76–97), prop:op24-complex (99 i nast.): K_k = H tensor zewnętrzna potęga C^d, różniczka sumy A_j tensor kontrakcja, komutowanie operatorów i antykomutowanie kontrakcji. To operatorowa realizacja konstrukcji, z sumą ortogonalną kopii H. Nie stosować odwrotnej implikacji kryterium regularności ALG-17 do dowolnego modułu operatorowego. W AP podstawowy kompleks nad pierścieniem i jego algebraiczne twierdzenia, w OP własności normowe, Dirac, widmo Taylora, odwzorowanie spektralne, rachunek funkcyjny. Zachować lokalne definicje konieczne dla analizy.

7. DA-19 zawiera dwa gotowe wyniki czysto algebraiczne, których nie ujęto dotychczas w planie migracji:
   - da:lem:rg-algebraic-saturation-elimination (2209 i nast.): (G):h^∞ = (G,1-th) ∩ P. Dowód uwzględnia h=0. Kandydat AP-11.
   - da:st:rg-groebner-contraction (2276 i nast.): jeśli B jest bazą Gröbnera w porządku eliminacyjnym, B∩k[X] jest bazą kontrakcji; argument z wiodącym jednomianem i zakończeniem redukcji. Teza zakłada już istnienie bazy, więc nie dowodzi ogólnego Buchbergera. Kandydat AP-11. 
   Zachować zamknięty DA; na razie żadnej zmiany jego źródła, statusów ani etykiet. Dopiero po odbiorze AP i uzgodnieniu odsyłaczy rozważyć przekierowanie lub wydzielenie tych dwóch jednostek, z zachowaniem historii DA i rewalidacją tylko dotkniętego zakresu. Rosenfeld–Gröbner i eliminacja różniczkowa pozostają DA.

8. TR-03 (historyczne etykiety aa:) aa:def:invariants-hilbert, aa:lem:invariants-reynolds, aa:tw:invariants-finite i rachunki dla grup cyklicznych/dwucyklicznych pozostają w TR. Ogólna teoria stopniowanych modułów w AP jest warstwą podstawową, nie właścicielem specjalistycznych twierdzeń niezmiennikowych. ALG-24 ga:thm:git-finite-generation i Reynolds w kontekście GIT pozostają ALG.

## Dodatkowy skan aktywnych źródeł

ALG-19/20/21/23/24 (3277 + 13495 + 7470 + 1160 + 1465 = 26867 wierszy) sprawdzone słownikiem Buchberger, Gröbner, Lasker, Dedekind, going-down, Fitting, Auslander/Buchsbaum, wierna płaskość, uzupełnienia. 
- ALG-20 w. 4673–4680 używa wiernie płaskiej zmiany bazy do testowania równości podmodułów, w. 6014 używa uzupełnienia. Nie jest to dowód pełnej teorii wiernej płaskości ani uzupełnień. 
- ALG-21 ga:thm:toric-monoid-normalization — normalizacja algebr monoidów, właściciel ALG jako szczególny wynik geometrii torycznej; AP dostarcza całkowitość i normalność.
- ALG-19 izogenie, ALG-23 schematy Hilberta/Quot, ALG-24 GIT pozostają specjalistycznymi zastosowaniami.
- Brak trafienia pełnego Buchbergera, Laskera–Noether, Dedekinda, going-down, Fittinga, Auslandera–Buchsbauma w użytym słowniku; nie wnioskujemy o nieistnieniu poza zbadanym zakresem.

## Archiwa — partia A

Skan leksykalny 17 plików: trzy monolity (ALG 18497 w., CAT 1380 w., AT 24489 w.), plan AA (329 w.), trzy szkice AA (297/274/501 w.) oraz 10 szkiców ALG (15–24). Słownik obejmuje Buchberger/Gröbner, going-down, Dedekind, Lasker, Fitting, Auslander/Buchsbaum, rozkład prymarny, wierną płaskość, uzupełnienia; nie jest to pełne semantyczne porównanie archiwów.
- sources/pl/geometria_algebraiczna(1).tex, blob c5f95b2886cf1d27720af1cb501d85da04df4a9a: 8 trafień. W. 2464 zapowiedź baz Gröbnera. W. 6335 rozkład w k[x], w. 6374–6380 wyraźna uwaga o ogólnym twierdzeniu Laskera–Noether bez dowodu. W. 16802 wierna płaskość analityfikacji przywołana jako standardowy składnik GAGA, nie udowodniona. Pozostałe trafienia kontekstowe.
- sources/pl/teoria_kategorii.tex: 0 trafień. sources/pl/topologia_algebraiczna(2).tex: 6 trafień, kohomologia lokalna/układy współczynników i pierwotne łańcuchy, nie rozkład prymarny ideałów. Plan AA i trzy szkice AA: 0 trafień.
- Szkice ALG-15–18/21–24: 0 trafień w tym słowniku. ALG-19: 5, ALG-20: 17 (wierna płaskość i uzupełnienie w zastosowaniach), porównane z aktywnymi odpowiednikami. Wymaga później porównania różnic źródeł dla jednostek przenoszonych, nie całych audytów.
- Katalogi źródeł i szkiców rozpoznane; pozostałe archiwa, w tym szkice DA, LIE, LA i analizy oraz drzewa sources/pl, otwarte. W DA wcześniej przeprowadzono szeroki skan pod kątem Buchbergera, lecz obecny słownik AP jest szerszy; nie przypisywać mu automatycznie pełnego pokrycia.

## Następny krok
Dokończyć skan archiwów AP szerszym słownikiem; wyznaczyć mapę braków i sprawdzić, czy istniejące dowody ogólnego rozkładu prymarnego, going-down, uzupełnień i wiernej płaskości nie są ukryte w innych aktywnych rozdziałach (w tym ALG-00–24 i AA). Następnie mapa etykiet, odsyłaczy i kolejność logiczna AP. Bez zmian źródeł lub statusów.
