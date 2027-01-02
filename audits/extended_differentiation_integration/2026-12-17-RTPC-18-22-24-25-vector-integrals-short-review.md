# RTPC-18/22/24/25 — domknięcie delty relacji całek i pochodnych blokowych

Data: 2026-12-17. Właściciel: bieżący wątek RTPC, zakres określony w etapie 07 globalnego S i raporcie RTPC-21. Baza ITER6: `0f0f4e4a0bbaec7dc9daf1ddb16ce324faa8e72a`. Bez PR; zmiany atomowo, po sprawdzeniu blobów, bez nadpisywania równoległego refaktoru DG/TD. Poprzedni raport RTPC-21 pozostaje ważny w zakresie źródła `cf64a482ceadb4563db927eb0dbaedfe10a66cd9`.

## Bloby

| Rozdział | Przed | Po |
|---|---|---|
| RTPC-22 | `0fd7a8e40ecd2149f495e405b1580a33b9b29aff` | `9bc3b72fb5b94dffce8fc714903d682a3987b614` |
| RTPC-24 | `46d373f8d6d110f224173456cf8a666173ca177d` | `fdea30f2a18d0b41396a99baf4d2eb64b8e92fa2` |
| RTPC-25 | `88cbd3ebd86ad248036ba46e53c5c93a6ec53868` | `08414738f52a850b2edf4ca78fed99d9cd5b16d4` |
| RTPC-18 | `37b9ebbc44dd238251197da39f16e716646c870a` | `f5d619226eaf83139d5eae9de725d6500c5d79a3` |

Archiwum pochodzenia AM2-26: `f0446ae4b0901025ebc91249bacfc8370f704ae2`. Dwie odzyskane etykiety: `ma2:thm:vector-riemann-bochner` (RTPC-22, razem z zachowaną etykietą jednostki), `ma2:prop:vector-riemann-weak` (RTPC-25); wydzielona podstawa Dunforda `rtpc:prop:riemann-dunford` (RTPC-24). Wzdłuż tej delty zachowano wszystkie dotychczasowe etykiety; nie kopiowano ponownie starych przykładów. Liczby fizycznych etykiet na nowych blobach: RTPC-18 37, RTPC-22 26, RTPC-24 10, RTPC-25 17; 90/90 wewnętrznie unikatowych, w sprawdzonych pięciu rozdziałach 3 nowe etykiety mają każdy po jednym celu. Nie jest to zastępstwo pełnego resolvera.

## Przygotowanie i jeden audyt naprawczy

- RTPC-22: zachowano wcześniejszy przypadek ciągłości (również nieośrodkowe X) i kontrprzykład `chi_Q x_0`. Zamiast niepoprawnego ogólnego wnioskowania o silnej mierzalności ze zbieżności sum, użyto niezależnego założenia silnej mierzalności lub twierdzenia Pettisa przy ośrodkowości. Jawnie rozdzielono warunek Riemanna i wniosek dla ciągłej funkcji; przywrócono zastosowanie do archiwalnego przykładu z RTPC-21. Dowód zgodności wykorzystuje skalaryzację, skalarne twierdzenie AM2-28 i Hahn–Banacha.
- RTPC-24: lokalność Riemanna w zupełnej przestrzeni X, osobny przypadek singletonu; skalaryzacja i bezpośrednia kontrola normy różnicy funkcjonałów całkowych. Nie potrzeba mierzalności normy f, jedynie ograniczoności punktowej.
- RTPC-25: odzyskany wynik wzmocniono zgodnie z uzgodnionym planem: bez refleksywności X. Nie zastępujemy reprezentowalności dla wszystkich zbiorów mierzalnych reprezentacją na całym odcinku. Dla dowolnego mierzalnego A tworzymy sumę skończenie wielu domkniętych podprzedziałów B_n między przybliżeniami zwartym K_n i otwartym O_n zawężonym do odcinka; jawne przypadki zbioru pustego i singletonów. Zachodzi lambda_1(A △ B_n)<1/n. Oszacowanie RTPC-24 i domkniętość J_X(X) w X'' dają reprezentowalność. Do tego dowodu nie używamy twierdzenia o mierzalności silnej ani refleksywności.
- RTPC-18: dodano tylko odsyłacz i zwięzłe sformułowanie odwrotnego kryterium AM2-15; zdefiniowano pochodne przekrojowe niezależnie od różniczkowalności pełnej. Ciągłość różniczki globalnej przy ciągłości obu bloków wynika z normy maksimum. Nie powtarzano dowodu twierdzenia AM2-15.

## Jednorazowy odczyt E3/DG-01 i następnie S3/R3 w delcie (autorski, nie niezależny recenzent)

