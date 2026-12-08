# LIE-10 — trzecia partia stabilizacyjna (08.12.2026)

Odczyt 978f70dcb3a4e004b715cdbb2c610e2ae91692e1; LIE-owner potwierdzony w planie. Źródło chapters/pl/lie_algebras/10-reprezentacje-wagi-najwyzsze.tex, blob 41fa8809f3e26fe20fe635b3ca66302b244d1948 → 6acaf291bdbf941ce699c1afdfc920d43e271e8f. Odczyt AGENTS, DK-01, instrukcji pilotażu i rejestrów. Brak lokalnego checkoutu wykonawczego: ręczne odczyty i kontrola odsyłaczy oraz bloków na przypiętych źródłach, bez deklarowania P2.

## Druga stabilizacja

- 1 (aa:tw:lie-weight-decomposition): PASS 2/2. V=0 osobno, ograniczenia do trójek sl2 nad algebraicznie domkniętym K charakterystyki zero spełniają hipotezy klasyfikacji i pełnej redukowalności. Komutujące operatory zachowują przestrzenie własne; podzielność wielomianów minimalnych daje diagonalizowalność ograniczeń. Baza h_i identyfikuje krotki z funkcjonałami. Skończoność widm, przesunięcie również dla nie-wag i rozkład podmodułu U (także U=0) uzasadnione. Bez ogólnej pełnej redukowalności.
- 2 (aa:tw:lie-weight-reflection): odczyt naprawczy, nieczysty. Równość krotności poprawna również dla W_eta=0 i wartości spoza widma. Brak jawnego wskazania twierdzenia o generowaniu rzeczywistej grupy Weyla przez odbicia proste oraz rozwinięcia wierności działania nad K. Dodano odsyłacz aa:tw:weyl-chambers, sprawdzenie hipotez (zredukowany krystalograficzny układ i baza), odsyłacz do aa:lem:lie-simple-root-basis i wyjaśnienie identyczności obrazów wiernych działań. Bez utożsamiania K z R. Ostrożnie klasyfikujemy jako istotne uzupełnienie uzasadnienia, tylko dowód 2 wraca do 0/2+1.
- 4 (aa:tw:lie-highest-necessary): PASS 2/2. Maksymalna waga istnieje w skończonym niepustym zbiorze, jej przestrzeń jest niezerowa z definicji. Dla dowolnego wektora najwyższego oba wzory komutatorowe mają właściwe hipotezy. Pierwszy zanik m+1, także m=0, daje lambda(h_i)=m w charakterystyce zero; nie porządkujemy K. W module nieprzywiedlnym lemat cykliczności i antysymetria porządku zapewniają jednoznaczność i wymiar jeden. Bez założenia istnienia modułu dla każdej wagi dominującej.

## Odrębny sceptyczny odbiór

- 3 (aa:lem:lie-highest-cyclic): PASS 2+1. Nie potrzeba PBW ani komutowania różnych f_i: indukcja zachowuje kolejność słowa, [e_i,f_j]=delta_ij h_i jest dostępne w LIE-06. Słowo puste i wektory zerowe nie tworzą wyjątku. Stabilizator S jest podalgebrą; generowanie przez e_i,f_i niezależne od klasyfikacji reprezentacji. Minimalność podmodułu daje W=S. Niezależność prostych korzeni i charakterystyka zero wykluczają powrót niepustego słowa do lambda, a bezpośredniość rozkładu uniemożliwia uzyskanie dodatkowego wektora tej wagi z kombinacji niższych. Bez założenia prostoty W.
- aa:prz:lie-highest-sl3: PASS 1+1. Zachowano wcześniejszy dowód rachunkowy. Hipotezy modelu i trójek z LIE-04/06 sprawdzone. Działanie sprzężone ma właściwą dziedzinę i znak komutatora. Każdy niezerowy podmoduł przecina niezerowo jednowymiarową przestrzeń wagową i zawiera jej wektor bazowy. Niezerowe działania podnoszące i obniżające łączą trzy przestrzenie w obu reprezentacjach; znak minus nie zmienia rozpiętości. Różne wagi najwyższe wykluczają izomorfizm. Diagram wskazuje kierunki, nie współczynniki; skład do PDF.
- 5: zachowano poprzednie sceptyczne uzgodnienie historyczne, bez powtórnego audytu.

