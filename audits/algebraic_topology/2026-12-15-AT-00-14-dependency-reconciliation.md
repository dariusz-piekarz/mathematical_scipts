# AT-00–14 — rozliczenie zależności, 15.12.2026

Kontynuacja [uzgodnienia rejestrów 02](2026-12-14-AT-global-registry-reconciliation-02.md). Odczyt bezpośrednio z ITER6, porównanie wskazanych blobów przez GitHub; brak checkoutu wykonawczego. Nie powtarzano matematyki, E3/DG-01, resolvera ani kompilacji.

## AT-13: trzy zmienione bloby
- AT-07 aa06b17f46414564f46c62af082f776de4fc95c6 → 219564f485aa8370427054f4be40b0207358a199: jedyna delta to gathered i podział wiersza w ciągu homotopii; zachowane odwzorowania i indeksy. Jawne cele lem:fib-wiazka-serre-v4, thm:fib-les-v4.
- AT-11 4c4a830b2bc41709e603cf265f570d8fad03b64f → 86ce39eb155ae126f3da4c4a03d806e0618a2f0a: sześć zmian terminologii iloczynu tensorowego oraz podział display ciągu krótkiego dokładnego; bez zmiany typów i strzałek. Jawne cele prz:formy-przeciecia-cp2-s2, prop:w1-orientacja-16, def:system-lokalny-16, thm:euler-thom-16, thm:clutching-16, thm:poincare-hopf-16.
- AT-12 66fc5774640b0e98dd7d554b8dc5bb312d1ca092 → 95730bb12bdb14b252d32964bdc4dbc3aa5f0923: wydzielenie display homomorfizmu łączącego, dwie korekty terminologii iloczynu tensorowego. Jawne cele thm:gysin-v5, lem:serre-cell-hurewicz-v6, thm:thom-v5.
Pełne porównanie linii każdej z trzech par: wyłącznie powyższe delty. Brak zmian matematycznych w tych zależnościach. Razem z ośmioma zgodnymi zależnościami z raportu 02: 11/11 zapisanych zależności rozliczonych w zakresie delty. Nie jest to nowy audyt dowodów.

## AT-14: mapa jawnych celów
Źródło 29dafc67bd825c449fc2b59ee54174ce25254379, 24 różne cele w odsyłaczach ref/atlasref. Odczytano etykiety w źródłach:
- AT-06 39c91f05c6c841b0e85e7709ea35c574ad8b629c: thm:przyblizenie-komorkowe, lem:zwartosc-cw-pi, thm:whitehead, thm:hurewicz-wzgledny, lem:hep-cw.
- AT-07 219564f485aa8370427054f4be40b0207358a199: thm:hopf-v4, lem:fib-zwarto-otwarta.
- AT-08 b804bb787655339604ffc691a851e3fb10d7ae54: thm:at-kunneth-cohom-field, thm:ez-v4.
- AT-11 86ce39eb155ae126f3da4c4a03d806e0618a2f0a: prz:formy-przeciecia-cp2-s2, thm:euler-zeros-16.
- AT-13 baa937f791cd4c54ee310d1b652bb2758e280c6f: thm:rep-coho-v6.
- AT-14: lem:hofib-K-v7, thm:postnikow-istence-v7, thm:postnikov-k-v7, thm:whitehead-square-v7, thm:whitehead-product-v7, thm:s2-k-v7, thm:postnikov-lift-v7, lem:cup-i-v7, eq:steenrod-total-power-revision, eq:adem-master-revision.
- KAT-33 68f0c4ec35ce6c337f75640407dad74159e84166: cat:lem:ez-degeneracy, cat:thm:realization-sing-adjunction.
24/24 celów odnalezionych, zero braków w tej mapie. Nie jest to wykonawczy resolver ani pełna rewalidacja niejawnych zależności; brak historycznego przypięcia wszystkich celów do poprzedniego odbioru.

## AT-02: delta przykładu AT-07
Porównano całe środowisko prz:fib-klein-monodromia między a186c4026ff3b0f15a9a78bd763bab9709914a7c i 219564f485aa8370427054f4be40b0207358a199. Nowe doprecyzowania trywializacji (formuły na sklejanych końcach i odwrotność), ilorazu przez działanie Z, podnoszenia homotopii i punktów bazowych zachowują konstrukcję. Monodromia rho(u)=sprzężenie u nadal działa przez -1; naturalność abelianizacji daje to samo działanie na H1. Przy konkatenacji od lewej do prawej brzeg kwadratu ma słowo b a b a^{-1}; stąd a b a^{-1}=b^{-1}. Zachowano rozszczepienie przez przekrój, postać normalną i prezentację, dopisano prawo mnożenia oraz jawny wynik Z ⊕ Z/2. Celowana delta zgodna; nie powtarzano historycznego przykładu poza tym zakresem.

## Stan formalizacji
W czterech rejestrach na odczytanym ITER6 AT-00–14 ma M verified 15/15, E3 15/15, M/E linked oraz CI/PDF pass 15/15 (statusy zapisane, nie nowe przyznanie). Aktualne oględziny 00–04, pozostałe dowody zależności 00–12 i semantyczne przypięcie pełnej mapy AT-14 pozostają otwarte. Nie zmieniano reviewed_blob, nie nadano globalnego PASS i nie aktualizowano czterech rejestrów bez kompletu dowodów. Zachować wcześniejsze odbiory; następny etap wyłącznie brakujące dowody techniczne i formalizacja atomowa.
