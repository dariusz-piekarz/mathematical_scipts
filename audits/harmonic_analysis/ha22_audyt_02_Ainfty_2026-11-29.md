# HA-22 — audyt 02: odwrotna nierówność Höldera i A-infty

Kandydat: drafts/pl/harmonic_analysis/22-wagi-muckenhoupta.tex.
Commit poprawek 6d932cb5986a94fa3ada7dfc96d492ae93886279, blob 42921ca9d3733bc9f1103266529fd311a4346cc8.

Zakres: lemat o małych podzbiorach, odwrotna nierówność Höldera, potęgowa kontrola podzbiorów, otwartość skali Ap oraz drugi dowód ograniczoności operatora maksymalnego.

- Uściślono dodatniość i skończoność średnich oraz konwencję brzegów kostek; rozpisano oszacowanie Höldera dla podzbioru, dodatniość i zakres stałej rho.
- Rozpisano zbieżność średnich po kostkach do wartości w punkcie Lebesgue'a, ze stałą porównania objętości kuli i kostki; uzasadniono mierzalność i przeniesienie zbiorów wyjątkowych na miarę ważoną.
- Uzupełniono istnienie i rozłączność maksymalnych kostek, dokładność rozkładów zbiorów poziomowych, oszacowanie średnich przez średnie rodziców, zagnieżdżenie kolejnych rozkładów i pełne rachunki sum, w tym przypadek pustej rodziny.
- Sprawdzono indukcję, wybór epsilon, sumowanie szeregu geometrycznego, stałe odwrotnej nierówności i przejście od kostek do kul z wykorzystaniem podwajania.
- Potęgowe oszacowanie podzbiorów: przypadek miary zero, całkowalność potęgi, wykładnik delta i wspólna stała.
- Otwartość Ap: sprawdzono przynależność wagi sprzężonej do A-infty, wybór q, lokalną całkowalność potęgi i rachunek charakterystyki. W drugim dowodzie ograniczoności maksymalnej uściślono dziedzinę sumy przestrzeni, oba typy operatora, sigma-skończoność i zastosowanie interpolacji.

Kontrola techniczna: 1500 wierszy, 23 etykiety zachowane w tej samej kolejności, zrównoważone środowiska. Blok audytu 02 po poprawkach ma 361 wierszy (wliczając końcowy pusty wiersz). Bloki wcześniejszy i późniejszy pozostały bez zmian. Kompilacji jeszcze nie przeprowadzono.

Następny etap: audyt dobrej lambda, funkcji ostrej, Feffermana–Steina i ważonego CZ; następnie kompilacja, kontrola wizualna, stabilizacja, audyt kontrolny.