Porównanie bloków proof przed i po: [true,false,true,true,true]; cały fragment przykładu z TikZ identyczny. Zmiana dowodu 2 nie jest zależnością pozostałych dowodów ani przykładu. Hipotezy i tezy bez zmian. DK-01 zachowana z kontrolą uzupełnionego fragmentu; brak nowych niekompletności.

Zależności zgodne: LIE-01 b7c0d58b4fd43c8f4153a76b6f66a038e907389a; LIE-02 fcf00aa41c4eb011088e651b45d6ccfa54215125; LIE-04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; LIE-05 7316c39e9fb5d1f93f24a03157fad02509676d0c; LIE-06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3.
10 etykiet, 20/20 różnych celów ref jednoznacznych w odczytanych źródłach, środowiska zrównoważone. Nie wykonano kanonicznego skanera ani coverage gate. Manifest, formalne E3/DG-01 i CI/PDF otwarte. Bez dodatkowego CI (automatyczne wyzwalacze mogą zadziałać). Brak porównywalnego pomiaru czasu.

Następnie: pierwszy czysty odczyt 2, odrębny sceptyczny odbiór 1 i 4; potem drugi czysty i odrębny sceptyczny odczyt 2. Nie ponawiać odebranych rachunków, dowodów 3,5 ani przykładu.

## Uzgodnienie R3/S3 po zmianie standardu

Równoległy HEAD a712a9726bd6407ab2abf7dd3eb599d02a23d698 zmienił wyłącznie trzy dokumenty standardów, bez zmiany źródła, planu, zależności i rejestrów LIE. Odczytano nowe kryteria. Poniżej klasyfikacja rzeczywistych dowodów DK-01 z raportu 02 i bieżącego odczytu, nie nowa runda stabilizacji. Obie osie rozróżniono dla wszystkich jednostek:

| Jednostka | R3 | S3 | Podstawa |
|---|---|---|---|
| Wprowadzenie | PASS | PASS | K, g, h i trójki, działanie i zanurzenie Z w K określone z hipotezami |
| aa:def:lie-module-weight | PASS | PASS | Warunek konieczny i wystarczający, niezerowa przestrzeń, typ lambda i kwantyfikacja t |
| aa:tw:lie-weight-decomposition | PASS | PASS | Hipotezy sl2, przypadki zerowe, zakres przesunięcia i podmodułów, typy i skończoność |
| aa:def:lie-dominant-integral i akapit porządku | PASS | PASS | Istnienie jednoznacznej bazy sprzężonej, porządek częściowy, jawne P/P+, współczynniki w Z |
| aa:tw:lie-weight-reflection | PASS | PASS | Równość krotności również poza widmem, typ s_i i W_eta; doprecyzowana identyfikacja grup na właściwym modelu |
| aa:def:lie-highest-vector i akapit równoważności | PASS | PASS | v niezerowy, oba kierunki warunku, dodatnia podalgebra i jawny zakres indeksów |
| aa:lem:lie-highest-cyclic | PASS | PASS | Konstrukcja podmodułu i minimalność, słowo puste, indeksy i typy wag |
| aa:tw:lie-highest-necessary | PASS | PASS | V niezerowe, dowolny wektor najwyższy, pierwszy zanik i char. zero, kwantyfikacja |
| aa:tw:lie-highest-uniqueness | PASS | PASS | Wspólne g,h,Delta, proste niezerowe moduły, projekcje z określonych przestrzeni, oba kierunki |
| Akapit końcowy teorii | PASS | PASS | Rozdzielenie konieczności i jednoznaczności od późniejszego istnienia i pełnej redukowalności |
| aa:prz:lie-highest-sl3, diagram i podpis | PASS | PASS | Dobrze określone działania, nieprzywiedlność, typy macierzy i funkcjonałów, zakresy indeksów, znaczenie strzałek |

R3/S3 dotyczą kompletności sformułowań, nie nadają dowodowi 2 czystej stabilizacji po korekcie. Nieprzejrzany zakres DK-01: brak w ramach udokumentowanego odczytu rozdziału. Formalny DG-01 nadal otwarty.
