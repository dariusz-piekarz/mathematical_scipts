# LIE-19 — zakończenie tworzenia materiału (09.12.2026)

Właściciel: LIE-owner. Szkic `drafts/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex`, commit e5f42ee930d0b2e431e009800f3d3680cc57a929, blob 37d3312e80e98edcd511bfa116fe23e2fca301ef; poprzedni blob 8e94a13fe277d7085bf759d855f938066278bfde. Sekcje 1–3 zachowano, zmieniono jedynie końcowy komentarz zapowiadający partię. Zrealizowano 5/5 sekcji uzgodnionego rdzenia.

## Materiał sekcji 4–5 i R3/S3 podczas pisania

| Jednostka | R3 | S3 |
|---|---|---|
| lie:def:ce-cohomology i klasy kocykli | B^n⊆Z^n z d²=0; iloraz, równoważność reprezentantów, stopnie ujemne | typy jąder, obrazów, przestrzeni ilorazowych i reprezentantów |
| lie:prop:ce-h0 | ker d⁰ i B⁰=0, kanoniczny izomorfizm | M^g, ewaluacja w 1 |
| lie:prop:ce-h1 | warunek kocyklu i kobrzegu, zgodność z definicją w LIE-11 | dziedziny, działanie, zmienne i kwantyfikatory |
| Odwołanie do Whiteheada I | zachowane dokładne hipotezy LIE-11: K algebraicznie domknięte char. 0, g półprosta skończenie wymiarowa, M skończenie wymiarowy | jawny zakres dodatkowych założeń; bez ponownego dowodu |
| lie:cor:ce-h1-trivial | faktoryzacja przez iloraz i jej odwrotność, B¹=0 | trywialne działanie, rozpiętość nawiasów i projekcja |
| lie:cor:ce-h1-adjoint | centrum, warunek derywacji, znak kobrzegu −ad_m=ad_{−m}; dokładna identyfikacja obu podprzestrzeni | działanie dołączone, Der(g), ad(g), izomorfizm przestrzeni wektorowych |
| lie:prop:ce-h2, lie:eq:ce-two-cocycle, lie:eq:ce-two-coboundary | rozwinięcia d² i d¹, znaki, kocykle i kobrzegi; przy działaniu trywialnym tożsamość cykliczna | naprzemienna dwuliniowa omega, liniowe a, wszystkie argumenty w g |
| lie:prop:ce-naturality | przemienność z różniczkami, zachowanie kocykli i kobrzegów, dobre określenie na ilorazie, składanie i identyczność | typy C^n(u), H^n(u), moduły M,N,P, n całkowite |
| lie:cor:ce-vanishing | zanikanie ponad wymiarem, g=0, M=0, zerowy nawias i działanie | jawne założenia i zakresy stopni |

Powyższe uwzględnia R3/S3 przy pisaniu, bez niezależnego odbioru. Nie dodano przykładów ani pomostu CE–Ext; klasyfikacja rozszerzeń i drugi lemat Whiteheada pozostają w LIE-20.

## Kontrole

Odczytane 4/4 zależności zgodne z poprzednimi partiami: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994, AL-11 569958d13750da3a2c9b71d2fb2a898e44127988, TOP-03 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1. 442 wiersze z końcowym znakiem nowej linii, 5 sekcji, 9 dowodów, 17 unikalnych etykiet, 23/23 różnych celów ref/eqref i 1/1 kwalifikowanych atlasref źródłowo; środowiska zbilansowane. Właściwy resolver, importy i kompilacja pozostają do odbioru. Z poprzedniej partii zachowana kombinatoryczna kontrola 23932 grup znaków (n=1..12); nie zastępuje dowodu ani niezależnego audytu.

Następnie pełny audyt naprawczy 5 sekcji i 9 dowodów wraz z jednostkami poza środowiskami; oddzielnie R3/S3 każdej jednostki. Potem dwa czyste odczyty i sceptyczny odbiór zgodnie z AGENTS.md. Brak P2, CI/PDF, DK-01, E3/DG-01 i aktywacji; rejestry formalne bez zmian. Integrację 18 rozliczyć przed aktywacją 19.