| Jednostka | DG-01: istotny krok | E3 | R3 | S3 |
|---|---|---|---|---|
| RTPC-22: `prop:riemann-bochner15b` (także etykieta AM2) | Ograniczoność Riemanna, norma silnie mierzalnej funkcji mierzalna z zupełności miary, całkowalność normy; zgodność przez funkcjonały, ośrodkowość i oddzielny dowód silnej mierzalności przy ciągłości; niezmieniony kontrprzykład i przypadek X=0 | istniejący kontrprzykład zachowany, bez powtórzenia rachunku | PASS | PASS |
| RTPC-22: zastosowanie do `ma2:ex:vector-integral-norm-failure` | Przeliczalny zbiór wyjątkowy; ośrodkowa przestrzeń, zerowa całka Bochnera z równości p.w. oraz równość z Riemannem | PASS, jedno zastosowanie, bez powtarzania odebranego rachunku RTPC-21 | PASS | PASS |
| RTPC-24: `rtpc:prop:riemann-dunford` | Skalarna całkowalność na przedziale; odcinki dodatniej długości przez lokalność, singleton z miary 0; różnica funkcyjna ograniczona przez M razy miara różnicy symetrycznej | n/d | PASS | PASS |
| RTPC-25: `ma2:prop:vector-riemann-weak` | Sumy odcinków reprezentowane, zwartość K_n, skończona rodzina domkniętych odcinków w O_n, symetryczna różnica, zbieżność w normie X'', domknięty J_X(X), iniektywność dla wzoru | n/d | PASS | PASS |
| RTPC-18: akapit przed `thm:implicit15` | Dokładne hipotezy AM2-15, typy D_x i D_y jako pochodne przekrojów, wspólne otoczenie, norma maksimum i ciągłość operatorowa wniosku C^1 | n/d | PASS | PASS |

DG-01: 5/5 zmienionych jednostek z argumentacją. E3: jedno nowe zastosowanie do wcześniej odebranego przykładu, PASS; nie dodano nowego samodzielnego przykładu ani nie powtarzano starych rachunków. R3: 5/5, S3: 5/5. Odczyt lokalny nie nadaje formalnego statusu całemu rozdziałowi; zachowujemy wcześniejsze odbiory dla ich faktycznego zakresu.

## Rozliczenie nowych zależności

- RTPC-21: `prop:riemann-seminorm15a`, `thm:riemann-functorial15a`, `rtpc:cor:lcs-riemann-local`, `ma2:ex:vector-integral-norm-failure` — `cf64a482ceadb4563db927eb0dbaedfe10a66cd9`.
- AM2-28: `ma2:thm:riemann-box-lebesgue` dla rzeczywistej funkcji Riemanna na prostokącie (w tym odcinku); zespolona przez części rzeczywistą i urojoną — `3a0c89487cef8963a2ab2fb60c91025ce3761465`.
- FA-06: `cor:dual-separates` — `4979dd42f42c84bc97491a79baff40933fc080a5`.
- ME-04: `thm:lebesgue-inner-regular`, `thm:lebesgue-outer-regular` (A o skończonej mierze) — `5909ede35bd1d0a5aede12c5c994003fd69d88a2`.
- AM2-15: `ma2:thm:continuous-block-partials` (skończony iloczyn rzeczywistych przestrzeni unormowanych, norma maksimum, pochodne istniejące na wspólnym otwartym otoczeniu i ciągłe w punkcie) — `50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac`. Odczytano sformułowanie i konstrukcję dowodu przez teleskopowanie po blokach. AM2-15 nie korzysta z RTPC-18, więc nowe odesłanie nie daje tego cyklu dowodu.
- RTPC-24 → RTPC-25: kierunek zależności dowodowej biegnie od nowego wyniku Pettisa do uprzednio udowodnionej podstawy Dunforda, nie odwrotnie.

## Technika i przekazanie

Lokalne zagnieżdżenie środowisk i zachowanie wszystkich etykiet PASS dla czterech źródeł. Na wyizolowanym drzewie dla każdego nowego bloba wykonano rzeczywisty `tools/check_math_standards.py` (4/4: 0 kandydatów, 0 nierozstrzygniętych); self-test PASS. To nie jest globalny przebieg. Nie przeprowadzano teraz pełnego resolvera ani PDF. Zachować historyczny odbiór i nie przypisywać dawnych artefaktów nowym źródłom. Przy odbiorze RTPC-18/21/22/24/25 stosować zakresowy CI/PDF + resolver wspólnie, bez dodatkowych kompilacji niezwiązanych skryptów. Aktualizacja formalnych czterech rejestrów dopiero na podstawie właściwych świadectw.

Materiał planowany w etapach 07 i następnym został dopisany: RTPC-21 (poprzedni commit) oraz RTPC-18/22/24/25. Globalny S pozostaje otwarty do wspólnego technicznego rozliczenia delty i końcowego sprawdzenia zależności, nie do ponownego przejścia całej matematyki.
