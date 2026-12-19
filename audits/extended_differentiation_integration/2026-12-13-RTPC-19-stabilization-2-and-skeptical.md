# RTPC-19 — odbiór delt, druga stabilizacja i sceptyczny odbiór (13.12.2026)

Baza 3368da0cdc4075ae329d54e97fa431645745eacb, źródło 9c878afbe70cc4627ebc060a180fc1e88970bf43, zgodne z własnym commitem pierwszej stabilizacji. Bez zmian źródła. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DG-01, E3, DK-01, terminologia, standard CI i plan globalny odczytane. Przydział według raportów section1–3 i stabilization-1.

Zgodność 10/10 blobów zależności z raportami: AM1-09 4b9c0d0e64d07e895df55dee35619bfa91183783, AM1-22 7144941f847ae2510419857f52b5ae1d08f55477, AM1-29 c690b2584807b5334879c991ad420415ebd14230, AM1-30 18657333469cfc952e6b459c653db0bad836dc40; AM2-10 4cf7afad74fe86e2e1f73027804d0535611920ad, AM2-16 8616b2a5f08b3069255c4002af7d06c8ef7041bf, AM2-19 c016a7c4af92e562c6342eb07da4f1d85dc66d78; FA-06 4979dd42f42c84bc97491a79baff40933fc080a5; RTPC-17 72208e8feab3dc4efc91b63307376c4ea37b93b6, RTPC-21 dafe32ff3c4c72efd46255533518a5ead7933b97. Nie ponawiano odbioru zależności. 14 etykiet, 23/23 wystąpienia odsyłaczy mają źródłowo potwierdzony cel, w tym kwalifikowane odsyłacze i lokalne cele w RTPC-17/21. To nie jest wynik produkcyjnego resolvera.

## Odbiór delt

Wszystkie 11 poprawek pierwszej stabilizacji odczytano na aktualnym źródle. Podział z punktami pośrednimi ma dodatnią skończoną liczbę części i jawny zakres indeksów; typ granicy i ciała w twierdzeniu o całkach ustalony. Przykład geometryczny: N>=0, mianownik dodatni, przypadek r=0 rozliczony osobno, oszacowanie po scałkowaniu zgodne. c00: jawny typ psi_j, poprawny podmiot niezupełności, skończone połączenie granic, ciągłość dotyczy f_N i f, nie całki. x^n: granica na [0,1) i w 1 jawna; nx^n: normalizacja n2^(-n), właściwy zakres podprzedziałów. Typy X,E,U poprzedzają definicję pochodnej Frécheta. Brak kolejnego defektu delty. Pierwsza stabilizacja 6/6, pierwszy odbiór przykładów 8/8.

## Druga stabilizacja i sceptyczna kontrola teorii

