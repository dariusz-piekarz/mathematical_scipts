# LIE-01 — diagnostyka R3/S3 wcześniej odebranego materiału

Odczyt: 9d516e5172c881ca241e0c4d884a98da2676fab3, `chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex`, blob b7c0d58b4fd43c8f4153a76b6f66a038e907389a, wiersze 1–967. Właściciel LIE-owner; partia LIE-01–04 zlecona 09.12.2026, szkic 18 odroczony. Odczyt ręczny przez API, bez wykonawczego P2. Podstawa: AGENTS §4.1a i §5.1, DK-01 i plan. Historyczny formalny odbiór E3/DG-01: `audits/lie_algebras/2026-12-08-LIE-01-technical-acceptance.md`, 00e897e7592aff4d124e40da96a8e11adb00538d, CI 48067663173 PASS, ten sam blob. Zachować te odbiory; nie powtarzać historycznych rachunków ani audytu poprawności niezmienionych dowodów.

| Jednostka (wiersze odczytu) | R3 | S3 | Ustalenie |
|---|---|---|---|
| 1–14, wstęp | PASS | PASS | zakres euklidesowy i jawny odsyłacz do definicji McKaya |
| aa:def:generalized-cartan, 16–29 | PASS | defekt | jawnie n całkowite, rozmiar i dodatnie wpisy D, ten sam D przy DC dodatnio określonej, wierzchołki i różne indeksy |
| aa:prop:mckay-cartan, 31–68 | PASS | defekt | n to liczba klas reprezentacji, d w tej samej kolejności co A, I i jądro nad R, zakres sum i t |
| 70–72, grupa trywialna | PASS | PASS | jawny przypadek brzegowy |
| aa:def:root-system, 76–96 | PASS | defekt | jawnie s_alpha:E→E, x∈E, grupa O(E); wprowadzić symbol iloczynu skalarnego |
| aa:lem:root-difference, 98–115 | PASS | PASS | dwa nieproporcjonalne korzenie, dodatniość, całkowitość |
| aa:def:root-base, 117–129 | PASS | PASS | baza przestrzeni E; n wynika z bazy; klasy rozłączne, bo korzenie niezerowe |
| aa:tw:root-base, 131–182 | PASS | defekt | współczynniki t_alpha rzeczywiste, skończona unia hiperpłaszczyzn zamiast niejednoznacznej „sumy”; wyraźnie zbiór korzeni dodatnich względem h przed wyborem bazy |
| aa:tw:weyl-chambers, 184–266 | PASS | defekt | wskazać w∈O(E), alpha∈Phi, zakres indeksów i k_i całkowite nieujemne w definicji wysokości; w w maksymalizacji należy do W(Phi) |
| aa:tw:root-cartan, 270–317 | PASS | defekt | C=(c_ij) dla 1≤i,j≤n, x∈R^n i x≠0 w formie Grama; ortogonalne podzbiory rozkładu niepuste |
| aa:def:dynkin, 319–331 | PASS | defekt | wierzchołki 1,…,n, i≠j, w przypadku abstrakcyjnym jawnie C typu skończonego, D symetryzator i wskazanie mniejszego D_ii; niezależność orientacji od wyboru D wynika z ilorazu |
| aa:tw:finite-dynkin, 335–518 | PASS | defekt | rozmiar C, I i S; Q na wierzchołkach podgrafu, u i jego zerowe przedłużenie odróżnić; m≥1 w odwrotności T_m, T_0 tylko konwencja wyznacznika; rozmiary bloków H,J,R i x,y w dopełnieniu Schura; n=a+b w ścieżce; w konstrukcji odwrotnej jawnie c_ii=2 i c_ij=0 poza krawędziami |
| 520–568, diagramy | PASS | PASS | oznaczenia typów i długości ramion wynikają z klasyfikacji, zachować rysunki |
| aa:tw:root-uniqueness, 572–595 | PASS | defekt | w tezie jawnie dwie przestrzenie E,E' i uporządkowane bazy o wspólnej macierzy; w dowodzie L:E→E', x,y∈E, Phi,Phi' |
| aa:tw:simply-laced-realization, 597–644 | PASS | defekt | w tezie n oznacza stopień C, także dla E; x∈R^n w oszacowaniu i beta∈Phi_C w argumentacji o znakach |
| aa:prz:classical-roots, 646–722 | PASS | defekt | przy obliczaniu iloczynu kolejnych różnic jawnie i+1≤n dla A, i+1≤n−1 dla pozostałych (ostatni korzeń innego typu); tabelę interpretować w ustalonych przestrzeniach |
| aa:prz:f4-roots, 724–798 | PASS | defekt | e_i standardowe, 1≤i,j≤4, znaki niezależne, beta∈Phi w parowaniach; jawnie x∈Phi w kontroli odbicia |
| aa:prz:g2-roots, 800–841 | PASS | defekt | e_i standardowe w R^3, zakres krótkich indeksów, a,b∈R w niezależności, jawny zwykły iloczyn skalarny odziedziczony z R^3 |
| aa:cor:root-classification, 843–873 | PASS | PASS | zakres typów i relacja równoważności określone przez wcześniejsze wyniki |
| przykład grup Weyla, 877–923 | PASS | defekt | jawne oznaczenia W(X_n), zakresy n przez przykład modeli; C_2 jako grupa w odróżnieniu od typu C_2; przestrzeń działania N i zakres sigma |
| aa:cor:mckay-finite-dynkin, 925–960 | PASS | PASS | grupy i zakresy indeksów określone, m=2 osobno |
| 962–967, zakończenie | PASS | PASS | zakres nieudowodnionej dalszej teorii wyraźnie oddzielony |

Diagnostyka 22/22 jednostek w powyższym podziale, 14 jednostek wymagających doprecyzowania S3. Nie stwierdzono w odczycie sformułowań konieczności rozszerzania hipotez matematycznych; R3 lokalnie bez wykrytego defektu, nie jest to nowy DG-01 ani audyt poprawności dowodów. TeX niezmieniony. DK-01 otwarta do naprawy, jednego odczytu zmienionych fragmentów i sprawdzenia konkretnych zastosowań, w szczególności konwencji macierzy Cartana użytej dalej w LIE. Nie zmieniać etykiet, numeracji, wyników i rysunków. LIE-02–04 nieodczytane w tej partii. CI/PDF i rejestry bez zmian. Następnie naprawy wskazanych jednostek LIE-01 i jedna lokalna rewalidacja według §5.1, a potem LIE-02. Odbiór techniczny LIE-10–17 nadal odroczony do usunięcia blokady AA.
