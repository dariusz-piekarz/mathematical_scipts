# AZ1-29 — pierwsza stabilizacja, partia 6: domknięcie sekcji 4 i sekcja 5

13.12.2026. Przydział AZ I. Przypięty commit dd4d909c5615ecb5836b297588f9e313ca6535d9, źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, blob 2be7591f85be5078dbb936622c251702f23345be. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, aktualny plan, zgodne bloby standardów i rejestrów z poprzednim odczytem.

## Domknięcie sekcji 4
Odrębny czysty odczyt zmienionego az1:thm:caratheodory-kernel-convergence i dowodu (wiersze 2500–2615). R3 PASS, S3 PASS. Istnienie właściwego jądra i identyfikacja K=f(D) są jawne, definicja d_n obowiązuje we wszystkich rozgałęzieniach dowodu. Obie implikacje dla trzech przypadków, wszystkie podciągi, ograniczone wartości pomijane, Schwarz, Weierstrass i normalizacja są poprawne. Trzy odsyłacze kwalifikowane i pięć lokalnych; bloby zależności zgodne z poprzednią partią. Sekcja 4: 7/7 jednostek, 5/5 dowodów pierwszej stabilizacji.

## Sekcja 5
Odczyt wierszy 2674–3405: 7 jednostek, 6 dowodów i tekst ciągły. Treść zgodna z zakresem po audycie naprawczym na c140f03b149b1fdcb6efd6309a63e7f7e2ead798 (z pominięciem końcowych białych znaków).

| Jednostka | R3 | S3 | Wynik |
|---|---|---|---|
| az1:def:jordan-polygon | PASS | PASS | Parametryzacja zgodna na końcach, iloraz przedziału, krzywa Jordana, składowa ograniczona, współliniowe boki. |
| az1:lem:polygon-local-sector | PASS | PASS | Dwa sektory i dodatnia odległość od pozostałych boków, wspólny brzeg obu składowych, niezależność kąta i przypadek półdysku. |
| az1:lem:polygon-half-plane-map | PASS | poprawiono | Jawnie wprowadzono wierzchołki przez definicję przed warunkiem na F(infty); poprawiono interpunkcję wzoru T. Dowód bijekcji Cayleya, przedłużenia i normalizacji poprawny. Czysty odczyt zmienionej jednostki otwarty. |
| az1:lem:sc-reflected-derivative | PASS | PASS | Rzeczywiste współczynniki, pierwszy niezerowy wyraz, dwa kąty o przeciwnych znakach dla k>=2, dodatniość pochodnej. |
| az1:lem:sc-corner-factorization | PASS | PASS | Gałąź potęgi na sektorze, ciągłość na brzegu i w wierzchołku, odbicie, niezerowa pochodna, zgodność logarytmów, faktoryzacja oraz przypadek boku. Wyłącznie poprawka wielkiej litery bez zmiany semantyki, nie resetuje odbioru. |
| az1:thm:schwarz-christoffel | PASS | poprawiono | Wprowadzono oznaczenia wierzchołków przed pierwszym użyciem w hipotezie. Dowód: porządek cykliczny, lokalna faktoryzacja i usunięcie osobliwości Q, odbicie, inwersja -1/z, ograniczoność i Liouville, suma wykładników -2, iloraz f'/G, całka z pochodnej. Czysty odczyt zmienionej jednostki otwarty. |
| az1:cor:sc-side-integrals | PASS | PASS | Fazy, całkowalność przy wierzchołkach z alpha>0, oszacowanie przy nieskończoności przez K/t², oba odcinki ostatniego boku, wspólna stała C. |

Cztery zamiany (dwa uściślenia S3, dwie korekty typograficzne) zapisano w 3cba0676c57af68fd979d4369bd88dc02adfc381, blob 81efe0826139ec9f8112a9b6bcc4b476bf02b4e8. Sekcje 1–4 identyczne bajtowo. Nie zmieniono żadnego argumentu dowodowego; dla dwóch zmienionych semantycznie jednostek pierwsza stabilizacja pozostaje otwarta. Pozostałe pięć jednostek sekcji 5 i cztery dowody mają czysty odczyt.

## Zależności i kontrola statyczna
Sekcja 5: 6 wystąpień atlasref do 5 celów w AZ1-09/10/25/28, odczyt wszystkich pięciu kontraktów, bloby zgodne z audytem naprawczym. 19 lokalnych ref przed zmianą, 21 po zmianie (dwa nowe odsyłacze do istniejącej definicji jordan-polygon). Cały nowy blob: 50/50 unikatowych etykiet, stos środowisk bez błędów, wszystkie lokalne ref/eqref mają cele. Odczyt ręczny API, bez checkoutu i produkcyjnego resolvera. Kwerenda archiwalna i właściciel Jordana–Schoenfliesa otwarte.

## Punkt wznowienia
Pierwsza stabilizacja 42/44 jednostek, 33/35 dowodów, 4/5 pełnych sekcji. Następnie czysty odczyt az1:lem:polygon-half-plane-map i az1:thm:schwarz-christoffel wraz z dowodami, potem druga stabilizacja od sekcji 1–2. Sceptyczny odbiór, formalne DK-01, E3/DG-01, CI/PDF, aktywacja i integracja otwarte. Bez zmian ITER6 i ponawiania AZ1-01–28.