| Jednostka | R3 | S3 | Stabilizacja 2 | Sceptyczny odbiór |
|---|---|---|---|---|
| ma2:thm:vector-riemann-uniform | PASS | PASS | Riemann: jednoznaczność z dowolności epsilon, ograniczoność z wymiany jednego punktu, L>0, Cauchy I_n, zupełność, granica I i epsilon/3. | Nie zakłada się ciągłości f_n ani f; nie używa się całkowalności f przed jej dowodem; najpierw oszacowanie sum, potem całek. |
| ma2:cor:termwise-integral | PASS | PASS | Liniowość z sum Riemanna i ciągłości działań, S_N całkowalne, teza i błąd z poprzedniego twierdzenia. | Nie wymaga bezwzględnej zbieżności szeregu funkcji; a=b i zmiana orientacji poza twierdzeniem. |
| ma2:lem:vector-increment | PASS | PASS | Niezerowy przyrost pozwala użyć funkcjonału normującego; ciągłość na odcinku i różniczkowalność we wnętrzu; realifikacja E. | Przestrzeń zerowa i zerowy przyrost bez Hahna–Banacha; brak zupełności i ciągłości pochodnej nie przeszkadza; Lagrange wyłącznie skalarny. |
| ma2:thm:uniform-derivative | PASS | PASS | Jednostajny Cauchy pochodnych, punkt normalizacji, skończone D, punktowa granica z zupełności, jednostajność na J, ciągłość, epsilon/3 dla ilorazu. | x0 może być końcem I; h obu znaków; A_n może być początkowo nieskończone, oszacowanie tylko dla skończonych A_n; brak założenia ograniczoności samych pochodnych. Wariant lokalny nie obejmuje końców. |
| ma2:cor:termwise-derivative | PASS | PASS | S_N ciągłe i różniczkowalne; oba warunki zbieżności dla S_N, pochodna szeregu na wnętrzu. | Bez bezwzględnej zbieżności i bez ciągłości pochodnych, brak twierdzenia o pochodnych na końcach. |
| rtpc:thm:uniform-frechet-limit | PASS | PASS | U wypukły, krzywa na odcinku, norma operatorowa, Cauchy na ograniczonych J, punktowa granica z zupełności E, rozkład reszty. | X nie musi być zupełna ani skończenie wymiarowa; E zespolona traktowana nad R; A(x) ciągły liniowy z założenia, nie wymaga ciągłości A. Punkt x i x+h w U, supremum skończone dla dużych indeksów; epsilon/3 działa we wszystkich kierunkach. |

Wprowadzenia bez etykiet: definicja sum i całki Riemanna, ograniczoność, liniowość, orientacja, pochodna krzywej, lokalna zbieżność pochodnych oraz typ operatora Frécheta — R3/S3 PASS. Druga stabilizacja teorii 6/6, sceptyczna kontrola 6/6.

## Sceptyczny odbiór przykładów

Bez powtarzania udokumentowanych rachunków. Sprawdzono użyte hipotezy, przypadki brzegowe, interpretację i zgodność odsyłaczy.
- ma2:ex:termwise-geometric-integral — PASS: r=0 osobno, dla r>0 ciągłe wyrazy, jednostajna zbieżność, właściwy indeks reszty; Newton–Leibniz.
- rtpc:ex:riemann-pointwise-spike — PASS: n>=1, nośnik, t=0 i t>0, stała niezerowa całka wobec granicy zerowej.
- rtpc:ex:riemann-incomplete-range — PASS: c00, najwyżej jedna niezerowa współrzędna, jednostajny ogon, wszystkie całki f_N istnieją w c00, ciągłość f, funkcjonały współrzędnych wymuszają nieskończony nośnik hipotetycznej całki.
- ma2:ex:uniform-limit-cusp — PASS: regularność f_n, granica |x|, dwa jednostronne ilorazy, nieciągła granica pochodnych, rysunek i podpis zgodne z uprzednim odbiorem współrzędnych. Wzrokowy PDF nadal otwarty.
- ma2:ex:derivative-mismatch — PASS: dwa niezależne przykłady, w drugim również punktowa zbieżność pochodnych; x=0 nie dzielono przez zero.
- ma2:ex:derivative-anchor — PASS: brak zbieżności wartości w każdym punkcie i osobno nieograniczone I z poprawną normalizacją; wybór x=n wyklucza jednostajność globalną.
- tekst ciągły x^n — PASS: normalizacja we wnętrzu, zbieżność pochodnych na każdym zwartym podprzedziale, nieciągłość granicy na końcu.
- tekst ciągły nx^n — PASS: x0=1/2, zbieżność pochodnych lokalna, brak granicy w 1.

Pierwszy i sceptyczny odbiór przykładów 8/8. R3/S3 14/14 jednostek formalnych i przykładów tekstowych oraz wprowadzenia. Merytorycznie zakończony; formalne E3/DG-01, rejestry, CI/PDF i resolver pozostają otwarte. Nie uruchomiono dodatkowych pomiarów wydajności. Następnie odbiór techniczny i przekazanie do centralnej formalizacji, potem RTPC-20. Bez ponawiania matematyki RTPC-19.
