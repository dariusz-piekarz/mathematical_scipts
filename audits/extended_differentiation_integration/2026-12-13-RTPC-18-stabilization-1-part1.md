# RTPC-18 — stabilizacja 1, sekcje 1–2 (13.12.2026)

Kontynuacja partii 8. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DG-01, DK-01, E3, CI, standard terminologiczny, plan globalny, inwentaryzacja i trzy rejestry odczytane. Lokalny plan RTPC nadal nieodnaleziony; przydział i punkt wznowienia w raporcie.

Wejście fa4a62e2f57d99a9e07e3d2e0fc55649013b2c7d. Porównanie sekcji 1 z c4286e8ea3b43dda266bffb81da1bac85bbf607a i sekcji 2 z 3f4d62a1d89f62f950943e1801822dd25d9a9dce wykazało identyczność tekstową. Zależności: AM2-17 3340f8e0ef9d7b7dc83ae4425fbc0eafa6fb34e0 (M verified, E3, CI/PDF/S PASS); RTPC-17 72208e8feab3dc4efc91b63307376c4ea37b93b6 (M verified, E3); RTPC-19 51341770d4d6620f1c60dfcf1fdd1163994032d6 (M pending, E0, nie nadano statusu); FA-13 a929412e3ed8784163d6fd3101c468d518a836a3 (źródłowo sprawdzono thm:adjoint13, M pending, historyczny E2 na innym blobie, nie nadano statusu); LA-08 54e1301ee07faa6487020d5dc782dd4ab7f96266 (tematyczny cel def:lin8-wieloliniowe identyczny z wersją przy odbiorze sekcji 1; rejestry M/E odnoszą się do innego bloba). Weryfikacja lokalnych odsyłaczy oraz celów w RTPC-17, LA-08 i FA-13 jest źródłowa, nie produkcyjnym resolverem.

## Czysty odczyt 1 — teoria

| Jednostka | R3 | S3 | Uzasadnienie odczytu |
|---|---|---|---|
| def:multilinear15 | PASS | PASS | Wspólne ciało, ciągłość i osobna liniowość, norma maksimum produktu, supremum po niepustych kulach, kwantyfikatory symetrii i typy. Skończoność i aksjomaty normy wykazane w następnym stwierdzeniu. |
| prop:multi-banach15 | PASS | PASS | Skalowanie do otoczenia zera, zerowy argument bez dzielenia, odwrotny kierunek przez sumę po niepustych podzbiorach, minimum stałych, normowość, granica punktowa Cauchy'ego i oszacowanie wspólne; przejście p→∞ daje zbieżność normową. Zupełność wymagana wyłącznie w F. |
| rtpc:cor:symmetric-multilinear-banach | PASS | PASS | Zbieżność normowa implikuje punktową przez oszacowanie wieloliniowe; symetria przechodzi do granicy. Domknięta podprzestrzeń przestrzeni Banacha jest zupełna. |
| lem:currying15 | PASS | PASS | Typ obu przestrzeni, liniowość i oszacowanie T-tyldy; supremum iterowane daje izometrię. Konstrukcja T_A jest ograniczona i liniowa, obustronna jednoznaczność z izometrii i surjektywności. Zupełność niepotrzebna. |
| def:ck15 | PASS | PASS | Punktowa definicja rekurencyjna wymaga poprzedniej pochodnej na otwartym otoczeniu; rozdzielono istnienie i klasę C^m. Typ L^0, D^0, kierunek ostatniego różniczkowania i ciało jawne; konwencja h^m nie myli ewaluacji z potęgą. |
| rtpc:prop:multilinear-polarization | PASS | PASS | Wzór znakowy poprawny nad R i C: indeksy występujące k_j razy dają czynniki sum znaków o wykładniku k_j+1. Niezerowe tylko k_j nieparzyste, przy sumie m wszystkie równe 1; współczynnik 2^m m! i symetria. Przypadek m=1 i argument zerowy objęte. |
| thm:schwarz15 | PASS | PASS | Prostokąt parametrów mieści się w otwartej dziedzinie; dwie iterowane całki z odpowiednią kolejnością kierunków, zupełność przestrzeni operatorów i ograniczona ewaluacja. Ciągłość D²f daje jednostajną granicę na kwadracie; brak zamiany całkowania i założenia symetrii. Zero kierunku nie wymaga osobnego dzielenia. |
| cor:symmetric-higher15 | PASS | PASS | Indukcja: D^{m-2}f klasy C² do przestrzeni Banacha, utożsamienie izometryczne, symetria pierwszych dwóch argumentów; ograniczona ewaluacja tożsamości poprzedniej pochodnej daje symetrię pozostałych. Zamiany sąsiednie generują S_m. |
| prop:second-chain15 | PASS | PASS | Hipotezy dziedzin i obrazu, składanie jako ciągła mapa dwuliniowa, typy obu pochodnych operatorowych, reguła łańcuchowa i dwuliniowa na zgodnym RTPC-17; ewaluacja w drugim kierunku. Ciągłość drugiej pochodnej przez różnice czynników i lokalną ograniczoność. |

