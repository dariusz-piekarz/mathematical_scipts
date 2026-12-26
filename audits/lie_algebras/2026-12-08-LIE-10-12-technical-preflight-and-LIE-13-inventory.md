# LIE-10–12 — preflight techniczny i przygotowanie LIE-13 (08.12.2026)

Odczyt na 92ae35cefc8bf0387ce5dffbc1832884736db506, publikacja na cb040f6946b64a6525a00541024319fa2a3ed6b5. Poprzedni run 48169712361 FAIL na Validate manifests, Stale manifest: abstract_algebra_manifest.json. Aktualny manifest AA be758e73ac44e9020f763c419b8af1db92fa14cd. Przeliczono SHA-256 i długości UTF-8 pierwszych 8 wpisów (wektor abc poprawny). AA-01–04 zgodne, AA-05–08 niezgodne:

| Rozdział | Bajty manifestu | Bajty źródła | SHA-256 aktualnego źródła |
|---|---:|---:|---|
| AA-05 | 46838 | 48082 | cf2dfa4e841964d7079dd6361ddbcfce8d06671782e41fdb26a17e97ea730a25 |
| AA-06 | 32449 | 35012 | dd3964aa5bab87001e891578c834f2f9d552cf7e77c0e04171ed8f564cdaae02 |
| AA-07 | 91309 | 94975 | b392357b53ad5fb8a5f24f97e3d7734ac150a4ea25751fe8e9fef45ccaa9edaf |
| AA-08 | 29819 | 33076 | ae322718cea68a940e3ef63070bf4d94208aeab2ab3db8713ef1209f90c9dd09 |

To wystarczający dowód blokady; nie przeliczano dalszych wpisów AA ani wszystkich manifestów pozostałych tomów. Manifest DA e5813a9019ac7de31d06e0dbf905dfa923da7130 i LIE 9534bbc49c0dcd697ecbd2bded7a0deaae00833f; sama zgodność blobów manifestu nie stanowi ponownego wykonawczego sprawdzenia aktualności źródeł. Bloby 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f, 11 3a92b587b657eb784db0c6d2c47bf63244fa4994, 12 9bc75d67cb910f72920df49aa20a638275be8075 zgodne z odbiorami merytorycznymi. Nie zlecono kolejnego CI, nie ingerowano w AA/DA. Odbiór PDF, E3/DG-01 otwarte.

## LIE-13 — przegląd materiałowy

chapters/pl/lie_algebras/13-charaktery-formalne-reprezentacji.tex, blob 8929ead0ee2f498d02ca8ac68e80f9a40a2706e2; historyczny AA-68 na 5f86a2b51612ea1bd716f1edfa534ca0171bfd0c, blob 3189372249d8768dc9ea731fa3518d8e8cb35800. Porównanie całej treści po pierwszym wierszu: identyczna. 100 wierszy (wraz z końcowym pustym), 4 dowody, 1 przykład, 7 etykiet, 12 różnych celów ref (nie przeprowadzono jeszcze pełnego sprawdzenia resolvera). Odczyt 5/5 historycznych raportów ch68_iteration_01–05. Historyczne CH-01–04 obejmują iloczyny sl2, modele A2, A1×A1, eliminację przy remisach i ujemnych współczynnikach. Historyczny CI 45475570053 i oględziny 425–428 starego PDF zachować jako historię, nie jako aktualny odbiór.

| Zakres | Wstępny cel audytu naprawczego |
|---|---|
| Kontekst, pierścień grupowy i charakter | Stare wskazanie AA-67 zastąpić stabilnym odsyłaczem; doprecyzować identyfikację grupy Weyla, typy zmiennych i zakresy indeksów, skończony nośnik, izomorfizm wielomianów Laurenta. |
| Działania na charakterach | Jawne działanie na tensorze i przestrzeni sprzężonej, typy t,u,v,phi, rozkład na składowe, działanie W na pierścieniu i augmentacja; sprawdzić hipotezy cytowanych twierdzeń. |
| Trójkątność | Ustalenie P i zakresu mu, zgodność rozkładu ilorazu z 12 i krotności. |
| Baza niezmienników | Przestrzeń rzeczywista P tensor R, identyfikacja korzeni, funkcjonał wysokości; porządek liczb całkowitych, nie ciała K; dyskretność i zakończenie eliminacji, przypadek zera. |
| Charakter wyznacza moduł | Jawna wspólna algebra, kontekst i typ obu modułów, pełna redukowalność, także zero. |
| Przykład sl2 | Jawne nieujemne całkowite a,b,m,k, standardowa podalgebra toralna, formalna zmienna x, stabilny odsyłacz do modelu LIE-12; zachować istniejące rachunki i kontrolę przypadków brzegowych. |

Nie wykryto w przeglądzie sprzeczności głównej tezy; powyższe to zakres koniecznego odczytu naprawczego R3/S3, nie zaliczenie DK-01. TeX niezmieniony. Rejestry M/E 13 pozostają pending/E0; brak nowych statusów, CI i wykonawczego P2. Następnie audyt naprawczy 13, bez powtarzania odebranych rachunków, z weryfikacją istotnych zależności 10–12. Wrócić do wspólnego odbioru technicznego 10–12 po usunięciu blokady AA.
