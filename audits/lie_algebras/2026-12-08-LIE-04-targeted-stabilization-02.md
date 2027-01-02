# LIE-04 — druga stabilizacja i sceptyczny odbiór przykładu (08.12.2026)

Źródło chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex, blob 3e2a5f60f2b4a3abffeff8e221013125df8563a9, ref 3e0c5c7f24d98e74d5e0d33f326d925cbea22730. Poprzedni raport: 2026-12-08-LIE-04-targeted-stabilization-01.md. TeX niezmieniony.

## Druga stabilizacja
- Dowód 2: zastosowanie LA-20 legalne, ponieważ wielomian minimalny dzieli charakterystyczny; przypadek zerowy nie wymaga wyboru wartości własnej. Jeżeli suma wag nie jest wartością własną, nawias znika na mocy lematu 1; skalarne działanie S nadal daje tożsamość derywacji. Rozkład konkurencyjny jest porównany na przestrzeniach własnych; komutowanie przenosi się przez wierne ad. PASS.
- Dowód 3: komutowanie zapewnia niezmienniczość każdej wspólnej składowej, nie tylko pierwszego rozkładu; kryterium LA-19 obejmuje przestrzeń zerową. Dla t=0 funkcjonał zerowy, dla g=0 zbiór wag pusty. Ortogonalność wynika z wyboru t po ustaleniu pary wag. PASS.
- Dowód 4: c jest podalgebrą; ograniczenie formy całej g jest niezdegenerowane dzięki ortogonalności wag, bez założenia półprostoty c. Maksymalność toralna dotyczy h+Ks, nie c; każdy x w c ma nilpotentne ad_x na c, zatem Engel legalny. Lie zastosowano do c działającej na całej g, nie tylko na c. Zerowy ślad iloczynu i n w c pozwalają wyzerować n. Normalizator: dla każdej niezerowej wagi dobiera się t osobno. PASS.
- Dwie doprecyzowane jednostki: derywacja zgodna z LIE-02; definicja korzenia nie zakłada wymiaru przestrzeni korzeniowych, równość g_0=h pochodzi z dowodu 4. PASS 2/2.

## Sceptyczny odbiór przykładu
Wszystkie E_ji z i różnym od j należą do sl3; ślad XE_ji daje X_ij, a ortogonalność do różnic diagonalnych i 3 różne od zera wykluczają niezerową macierz w jądrze formy. H=E_ii-E_jj ma ślad zero, różnicę 2, co dowodzi zarówno maksymalności toralnej przez centralizator, jak i niezerowości funkcjonału. Rozróżnienie korzeni jest poprawne, gdyż anihilator płaszczyzny współczynników jest linią K(1,1,1), której przecięcie z płaszczyzną sumy zero jest zerowe w charakterystyce zero. Model rzeczywisty nie wymaga zanurzenia K w R. Typ A2 wynika z niezależnego modelu A_n w LIE-01. Historyczne rachunki normalizacji, nawiasów i diagramu zachowane; bez powtarzania zestawów regresji. PASS 1/1, przykład 1+1.

## Uzgodnienie zachowanego pokrycia
Dowód 1: doprecyzowana hipoteza derywacji nie zmienia jej treści; wykładnik p+q-1 działa również dla nieobecnej wagi. Dowód 5: używa rozkładu i ortogonalności oraz zerowego centrum, bez założenia jednowymiarowości. Dowód 6: używa parowania z 5, niezdegenerowania na h z 4 i toralności; ślad komutatora na niezerowej składowej wykorzystuje charakterystykę zero; standardowe nawiasy sl2 są w LIE-02. Żaden nie wymaga LIE-05 ani klasyfikacji. Lokalny łańcuch 1→2, 2 i 3→4, 3 i 4→5, 3–5→6 nie zawiera cyklu. LIE-01 służy wyłącznie do identyfikacji modelu A2. Zachowano wyniki V–VI AA-59, 3/3 dowodów, bez ponawiania historycznych audytów. Formalna globalna kontrola cykliczności odrębna.
Pięć blobów zależności zgodnych z raportem 01; sprawdzono również standard terminologiczny, który dopuszcza polskie określenie „przestrzeń dualna”.

## Stan
Teoria zmieniona 2/2, odrębny sceptyczny odbiór 3 zmienionych dowodów otwarty. Przykład 1+1 i integracja 3 zachowanych dowodów domknięte merytorycznie. Formalne E3/DG-01, manifest i odbiór techniczny otwarte. Nie zlecano dodatkowego CI. Następnie odrębny sceptyczny odbiór zmienionej teorii, manifest i odbiór techniczny.
