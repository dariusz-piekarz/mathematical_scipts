# LIE-14 — audyt naprawczy i zachowanie historycznych dowodów (09.12.2026)

Odczyt 36c95a34eff317b568ff7874e62f8db377c6e8c2, publikacja na 4737467bd06e86bd701d74c34d2382ef45a8d6ba. chapters/pl/lie_algebras/14-mianownik-weyla.tex, blob ced646275f08ae3b82af7504ffdc1eef4487bddf -> 1e069a43086f0a842902ed556657481bd5ff5ae9. Historyczny AA-69 73550fe9088795bb4735414200fcc0ffde4120e0 identyczny z wejściem poza komentarzem. Zachowano wszystkie etykiety, pięć dowodów i jeden przykład, bez nowych wyników. Audyt naprawczy, nie czysty odczyt.

| Jednostka | R3 | S3 | Defekt i naprawa |
|---|---|---|---|
| Wstęp i kontekst | doprecyzowano | naprawiono | Baza grupy abelowej, nie algebraiczna baza pierścienia; stabilne odsyłacze, ciało skalarów, typ Phi, h_alpha, h_i, baza i porządek w Z. |
| Model E, W, wysokość, regularność i działanie pierścieniowe | naprawiono | naprawiono | Zanurzenie P, izomorfizm do R^r, przeniesienie iloczynu skalarnego, zgodność odbić na bazie korzeni, porównanie wzorów dla wag, wysokość, hiperpłaszczyzny, regularność, ścisła dominacja, orbita, stabilizator i działanie na Z[P] przed użyciem. |
| aa:lem:weyl-positive-permutation — teza | doprecyzowano | naprawiono | Indeks i oraz element neutralny ustalone. |
| Dowód permutacji i skracania | naprawiono | naprawiono | Rozkład korzenia, zredukowanie, inwolucja i obraz alpha_i, słowo i pusty iloczyn, indeks zmiany znaku, ortogonalne sprzężenie i dokładna liczba czynników. |
| aa:lem:weyl-regular-orbits — teza | doprecyzowano | naprawiono | Mu w P, orbita Wmu, regularność, stabilizator, nu w P+. |
| Dowód orbit | naprawiono | naprawiono | Niepustość i skończoność, indeksy, zachowanie regularności; każda dominująca waga regularna ściśle dominująca; osobno jednoznaczność i stabilizator oraz sprzężenie. |
| aa:lem:weyl-rho — teza | doprecyzowano | naprawiono | Rho w h*, przynależność do P jako wniosek; egzystencja lambda i jednoznaczność różnicy. |
| Dowód rho | naprawiono | naprawiono | Rozpisana suma po odbiciu, indeks i ustalony, porządek w Z. |
| aa:def:weyl-alternant | naprawiono | naprawiono | Typ wyznacznika i jego znak, suma skończona w Z[P], przynależność wnu do P, podgrupa addytywna. |
| aa:tw:weyl-alternant-basis — teza | doprecyzowano | doprecyzowano | Ustalony kontekst i grupa addytywna. |
| Dowód bazy alternantów | naprawiono | naprawiono | Bijekcja podstawienia i znak odwrotności, współczynniki po obu stronach, odbicie korzeniowe w W, znak -1, zerowanie nad Z, nośnik jako suma orbit, zero jako pusta kombinacja. |
| aa:tw:weyl-denominator — teza | doprecyzowano | doprecyzowano | Ustalony pierścień i kontekst. |
| Dowód mianownika | naprawiono | naprawiono | D w Z[P], czynniki dobrze określone, indeksy, odsyłacze, antyniezmienniczość po generatorach przez multiplikatywność, rozwinięcie po podzbiorach, pusta suma, dodatnia wysokość niezerowej dominującej lambda, zakres b_i. |
| aa:prz:weyl-denominator-small | naprawiono | naprawiono | A1/A2, wagi fundamentalne, dodatnie korzenie, formalne zmienne, pośredni krok mnożenia, współrzędne w Z^2, słowa odbić, zamknięcie orbity i trywialny stabilizator, znaki wyznaczników. Dane i metoda historycznego rachunku nie zmienione. |
| Zakończenie | bez nowej tezy | naprawiono | L(lambda) wskazany przez klasyfikację, zachowana zapowiedź następnego rozdziału. |

Zależności: 01 b7c0d58b4fd43c8f4153a76b6f66a038e907389a; 04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; 05 7316c39e9fb5d1f93f24a03157fad02509676d0c; 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 12 9bc75d67cb910f72920df49aa20a638275be8075; 13 dec2c032ad114e5119a1e1f56224bc9791876515. 13/13 różnych celów ref jednoznacznych w odczytanych źródłach, 8 etykiet zachowanych, środowiska statycznie zrównoważone. Brak pełnego resolvera, kompilacji, lokalnego checkoutu i wykonawczego P2.

AGENTS.md §5.1, decyzja 09.12.2026: wyjątek jednego lokalnego odczytu dotyczy jednostek z udokumentowanym E3/DG-01. W bieżących M/E LIE-14 ma pending/E0; historyczny AA-69 D/P (raport III, CI 45487432900, PDF 14963943990) zachowano jako dowód, nie jako formalny E3/DG-01. W dalszym odczycie wykorzystać wcześniejsze pokrycie bez powtarzania DEN-01/02; ustalić brakujący zakres odbioru. DK-01 otwarta, manifest po odbiorze. CI/PDF odroczone z powodu AA, bez dodatkowego CI. Szkic 18 odroczony.
