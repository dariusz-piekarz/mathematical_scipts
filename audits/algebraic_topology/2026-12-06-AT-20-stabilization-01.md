# AT-20 — pierwsza stabilizacja 1/2 (2026-12-06)

Źródło e2416a735a120ab66dfbed284515b6afbf9f0e0c, bez zmian względem części naprawczej 04. Odczytano AGENTS.md i aktualne standardy oraz rejestry. Odrębnego lokalnego planu AT nie ustalono.

## Pokrycie odczytu
- Cel i hipotezy: zakres rozmaitości, przepływ, indeks, warunek Morse'a--Smale'a, oznaczenia klas i lokalnych rozmaitości.
- lem:morse-energy-analytic-v11: reguła łańcuchowa, równanie energii, zstępujące domknięcia ogonów, niezmienniczość, stałość wartości f, izolowanie krytycznych, oba kierunki czasu.
- lem:morse-transit-v11: dodatnie minimum gradientu, mierzalność przeciwobrazu, oszacowanie na przedziałach skończonych, zbieżność monotoniczna.
- Rachunek torusa z metryką indukowaną: diagonalna metryka, gradient, znaki prędkości i granice, stabilne i niestabilne okręgi oraz równanie energii. Listing odczytany statycznie (RK4, kolejność kolorów, parametry, przypadek t=0); nie uruchomiono go.
- def:broken-morse-v11 i thm:morse-broken-compact-v11: regularne poziomy, lokalne sfery, skończony wybór podciągów, zbieżność przepływu, skończony i nieskończony czas przejścia, argument md dla różnych punktów o tej samej wartości, zachowanie końców, ograniczenia liczby odcinków.
- cor:morse-rigid-finite-v11 i topologia: przypadek pusty, regularny przekrój, czas przecięcia, powrót do lokalnych gałęzi (nie utożsamia się bez uzasadnienia topologii immersji i podprzestrzeni), zerowymiarowość i skończoność; kodowanie przez poziomice, injektywność, zwartość domknięcia w iloczynie i zgodność z topologią ilorazu.
- lem:morse-exponential-v11: hiperboliczność, ortonormalna baza, zbieżność całki macierzowej, dodatniość P i równanie Lapunowa, stałe, nierówność różniczkowa, porównanie odległości, zerowymiarowość, czas odwrotny.
- lem:morse-scalar-green: oba znaki parametru, zbieżność, różniczkowanie przez całki skończone, jednoznaczność i translacja.
- thm:morse-gluing-v11: hipotezy i lokalne przekroje, mieszane dane brzegowe z DG-18, zbieżność C^1, kontrakcja kątów, sfery S^0, gładkość dla skończonego T, wyczerpanie kołnierza i zbieżność fragmentów. Nie nadano niezależnego statusu dowodowi DG-18. Warunkowy krok analityczny jest poprawny przy jawnych hipotezach; nie użyto go jako dowodu jednostajnych odwrotności ani wyczerpania kołnierza.
- prz:morse-torus-gluing-explicit: cztery składowe, oba końce, wzory z arctan, znaki e,-d,d,e, wyznacznik -xy, zgodność brzegowa -1, zerowanie różniczek. Odczytano oba schematy; PDF nie sprawdzono.
- prop:morse-d2-analytic-v11: zgodność konwencji orientacji AT-18/DG-18, skończona suma iloczynów, wspólny znak i zerowanie każdego współczynnika. Bilans końcowy nie utożsamia zwartości z twierdzeniem o sklejaniu.

## Kontrole i ograniczenia
AT-18 dbf5851c1ae440ecbdf7dcd7fdd04e5f5df15328; DG-18 28c46447501f1bccb80d5ccf4b5eec34d47c92c5. Bez zmian wobec poprzedniego audytu. 6 sekcji, 8 dowodów, 12 etykiet, 26 wystąpień ref/eqref/atlasref — cele istnieją w źródłach AT-20/AT-18/DG-18; stos środowisk bez błędów. Brak zwrotnych odsyłaczy do AT-20 w AT-18 i DG-18. Zweryfikowano dane bibliograficzne i tytuły sekcji 2.5.1 i 3.2.1 w spisie treści Schwarz, Morse Homology; nie wykonano pełnego odczytu monografii. Wynik merytoryczny jest zależny od przywołanej konstrukcji geometrycznej DG-18; pełny audyt zależności pośrednich nie jest tutaj zakończony. Nie zmieniano źródeł matematycznych. CI, PDF i wykonanie listingu pozostają otwarte; brak checkoutu. E2, DG-01 w toku. Odczyt stabilizacyjny 1/2, bez koniecznej poprawki. Następnie odrębna druga pełna stabilizacja, potem sceptyczny odbiór.
