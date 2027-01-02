# LIE-16 — pierwszy odczyt stabilizacyjny i lokalne doprecyzowania (09.12.2026)

Odczyt na 1462d4c71688de5937ea314971a1a32062134676, źródło e4befd1029e980fda8e9ebdaf2c4c0afa1e43ee0. Wszystkie dziewięć bezpośrednich zależności zgodne z blobami w raporcie naprawczym; skrypt DIM-01/02 nadal 057e6c737afe0a63f24ba63f3c7808dedcba0192. Nie powtarzano historycznych obliczeń.

| Jednostka (wiersze) | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| 5–11, kontekst | PASS | poprawka | Porównanie całkowitych wartości wag musi być jawne przed pierwszą nierównością; związano lambda przy charakterze. |
| 15–21 | PASS | PASS | Baza formalna daje jedyne rozszerzenie R-liniowe, argumenty i wynik określone. |
| 22–26 | PASS | PASS | Jedynka, mnożenie przez dwuliniowość i skończona suma wykładnicza, poprawne użycie augmentacji. |
| 28–40 | PASS | PASS | Mu, nu w P, rho należy do P, oba alternanty w R[P]. |
| 41–52 | PASS | PASS | Izometria i inwersja W zachowują znak; wstawienie rho i mianownika legalne. |
| 54–67 | PASS | PASS | Ścisła dominacja, N>0 z niezerowej algebry, całkowite k i konwencja potęgi zerowej. |
| 68–80 | PASS | PASS | Dodatniość na prostych korzeniach przenosi się na dodatnie; analityczne przedłużenie ilorazu ma niezerowy wyraz stały, więc rząd N; porównanie współczynników daje N!. |
| 84–94 | PASS | PASS | Wszystkie lambda w P_+, mianowniki dodatnie przez ścisłą dominację rho i parowanie z korzeniami. |
| 95–108 | PASS | PASS | Specjalizacja tożsamości przed dzieleniem; t niezerowe, granica mianownika po normalizacji niezerowa; parowania zgodne na wymiernej bazie, bez zanurzenia K w R. |
| 110–119 | PASS | PASS | Wielomian formalny i wartości dla m całkowitego odróżnione, stopień uwzględnia ściany i lambda=0. |
| 120–122 | PASS | PASS | m lambda dominująca; czynniki stałe 1 lub liniowe o dodatnim współczynniku wiodącym; wymierność. |
| 126–134, A1/A2 | PASS | PASS | Związane parametry, modele, czynniki i klasyfikacja modułów, rachunki historyczne zachowane. |
| 136–156, B2 | PASS | poprawka | Doprecyzowano lokalną h, kwadraty długości i zakres wzoru h_beta (każdy układ rzędu dwa, nie tylko B2). Dane i wynik bez zmian. |
| 158–181, G2 | PASS | poprawka | Doprecyzowano lokalną h i bazę; zastosowanie wzoru rank-two uzgodnione. Dane i wynik bez zmian. |
| 183 | PASS | PASS | Różne wagi najwyższe dają nieizomorficzne moduły o równym wymiarze. |

Lokalne zmiany w wierszach 7, 11, 138, 150, 160, commit 77f14935b6679b0fe4cb8fdeed0ee4082284eb6c, blob 9793ceb246e39d2fc84d3871cc2bfc6ab328acb6. Nie zmieniono żadnej tezy ani żadnego z czterech bloków proof, danych, tablic ani wartości wymiarów. Pierwszy odczyt czysty dla 11/12 jednostek teorii (4/4 dowodów) i 1/3 przykładów; zmieniony kontekst i B2/G2 pozostają do pierwszego czystego odczytu. R3/S3 12/15 jednostek bez koniecznych poprawek w tym odczycie, DK-01 otwarta. Zachować odczyty niezmienionych jednostek na zgodnych kontekstach, przy drugim odczycie sprawdzić stosowalność jawnych konwencji; nie powtarzać regresji. Bez dodatkowego CI, P2, manifestu i formalnych awansów. Następnie uzgodnienie M/E i inwentaryzacji z nowym blobem, pierwszy czysty odczyt zmienionego kontekstu i B2/G2, drugi odczyt pozostałej teorii i odrębny sceptyczny odbiór A1/A2.
