# DA — globalny audyt spójności, partia 22 (11.12.2026)

DA-owner. Migawka d73b8e9461a335d0a831dc8c2181000bed6e6b9e. Kontynuacja po domknięciu archiwów; bez zmian TeX i bez ponawiania E3/DG-01.

## Granice rejestru jako grafu

Z global_detail_audit.json wyodrębniono 735 rekordów rozdziałów, 19 DA. W projekcji top-level dependency_blobs (tylko ścieżki chapters/pl) od 19 DA osiągalnych jest 37 wierzchołków i 74 skierowane krawędzie. 18 zewnętrznych wierzchołków: AA 5, TG 2, KAT 4, ALG 3, MOD 4. Żaden z tych 18 rekordów nie ma top-level dependency_blobs; stąd brak kolejnego poziomu w tym konkretnym rejestrze nie oznacza braku zależności. Nie uznano tego grafu za pełny.

## Skan pierwszej warstwy

Pobrano wszystkie 18 aktualnych tekstów, usunięto komentarze i przeskanowano odsyłacze oraz słownik DA (algebra różniczkowa, Picard–Vessiot, Ritt–Raudenbusch, ciała/ideały/wielomiany różniczkowe, DA-nn, DCF0, Rosenfeld, Kolchin/Kołczyn). Brak trafień merytorycznych DA w tym słowniku; trafienia ALG-20 dotyczą Liego–Kolchina, nie algebry różniczkowej. Brak kwalifikowanego odsyłacza DA w tej warstwie. Nie oznacza to braku niekwalifikowanych aliasów lub zależności wyrażonych inaczej.

| Warstwa | Odczytane rozdziały |
|---|---|
| AA | 09, 11, 12, 18, 21 |
| TG | 01, 04 |
| KAT | 19–22 |
| ALG | 04, 19, 20 |
| MOD | 30, 32, 34, 35 |

Wybrane dalsze cele kwalifikowane: AA-12 → ALG-01, KAT-09; KAT-19 → AA-18; KAT-21 → DG-03; KAT-22 → AA-16, AA-18, TOP-03; AA-18 → ALG-04, KAT-14, LA-10; ALG-04 → AA-12/16/17/18/21/22/23/24, KAT-03/09, ALG-14; ALG-19 → ALG-04/09/13/14/15/16/17; ALG-20 → AA-03/17, ALG-12/16/17/19, LIE-01/02. W szczególności istnieje dwukierunkowa relacja odsyłaczy rozdziałowych AA-18 ↔ ALG-04; nie przesądza ona o cyklu dowodów. Konieczne rozróżnienie zastosowania twierdzenia, zapowiedzi i odsyłacza kontekstowego. Nie otwierano wcześniejszych odbiorów.

Następnie: rozpoznanie niekwalifikowanych etykiet i dalszych celów, analiza rzeczywistych zastosowań oraz cykli na poziomie wyników, nie tylko rozdziałów. Produkcyjny resolver, rejestry i CI/PDF na nowym DA-02 oraz pełna aplikacja otwarte. AP po DA.