Odczyt teorii: 9/9 czysty; żadnych zmian tych jednostek. Wstęp i kontekst obu sekcji nie zawierają dodatkowych niezweryfikowanych konstrukcji; definicje w środowiskach i istotne wprowadzenia w dowodach objęte powyższą tabelą.

## Przykłady (1+1)

- ex:multi-poly15 — R3 PASS, S3 PASS, czysty odczyt 1. Wykorzystano udokumentowany rachunek partii 2; nie przeliczano go ponownie. Weryfikacja zakresu: dowolne B, nie tylko symetryczne; pochodne przez iniekcje, jednostajna reszta w normie wieloliniowej, teleskopowa kontrola ciągłości, stała pochodna rzędu m i znikanie dalszych. Wzór symetryczny jest specjalizacją. Nie zastępuje się lokalnego przykładu odbiorem AM2.
- ex:hessian15 — R3 PASS na wejściu (rachunek partii 3 zachowany), S3 defekt lokalny: operator A* nazwany, lecz brak jawnego typu, definiującej tożsamości i odsyłacza do FA-13; kontekst iloczynu skalarnego i normy doprecyzowano. Naprawa: A*∈L(H,H), kwantyfikatory u,v∈H, tożsamość iloczynu skalarnego, istnienie/jednoznaczność i (A*)*=A ze źródłowo sprawdzonego thm:adjoint13. Nie zmieniono rachunku DJ i D²J. S3 po naprawie oczekuje jednego czystego odczytu; przykład nie zaliczony jako czysty w tej partii.

Zapis poprawki 68e7a504132a07fbc70c52925b2537722a0715bf, wyjście 4e11d30924c1a017488536e77a3880a0a35209f2. Odczyt po zapisie potwierdził identyczność wszystkich fragmentów poza ex:hessian15, 28/28 etykiet w tej samej kolejności, 18 proof. Zmiana nie wpływa na czystość pozostałych 10 jednostek.

## Stan

Stabilizacja 1: teoria 9/21, przykłady 1/6, razem 10/27 (37,04%). W zakresie sekcji 1–2: 10/11 czystych, 1 przykład do odczytu po poprawce. Druga stabilizacja teorii i sceptyczny odbiór pozostają otwarte. Nie powtarzano odbiorów AM2; nie nadano formalnego DG-01/E3/DK-01; produkcyjny resolver, CLI i CI/PDF nieuruchomione. Rejestry kanoniczne bez awansu; raport jest dowodem zakresu odczytu, nie osobnym rejestrem statusów.

Następnie: czysty odczyt ex:hessian15 po lokalnej poprawce (bez ponownego rachunku), pierwsza stabilizacja sekcji 3–4 (6 teorii i 1 przykład). 
