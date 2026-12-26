# AZ1-15 — pierwsza czysta stabilizacja teorii i przykładów

## Wznowienie i wejścia
Odczytano AGENTS.md gałęzi roboczej (618c1b2f9e100ef6d42383c81d6e18c3a866d656); ponownie pobrano dokumenty wskazane w §1 i porównano ich bloby z poprzednim odczytem (bez zmian). Plan lokalny b640c07055f61c84c11dbd6c5c791f798b3d227a. Przydział właściciela AZ I: wyłącznie szkic AZ1-15, raporty i plan lokalny. Aktualne rejestry centralne i kandydackie jeszcze bez AZ1-15; nie nadano statusów formalnych. Tryb odczytowy przez GitHub bez checkoutu i wykonawczego resolvera; pełny audyt archiwów nadal otwarty.

Źródło drafts/pl/complex_analysis_i/15-funkcje-meromorficzne.tex, blob 3069de24d94968db4b7f016c192c1badbea7f516, ostatnia zmiana beb5eee9b9274959711f0ed0f86491df1413fc95. Odczyt wierszy 1–1361 (wszystkie cztery sekcje, także tekst ciągły). Wynik: pierwsza czysta stabilizacja 1/2 teorii (18/18 jednostek, 12/12 dowodów), pierwszy czysty odczyt 1/1 przykładów (6/6). Bez zmian TeX.

## Pokrycie jednostkowe
R3 i S3 oceniono osobno. PASS poniżej oznacza lokalny odczyt na wskazanym blobie, nie formalne E3, DG-01 ani DK-01 całej Biblioteki.

| Zakres i jednostka | R3 | S3 | Kontrola dowodu, hipotez i kontekstu |
|---|---|---|---|
| 1–39, konwencje | PASS | PASS | Metryki określone, dziedziny i struktura O(U), obszar w ustalonej przestrzeni, gęstość i spójność sfery. |
| 40–63, az1:def:riemann-sphere-charts | PASS | PASS | Dwa otwarte zbiory pokrywają sferę, wartości inwersji w nieskończoności; para i odwzorowanie współrzędnych rozróżnione. |
| 65–92, az1:prop:riemann-sphere-transitions | PASS | PASS | Obie odwrotności na C, zmiany na C bez zera; holomorficzność 1/w, homeomorfizmy z metryki i izometrii inwersji. |
| 94–154, az1:def:sphere-holomorphic-map | PASS | PASS | Dla każdej dopuszczalnej pary obraz małego otwartego otoczenia w odpowiedniej dziedzinie mapy; złożenie zmian współrzędnych zachowuje holomorficzność; jawne reprezentacje dla czterech kombinacji punktu i wartości. |
| 156–165, az1:def:meromorphic-function | PASS | PASS | Obszar spójny i niepusty, stała ∞ wykluczona, stała 0 dopuszczona. |
| 167–208, az1:prop:sphere-identity | PASS | PASS | Zbiór zgodności domknięty przez ciągłość; na wspólnym kole w obrazie mapy punkt skupienia pozostaje punktem skupienia; zasada identyczności, otwartość i domkniętość wnętrza zbioru zgodności. |
| 210–358, az1:thm:meromorphic-characterizations i uwaga | PASS | PASS | P ustalone przed równoważnością; bieguny nieakumulujące się przez zasadę identyczności; q ma izolowane zero dodatniego rzędu. Przy implikacji odwrotnej h bez zer po zmniejszeniu promienia i jawna odwrotność mapy celu. Dla ilorazu b nieidentycznie zerowe na spójnym kole, wartości wspólnych zer przez granicę; rozbicie na licznik lokalnie zerowy, m≥n, m<n, ograniczenie v do wspólnego koła. Brak użycia globalnej reprezentacji. |
| 361–386, az1:ex:meromorphic-quotient-cancellation | PASS | PASS | Zgodny odsyłacz do wartości 1/2; dziedzina nakłuta, wartość przedłużenia, biegun prosty po podzieleniu przez z. Rachunek z raportu 01 zachowany. |
| 388–412, P_F,Z_F | PASS | PASS | Zera mają brak punktów skupienia tylko dla F≠0; zbiór biegunów zawsze. Skończoność przecięć ze zwartym K, jawna uwaga o funkcji zerowej. |
| 414–464, az1:thm:meromorphic-local-factorization | PASS | PASS | Przypadek regularny i biegunowy, czynnik bez zer; porównanie dwóch wykładników przez granicę ilorazu wyklucza oba ścisłe porządki, czynniki zgodne na wspólnym kole. |
| 466–481, az1:def:meromorphic-order | PASS | PASS | Rząd całkowity niezerowej funkcji, +∞ wyłącznie jako rozszerzona wartość rzędu zera; bez działań nieokreślonych. |
| 483–582, az1:thm:meromorphic-field i uwaga | PASS | PASS | A oraz A bez Z_G są otwarte, gęste i niepuste. Lokalne ilorazy z nieidentycznie zerowymi mianownikami, także u przy G≠0; zgodność na przecięciach przez gęstość; aksjomaty przez wspólną dziedzinę wszystkich operacji. Kontekst punktowej uwagi jawny; dzielenie przez funkcję zerową nie jest zdefiniowane. |
| 584–649, az1:thm:meromorphic-order-rules | PASS | PASS | Mnożenie/dzielenie niezerowych elementów ciała i czynników bez zer; suma po wyłączeniu mniejszej potęgi, także przy równych rzędach i całkowitym skróceniu. Konwencja rozszerzona obsługuje przypadki funkcji zerowych. |
| 651–713, az1:thm:meromorphic-derivative | PASS | PASS | Najpierw zwykła pochodna g na U bez biegunów, potem lokalne przedłużenia. Dla k≠0 nawias ma wartość kh(c)≠0, dla k=0 użyto h'. W c regularnym zgodność z g przez ciągłość, na przecięciach przez gęstość. Globalne F' nieidentycznie ∞; rząd pochodnej zerowej zgodny z konwencją. |
| 716–747, az1:ex:meromorphic-order-arithmetic | PASS | PASS | Dziedzina ilorazu, warunek |z|<1 wyklucza zera -1+z³, wartości przedłużeń i równe/różne rzędy. Rachunek niezmieniony. |
| 749–772, az1:ex:meromorphic-derivative-orders | PASS | PASS | Jawne U, H poza zerem i wartość w zerze, rozróżnienie dziedzin wzorów, przypadki k=0 i stałej. Rachunek niezmieniony. |
| 774–787, E_R,W_R | PASS | PASS | Skończony promień dodatni, zakres sekcji 3–4, obrazy przez inwersję, w tym punkt ∞. |
| 788–815, az1:def:singularity-at-infinity | PASS | PASS | f holomorficzna i skończona na E_R, g na kole nakłutym, lokalność względem zwiększenia promienia. |
| 817–938, az1:thm:infinity-singularity-characterization i uwaga | PASS | PASS | Zmiana indeksu Laurenta, rozdzielna zbieżność obu części, stały wyraz; granica f/z^m odpowiada w^m g. Przedłużenie w mapie i odwrotna implikacja przez ciągłość. Nieograniczone moduły biegunów wykluczają izolowaną osobliwość w podanym sensie. |
| 940–992, az1:thm:entire-infinity-classification | PASS | PASS | Ograniczoność na zewnątrz i na zwartym kole; Liouville. Taylor funkcji całkowitej jest Laurentem na E_R, więc stopień to dokładny rząd bieguna; funkcja zerowa bez przypisania stopnia. |
| 995–1022, az1:ex:infinity-singularity-types | PASS | PASS | Właściwe E_1, w z koła nakłutego, klasyfikacja przez reprezentacje i dwa ciągi wartości wykładniczej. Rachunek niezmieniony. |
| 1024–1050, az1:ex:meromorphic-unbounded-poles | PASS | PASS | Zera cosinusa, niezerowa pochodna, sin bez zera w c_k; k całkowity, bieguny uciekają do ∞, brak przedłużenia. Wcześniejszy rachunek i zgodne zależności. |
| 1054–1065, az1:def:rational-function | PASS | PASS | Wielomiany zespolone, Q≠0, przedłużenie z jawnej dziedziny; istnienie i jednoznaczność udowodnione bezpośrednio w następnym twierdzeniu. |
| 1067–1148, az1:thm:rational-extension-orders | PASS | PASS | P=0 osobno; odwrócone wielomiany mają niezerowe wyrazy stałe, małe koło bez zer; różnica stopni i lokalna faktoryzacja w ∞. Jednoznaczność przez gęsty zbiór. |
| 1150–1258, az1:thm:sphere-meromorphic-rational | PASS | PASS | Spójność i zwartość sfery, brak skupienia biegunów, skończoność. Q z pustym iloczynem, dokładne usunięcie biegunów przez rząd 0. Dla H całkowitej w mapie ∞ iloczyn holomorficzny pod skończoną potęgą w; wyklucza osobliwość istotną. Wniosek H=P wielomian i jednoznaczność. |
| 1260–1305, az1:cor:rational-order-balance | PASS | PASS | P,Q niezerowe, skończenie wiele zer z krotnościami, stałe bez zer; suma po skończonym nośniku rzędów, w ∞ różnica stopni o przeciwnym znaku. |
| 1307–1329, utożsamienie ciał | PASS | PASS | Jawne odwzorowanie ograniczenia, iniektywność przez gęstość, obraz podciałem ilorazów, definicja C(z) i przeniesienie działań. |
| 1331–1361, az1:ex:rational-order-balance | PASS | PASS | Dziedzina nieskróconego ilorazu, rzędy po skróceniu i w ∞, kontrola reprezentacji w zmiennej w i suma 0. Rachunek niezmieniony. |

