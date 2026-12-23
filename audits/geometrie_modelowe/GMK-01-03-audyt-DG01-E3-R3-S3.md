# GMK: odbiór merytoryczny sekcji rozdziałów 01–03
Baza draft/geometrie-modelowe: cc3483eda67781a1253508494da384e587882b04. Data 22.12.2026.
Zakres obejmuje wszystkie jednostki, także przykłady w tekście ciągłym i treść matematyczną rysunków, w dwóch odczytach: DG-01/E3 oraz R3/S3 według DK-01. Przed nimi odczyt naprawczy, po zmianach pojedyncza niezależna rewalidacja delty. Nie ponawiano testów numerycznych niezmienionych danych. Statusy poniżej są merytoryczne, nie produkcyjnym zaliczeniem CI. Rozdziały dalsze pozostają otwarte.

| Sekcja | DG-01 | E3 | R3 | S3 | Pokrycie i naprawa |
|---|---|---|---|---|---|
| 1.1 | PASS | PASS | PASS | PASS | Historia, postulaty E1–E5 i ilustracja. Wyraźny zakres syntetyczny, różność prostych siecznej. |
| 1.2 | PASS | PASS | PASS | PASS | Incydencja i przecięcia, porządek ścisły całkowity bez krańców, półproste, D1–D3, środek także zdegenerowanego odcinka, półpłaszczyzny, kąty i oba dowody wierzchołkowe. |
| 1.3 | PASS | PASS | PASS | PASS | Parametryzacja, współliniowość i oba przykłady, odcinek, środek i podział 1:3, równanie niejawne i otwartość półpłaszczyzn, przecięcie, łuk i miara kąta, granice i addytywność, kontrprzykład 270°, przykład 42/138/360. Naprawiono kolejność definicji, typy, skalę i szczegóły rachunków. |
| 2.1 | PASS | PASS | PASS | PASS | S1/S2, prostopadłość, równoległość i sieczna, równoważność postulatów, suma kątów, bok–kąt, odległość i locus. Jawna inwolucja, jednoznaczność odbicia, kwantyfikacja i obie inkluzje. |
| 2.2 | PASS | PASS | PASS | PASS | J i kąt prosty, eliminacja, rzut/minimum, oba rodzaje symetrii, pas i przykład liczbowy z rysunkiem. Uzupełniono typy, znaki, współrzędny dowód odbicia, łuki i przypadki brzegowe. |
| 3.1 | PASS | PASS | PASS | PASS | BKB/KBK/BBB, ustawienie podstawy, symetralna, równoramienny/równoboczny, kąt zewnętrzny, SSA i przeciwprostokątna/przyprostokątna, cztery rysunki. Rozpisano konstrukcje i hipotezy. |
| 3.2 | PASS | PASS | PASS | PASS | Nierówność trójkąta i wszystkie przypadki równości, warunek istnienia w modelu współrzędnościowym, parametr długości łuku/IVT, granica i BBB, rysunek. |
| 3.3 | PASS | PASS | PASS | PASS | Dwusieczne i symediana, locus, I/O/H, odcinek środkowy i G, siedem rysunków. Dowód ogólnego przecięcia półprostej wewnętrznej, przechodniość równoległości, transfer prostopadłości, jednoznaczność centroidu. |
| 3.4 | PASS | PASS | PASS | PASS | Normalizacja izometryczna, BBB/BKB/KBK, SSA liczbowy, nierówność i oba kierunki równości, równania dwusiecznych i przykład znaków, G, podział przez dwusieczne. Jawna odwrotność i typowanie, rachunki oraz oba rysunki. |

Dowody odbioru na blobach końcowych: 
- GMK-01: f87d9b865c35d6fcb95b390adbfd8249e5e5f6d8 (1.1–1.3, czysty odbiór delty).
- GMK-02: 1ca5f80909da1533e742ffc8a2d6bcf5212ee2ca (2.1: wcześniejszy blob 31e6365f1fe782177e2e30cad57a54a5bde258b4; później zmieniono wyłącznie 2.2).
- GMK-03: ca41a015ebe5d9427e733d6379de153d059e300a (3.1: bf9847c456e9fe8de5c5a4920e465167b1443fbb, 3.2: b849a11cb5a685e3c7bbe2426b996cdba13ff26c, 3.3: c026c96f01ca3db2e2e80b23da21e30680ed97d7; później zmiany tylko w następnej sekcji, bez ponawiania poprzednich).
Następny zakres merytoryczny: GMK-04 §4.1.

## Odbiór techniczny lokalny
Pełny tom z poprawkami 01–03 złożono do ustalonego stanu odsyłaczy (trzeci przebieg wynikał z ostrzeżenia o zmianie etykiet w drugim). Końcowy log: brak błędów, ostrzeżeń LaTeX i overfull. 608 stron, 1460 wewnętrznych linków z rozpoznanymi celami, 0 błędnych, 461 zakładek. Przejrzano render spisu treści oraz wszystkich zmienionych stron 15–51, bez obciętych wzorów i bez nowych kolizji ilustracji. SHA-256 PDF: 879f4f2309015330a9baa8082094b7215b21491f59aeea227672c786610f4fcf. Nie uruchamiano produkcyjnego CI ani nie zmieniano rejestrów ITER6. 
