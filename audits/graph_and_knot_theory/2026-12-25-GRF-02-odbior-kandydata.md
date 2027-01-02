# GRF-02 — drzewa, lasy, mosty i cykle fundamentalne

Bazowy GW-02: blob `ae23508283ebbb2214c7e2bb64bddcf4824cc68d`. Zachowano statusy i historię dwóch zgodnych rejestrów (nie przenosimy automatycznie formalnego statusu na nowy blob).

Podział kandydata, przy niezmienionym aktywnym GW:

| Właściciel | Plik | Blob | Dowody | Przykłady | TikZ | Etykiety |
|---|---|---|---:|---:|---:|---:|
| GRF-02 | grf/02-drzewa-lasy-mosty-i-cykle-fundamentalne.tex | fbd07a84c33d195e339f89826252beaa495a0bbf | 20 | 8 | 6 | 17 |
| AGRF-03 | migration_parts/GW-02-AGRF-03-bst.tex | af006461bc3902efbc12e7f4a1c76bf3fecaf5a3 | 6 | 1 | 2 | 12 |
| AGRF-04 | migration_parts/GW-02-AGRF-04-red-black.tex | 07e439ab2d89fcce6a10f4ef8fe588bfbf1a93ff | 3 | 2 | 2 | 10 |
| Razem | | | 29 | 11 | 10 | 39 |

Fragmenty AGRF to dokładne zakresy GW-02 l. 613–1013 i 1014–1676, zachowane bajtowo, nie są jeszcze odebranymi samodzielnymi rozdziałami. Zachowano też 14 definicji, 15 twierdzeń, 9 stwierdzeń, 2 lematy, 3 wnioski. W jednym z 20 przeniesionych dowodów zmieniono wyłącznie zapis długiego wzoru różnicy symetrycznej z formy śródtekstowej na osobny wiersz; wszystkie pozostałe środowiska są identyczne.

## Audyt zmienionego zakresu (dwa odczyty)

Merytoryczna delta: rozdzielenie BST, rotacji i drzew czerwono-czarnych od abstrakcyjnych drzew. Przeniesione dowody nie zostały powtórnie recenzowane w całości; dokładny zachowany tekst i zgodny pierwotny blob są dowodem zachowania. W GRF-02 pozostają pełne dowody równoważnych charakteryzacji drzew, kodu Prüfera wraz ze wzorem Cayleya i przypadkiem n=2; odtwarzanie kodu jest już poprawnie wyprowadzone w obu kierunkach, nie dodawano powtórki. Zachowano dowód drzew rozpinających (także lasów), głębokości i własności drzewa BFS, kryterium mostu, przestrzeni cykli/parzystości, bazy cykli fundamentalnych i wzoru m−n+c. Dalsza część AGRF-02 rozwinie pseudokod, złożoność i przypadki skierowane/niespójne, bez ponownego dowodzenia dokładnie tej samej wersji.

Pierwszy odczyt DG-01/R3/S3: wszystkie definicje używane przez GRF-02 (drzewo, las, korzeń, głębokość, most, przekrój, przestrzeń krawędzi i cykli) pozostają w tej samej kolejności; żadna definicja BST nie jest w nich potrzebna. E3: wszystkie 8 przykładów GRF-02 zachowane; pozostałe 3 w nieaktywnych fragmentach AGRF. Jedna niezwiązana z teorią grafów zapowiedź struktur wyszukiwania zastąpiona informacją o osobnym tomie.

Drugi odczyt DG-01/R3/S3: sprawdzono przejścia po usunięciu sekcji wyszukiwania; algebraiczna treść wyświetlonej różnicy symetrycznej identyczna, a odwołanie do wcześniejszego wniosku zachowane. Podsumowanie poprawnie wskazuje interpretację homologii nad F_2 i dalszą kolejność grafów skierowanych, cykli Eulera i skojarzeń. Wspólne odsyłacze: zachować `ch:tg-drzewa`, `def:tg-tree-edge-cut` i `thm:tg-tree-bfs-distance`; w AGRF-04 zmigrować odniesienia do rotacji, usuwania BST oraz rozdziału GW-44, gdy powstaną AGRF-03/05. Nie nadawano odbioru AGRF-03/04.

## Odbiór techniczny kandydata
- Test `grf/test_grf02_split.py`: 29/29 dowodów, 11/11 przykładów, 10/10 TikZ, 39/39 etykiet rozliczonych i wszystkie siedem kotwic HTML przypisanych: 5 GRF-02, BST AGRF-03, czerwono-czarne AGRF-04. Lokalne odsyłacze tomów GRF-01/02 rozwiązane, brak duplikatów etykiet.
- Kontrole terminologiczne typu mapy i najwyższej wagi 0 naruszeń.
- Podgląd GRF-01–02: 31 stron, SHA-256 `d7638d83e159f52b53a1e922d95e82e8481700c00724337ad385c2565f07162e`; log bez przepełnień i błędów odsyłaczy/anchorów po przesunięciu wzoru. Spis treści i wszystkie nowe strony 20–31 przejrzane wizualnie.
- Stara biblioteka aktywna, skrypt nie jest jeszcze wydaniem produkcyjnym. Odbiór merytoryczny migracji i izolowany techniczny kandydata PASS.