## Zależności i technika
Porównano całe bloki wszystkich sześciu przykładów z blobem 5c044019f5c8e6e082d2ce3eae4dd53bbf3cafb0: identyczne tekstowo. Wykorzystano dowody rachunków z raportu repair-01. Nie ponawiano rachunków; sprawdzono uzasadnienia, język, hipotezy i zmienione wyniki lokalne w aktualnym źródle.

Zależności bez zmian względem repair-02:
- AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85 (3 różne cele)
- AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0 (1)
- AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2 (3)
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559 (4)
- AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c (1)
- AZ1-13 2e5dc384d3a35d1f71b9064425bf0fe3b8506d85 (2)
- AZ1-14 83e42709cd35b5bf7ae58f3d12383da12ad61dbe (7)

Statyka: 25 etykiet, 35/35 lokalnych wystąpień, 29 kwalifikowanych wystąpień, 21/21 różnych celów, brak kolizji z 7 plikami zależności i bezpośrednich kwalifikowanych odsyłaczy powrotnych w nich. Środowiska poprawnie zagnieżdżone, 0 zakazanych form terminologicznych. Nie jest to globalna kontrola cykli. CI bramki terminologicznej 48386765027 success dla beb5eee9b9274959711f0ed0f86491df1413fc95, zgodne źródło. Nie jest to kompilacja ani odbiór PDF.

Bez zmian TeX i ITER6, aktywacji, formalnych E3/DG-01, kompilacji, odbioru PDF i wykonawczego resolvera. Następnie druga czysta stabilizacja teorii i odrębny sceptyczny odbiór przykładów (bez ponawiania rachunków).
