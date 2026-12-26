# LIE-19 — druga czysta stabilizacja (09.12.2026)

Właściciel: LIE-owner. Odrębny pełny odczyt 5 sekcji i 440 wierszy (wraz z końcowym pustym wierszem) źródła `drafts/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex`, blob cd88310719b98fd2386f6784a38ce08e8b934d7b; zgodny z pierwszym czystym odczytem. Oceniono szczególnie zakres hipotez, przypadki skrajne, arność argumentów oraz poprawność przejść między konstrukcjami. Nie zmieniono TeX-u.

| Jednostka | R3 | S3 | Uzasadnienie drugiego odczytu |
|---|---|---|---|
| 1: kontekst i notacja | PASS | PASS | Reprezentacja i dwuliniowe działanie równoważne na dowolnym K; alternujący nawias, brak założenia skończoności; symbole odziedziczone z jawnych odsyłaczy. |
| 1: lie:def:ce-cochains | PASS | PASS | Dla n<0 nie używa się niezdefiniowanych ujemnych potęg zewnętrznych. Dla n≥0 określona dziedzina i przeciwdziedzina. |
| 1: utożsamienie map | PASS | PASS | Własność uniwersalna AL-11 ma hipotezy dowolnego wymiaru i charakterystyki. Złożenie z odwzorowaniem uniwersalnym i jego odwrotność są jednoznaczne. |
| 1: stopień 0 | PASS | PASS | Hom(K,M) i M przez ewaluację w 1; pustą listę interpretuje się bez wprowadzania wieloliniowości w stopniu ujemnym. |
| 1: zmiana znaku | PASS | PASS | Argument dotyczy n≥2; z naprzemienności wynika antysymetria, nie założono jej odwrotności w char. 2. |
| 2: indeksowanie | PASS | PASS | Indeksy zaczynają się od zera, pomijane pozycje są określone, pozostałe nie zmieniają kolejności. Skrót C^n lokalny względem g,M. |
| 2: lie:thm:ce-differential | PASS | PASS | Dowód 1: dla n=0 działa wyłącznie pierwsza suma, dla n≥1 każda wartość f ma dokładnie n argumentów. W char. 2 znak kasuje się jako suma przeciwnych elementów; składnik z obiema pozycjami równymi znika dzięki [x,x]=0, nie przez antysymetrię. Przy n=1 przypadki wymagające dodatkowych indeksów są puste. Przesunięcie powtórzonego argumentu i własność uniwersalna dają istnienie i jednoznaczność; liniowość w f zapewnia typ d^n. |
| 2: lie:def:ce-differential | PASS | PASS | W n=-1 przejście z przestrzeni zerowej do M jest jedyne; dla n<-1 obie przestrzenie są zerowe. |
| 2: d¹ i d¹d⁰ | PASS | PASS | Nawias w d¹f ma znak minus, zgodność z aksjomatem modułu; rozpinające x∧y pozwalają wnioskować o mapie. |
| 3: lie:thm:ce-square-zero | PASS | PASS | Dowód 2: A^p,B^p działają między właściwymi stopniami; po dwóch operacjach suma liczby pozostawionych argumentów i wstawionych nawiasów wynosi n. AA i BA działające nawiasem: dwa działania na tym samym f(X) dają komutator, kasowany przez BA. AB/BA: różne indeksy, identyczny argument f i działający x, przeciwne znaki. BB rozłączne: cztery różne indeksy, w n=1 grupa pusta; odwrócenie par daje transpozycję pierwszych dwóch argumentów przy tej samej parzystości. BB zagnieżdżone: dokładnie trzy wybory na trójkę, wspólne pozostałe argumenty i Jacobi w pierwszym miejscu. Przy n=1 trójka wyczerpuje I, X_S pusta i f jest liniowe; n=0 i ujemne obsłużone wcześniej. Nie użyto dzielenia, wymiaru ani niezależności argumentów. Wcześniejszy rachunek znaków pozostaje zgodny. |
| 3: lie:def:ce-complex | PASS | PASS | Warunek d^{n+1}d^n=0 dla wszystkich całkowitych n, rodzinę stopniowaną określono przed nazwaniem. |
| 4: lie:def:ce-cohomology | PASS | PASS | B^n i Z^n w tej samej przestrzeni; B^n⊆Z^n dla wszystkich n; iloraz wektorowy. |
| 4: klasy | PASS | PASS | Równość klas iff różnica w obrazie poprzedniej różniczki; dla stopni ujemnych definicja daje przestrzeń zerową. |
| 4: lie:prop:ce-h0 | PASS | PASS | Dowód 3: ewaluacja jest izomorfizmem, jądro odpowiada dokładnie niezmiennikom, B⁰=0. |
| 4: lie:prop:ce-h1 | PASS | PASS | Dowód 4: C¹=Hom(g,M); warunek z d¹ i obraz d⁰ zgadzają się z LIE-11 także dla modułu dowolnego wymiaru. |
| 4: Whitehead I | PASS | PASS | Wszystkie dodatkowe hipotezy jawne; wynik dotyczy H¹ po identyfikacji, nie przeniesiono go na wyższe stopnie. |
| 4: lie:cor:ce-h1-trivial | PASS | PASS | Dowód 5: B¹=0 wymaga zerowego działania na całym M; warunek f na nawiasach równoważny zanikowi na ich rozpiętości. Projekcja surjektywna, faktoryzacja liniowa, obie konstrukcje wzajemnie odwrotne. |
| 4: lie:cor:ce-h1-adjoint | PASS | PASS | Dowód 6: moduł dołączony z LIE-02; centrum w H⁰, derywacje w Z¹. Kobrzeg −ad_m wyczerpuje ad(g), ponieważ m↦−m jest bijekcją także w char. 2; iloraz wektorowy, podprzestrzeń jawna. |
| 4: lie:prop:ce-h2 i wzory | PASS | PASS | Dowód 7: argumenty dowolne, omega naprzemienna, a liniowe; d²ω ma trzy argumenty, d¹a dwa; obraz zawarty w jądrze przez dowiedzione d²d¹=0. |
| 4: trywialne H² | PASS | PASS | Zanikanie składników działania nie wymaga abelowości g; cykliczna suma poprawna po antysymetrii nawiasu; jawny kwantyfikator a. |
| 5: lie:prop:ce-naturality | PASS | PASS | Dowód 8: nie jest wymagana odwracalność u, tylko K-liniowość i zgodność działania. C^n(u) zachowuje stopień, komutuje z różniczkami, w n=0 poprawnie interpretuje pustą listę, w n<0 ma zerową dziedzinę. Przenosi zarówno kocykle jak i kobrzegi; różnica reprezentantów w B^n przechodzi do B^n, więc klasa i liniowość są poprawne. Składanie i identyczność zachodzą przed ilorazem, więc również po nim. |
| 5: lie:cor:ce-vanishing | PASS | PASS | Dowód 9: AL-11 wyraźnie obejmuje k>n, także n=0. g=0 nie oznacza M=0; H⁰ pozostaje M. M=0 daje wszystkie stopnie zerowe. Przy obu zerowych operacjach d=0 również w n=0, co daje H^n≅C^n. |

## Zgodność wejść

Cztery źródła zależności mają identyczne bloby jak w pierwszym odczycie: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994, AL-11 569958d13750da3a2c9b71d2fb2a898e44127988, TOP-03 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1. Ponownie potwierdzono tezę AL-11 o zerowej potędze powyżej wymiaru oraz definicję odwzorowania kołańcuchowego w TOP-03. 17/17 etykiet unikalnych, 23/23 celów ref/eqref, 1/1 celu atlasref źródłowo, środowiska zbilansowane, 9 dowodów. Zachowano dowód wcześniejszej kontroli kombinatorycznej 23932 grup; nie wykonywano jej ponownie. Nie uruchomiono P2, CI/PDF ani wykonawczego resolvera. Brak przykładów w szkicu, nie dodano CE–Ext.

Wynik: drugi czysty odczyt PASS, 22/22 grup teorii, 9/9 dowodów, R3 22/22, S3 22/22. Stabilizacja 2/2 na identycznym źródle i zależnościach. Bez zmian TeX-u, aktywacji i rejestrów formalnych. Następnie odrębny sceptyczny odbiór i rozliczenie DK-01, później integracja i odbiór techniczny z formalnymi E3/DG-01. Integracja LIE-18 pozostaje odrębnie w kolejce.
