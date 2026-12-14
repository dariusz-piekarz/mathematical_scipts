# RTPC-27 — druga stabilizacja teorii sekcji 1 (14.12.2026)

Przydział RTPC-DK01-27-2026-12-14, raport zakresu 456a2416bb14882b3ceaf31b67552544abd76bdf, domknięcie pierwszego odczytu 13ff795a8d74a75c847553ae3d9aa3ef100d73cf (blob raportu b673eb93550ab50621802f426f87d068b4cb4af8). Podstawa ITER6 e88e8bdebc27f8874cf0bb31b4bf6381b305ed5b; AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c. Pierwsza stabilizacja sekcji 1: blob raportu 5a78714ae93ab39f683cda4a5a30ac17329765d9. Aktualne źródło 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77. Sekcja 1, wiersze 1–385, znakowo identyczna z bezpośrednio pobranym blobem naprawy 05ace34316a33bf5efbd388cba5a8ae69d45fb5a. Zmiana centralna rozliczona wcześniej dotyczy wyłącznie sekcji 9. Drugi czysty odczyt teorii, bez powtarzania przykładów.

| Jednostka | R3 | S3 | Stabilizacja 2 |
|---|---|---|---|
| def:vector-measure15b | PASS | PASS | PASS |
| def:vector-variation15b | PASS | PASS | PASS |
| prop:variation-measure15b | PASS | PASS | PASS |
| rtpc:prop:variation-minimal | PASS | PASS | PASS |
| rtpc:lem:vector-variation-ac | PASS | PASS | PASS |
| thm:bochner-measure15b | PASS | PASS | PASS |

Definicje: sigma-algebra i Banach zapewniają dziedziny wszystkich wartości i norm; przeliczalna addytywność jest normowa, a warunek m(pusty)=0 umożliwia przejście do skończonych rodzin przez dopisanie pustych zbiorów. Definicja wariacji dopuszcza puste komórki i rozszerzony zakres wartości, nie wymaga ograniczoności m ani dodatkowej miary.

Addytywność wariacji: dla skończonej liczby rozłącznych zbiorów osobno rozpatrzono nieskończoną wariację pojedynczego składnika i skończone wartości przybliżane z błędem epsilon/N. Dołączenie reszty daje rzeczywisty skończony podział A. Przejście do supremum i do granicy sum nieujemnych nie wymaga skończoności sumy. W drugą stronę przecięcia komórek dowolnego skończonego podziału z rozłącznymi A_n pokrywają komórki i dają podziały A_n. Normowa addytywność, ciągłość normy, nierówność trójkąta i zmiana kolejności nieujemnych sum uzasadniają górne oszacowanie. Zbiór pusty rozliczony bez odwołania do addytywności wariacji przed jej dowiedzeniem.

Minimalność: jednoelementowy podział daje dominację, a każda dodatnia miara dominująca ogranicza sumy po podziałach przez swoją skończoną addytywność także przy wartości nieskończonej. Ciągłość L pozwala przenieść normową zbieżność sum częściowych do Y; liniowość daje ich poprawną postać. Dodatnia norma operatora zapewnia dobrze określoną nierówność z rozszerzoną wariacją, zaś L=0 rozliczony osobno bez wyrażenia 0 razy nieskończoność.

Bezwzględna ciągłość: każdy mierzalny podzbiór zbioru zerowego jest zerowy, więc wszystkie komórki podziału mają zerowy obraz. Nie potrzeba zupełności ani skończoności miary odniesienia; nie pomylono bezwzględnej ciągłości w sensie zbiorów zerowych z jednostajną kontrolą małych zbiorów.

Bochner: założenia zgodne z definicją i kryterium RTPC-22; mnożenie przez funkcję charakterystyczną zachowuje silną mierzalność i całkowalność. Skończona addytywność oraz malejący ogon rozłącznej rodziny dają normową addytywność przez zbieżność zmajoryzowaną. Ogólne górne oszacowanie wariacji wynika z nierówności normy całki. Dla funkcji prostej podział z dopełnieniem i przecięciami z A daje dokładną równość, także dla wartości zerowej i A pustego. Aproksymacja w L1 i liniowość całki zapewniają obustronne oszacowanie różnicy wariacji przez błąd aproksymacji; obie wariacje skończone, zatem odejmowanie dopuszczalne. Zbieżność całek norm wynika z odwrotnej nierówności trójkąta. Otrzymana równość daje skończoność i bezwzględną ciągłość. Ogólniejszy wynik RTPC-22 zgodny z lokalną wersją i przywołany bez przenoszenia nowych założeń.

7/7 jawnych celów odsyłaczy teorii: lokalne def:vector-measure15b, prop:variation-measure15b; RTPC-22 0fd7a8e40ecd2149f495e405b1580a33b9b29aff (def:bochner15b, rtpc:cor:bochner-arbitrary-variation, thm:bochner-criterion15b, def:bochner-simple-integral15b); ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b (thm:dct). Sformułowania zależności odczytane, bloby zgodne z pierwszą stabilizacją. Standardy, plan globalny, rejestry i inwentaryzacja mają niezmienione bloby. Nie nadawano statusów przykładom w tym odczycie, nie zmieniano źródła, nie uruchamiano CI/PDF ani resolvera wykonawczego. Formalne E3/DG-01 otwarte.

Pierwsza stabilizacja: 60/60 jednostek, 49/49 teorii, 39/39 dowodów, 11/11 przykładów. Druga stabilizacja: 6/49 teorii, 4/39 dowodów; sekcja 1: 6/6 teorii, 4/4 dowodów. Sceptyczny odbiór teorii i przykładów jeszcze otwarty.

**RTPC-27 — Następnie:** druga stabilizacja teorii sekcji 2 — liniowość, półnormy, mnożniki skalarne, zgodność z operatorami oraz addytywność całek Dunforda i Gelfanda. Trzy jednostki i trzy dowody. Bez ponawiania sekcji 1 ani rachunków przykładów.
