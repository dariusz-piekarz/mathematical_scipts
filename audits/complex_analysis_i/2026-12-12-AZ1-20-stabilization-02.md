# AZ1-20 — druga stabilizacja, pełny czysty odczyt

12.12.2026. Wejście a8d4764aa9b5b25b39e469165b1a76307eb772d5; źródło drafts/pl/complex_analysis_i/20-problem-dirichleta-na-dysku-i-polplaszczyznie.tex, blob f6d5020713482d22259fcfd315407d11f3017ddf, 1283 wiersze. Odrębny pełny odczyt wszystkich pięciu sekcji, 15 dowodów, definicji, konwencji i tekstu ciągłego. Pierwsza stabilizacja domknięta raportem targeted-stabilization-01; nie zastępuje niniejszego odczytu. Bez zmian źródła.

| Zakres wierszy | R3 | S3 | Kontrola merytoryczna |
|---|---|---|---|
| 1–58 | PASS | PASS | Cel, identyfikacja C z R², metryka, koła, miara probabilistyczna i jej dopełnienie, przestrzenie funkcji rzeczywistych/zespolonych, całka składowa. |
| 59–76 | PASS | PASS | P/S na D×T, mianowniki niezerowe, dodatniość P. |
| 78–144 | PASS | PASS | Rachunek Re S, oba oszacowania z nierówności trójkąta, iloraz funkcji holomorficznych, n=2 i normalizacja PDE-03, masa 1. |
| 146–158 | PASS | PASS | Zapis biegunowy, znak różnicy kątów, r=0, normalizacja HA-03. |
| 160–208 | PASS | PASS | Przeskalowanie koła, holomorficzne złożenie, ciągłe dane na brzegu, jednoznaczność z PDE-03, licznik i mianownik skalowane przez R². |
| 210–216 | PASS | PASS | Ograniczenie do domkniętego koła w U, ciągłość. |
| 221–256 | PASS | PASS | Klasy a.e., infimum osiąga istotne ograniczenie przez sumę wyjątków, m(T)=1, ciągłe dane mają normę równą maksimum dzięki dodatniej mierze otwartego łuku. |
| 257–288 | PASS | PASS | Dziedziny/przeciwdziedziny P i S, ograniczoność jąder dla ustalonego z, całkowalność i niezależność reprezentantów. |
| 290–370 | PASS | PASS | Iloraz różnicowy S: dokładna reszta 2ζh/[(ζ-z₀-h)(ζ-z₀)²], majoranta 2|h|/(1-q)³; ME-08, pochodna zespolona, harmoniczność, rzeczywiste dane, liniowość i oszacowanie. |
| 372–430 | PASS | PASS | Istotna granica lokalna, podział A i dopełnienia, ogon ≤4B(1-|z|²)/δ², przypadek B=0, dowolne podejście, ciągłość reprezentanta. |
| 432–435 | PASS | PASS | Brak kanonicznych wartości punktowych klas. |
| 437–499 | PASS | PASS | Ciągłość na całym domknięciu przez dwie części, jednoznaczność AZ1-19, maksimum różnicy osiągane na brzegu. |
| 501–561 | PASS | PASS | Re F₀=P g, Im F₀(0)=c, różnica o zerowej części rzeczywistej; CR i zerowa pochodna na obszarze, stała zerowa. |
| 563–565 | PASS | PASS | Przedłużenie jedynie Re F, nie całej funkcji. |
| 567–631 | PASS | PASS | Przeniesienie klasy do grupy addytywnej ze znormalizowaną miarą, współczynniki i splot HA-03, majoranta geometryczna na r≤q<1, r=0. |
| 636–650 | PASS | PASS | Górna półpłaszczyzna i domknięcie, λ₁, klasy L∞ i norma a.e.; bez założenia L¹. |
| 652–682 | PASS | PASS | Q dodatnie, HA-20 d=1, przesunięcie parzystego jądra, masa 1, całkowalność iloczynu i dobre określenie operatora. |
| 684–792 | PASS | PASS | Cayley i odwrotność, t=-cot(θ/2), pochodna dodatnia; ME-13 d=1, dyfeomorfizm C¹; zachowanie zbiorów zerowych, mierzalność i jednoznaczność klasy h, zgodność norm. Rachunek 1-|C(z)|² oraz |C(t)-C(z)|² i zamiana miary dają Q. |
| 794–851 | PASS | PASS | Harmoniczność złożenia, zwykłe i istotne supremum rozróżnione, ogon 4y/(πδ) i granica przy dowolnym podejściu, także M=0. |
| 853–915 | PASS | PASS | Ograniczone rozwiązanie, transfer różnicy do dysku; wyjątek ζ=1 zerowy, wewnętrzne koła i wspólna całkowalna majoranta M(1+q)/(1-q), DCT z ME-08, jednoznaczność. |
| 920–939 | PASS | PASS | Lokalna jednostajność, lokalne ograniczenie, puste zbiory zwarte, wielowskaźniki i operator rzędu 0. |
| 941–1007 | PASS | PASS | Ciągłość granicy, średnie na kołach wewnętrznych, kryterium AZ1-19. K₂s zwarty i zawarty w U (także U=C); pochodne istnieją, PDE-14 d=2, promienie 2s i s, majoranta (2m₀/s)^m₀; przypadek rzędu 0 i U pustego. |
| 1009–1113 | PASS | PASS | Względna zwartość, gradient 2M/s na K_s, odcinek dla |a-b|<s, M=0, Ascoli na niepustym K, wartości w R. Całkowity j, wyczerpanie także przy U=C i pustych K_j; diagonalizacja i zgodność granic, ten sam podciąg wszystkich pochodnych. |
| 1118–1152 | PASS | PASS | Harnack PDE-03 n=2 na kole promienia ρ<R, przejście ρ→R bez ciągłości na brzegu R, r=0, u(a)=0. |
| 1154–1180 | PASS | PASS | Ostrość obu stałych przez P(w,±ζ), normalizacja w zerze, translacja i skala, r=0. |
| 1182–1202 | PASS | PASS | Obszar spójny i niepusty, K niepusty zwarty, nieujemna harmoniczna, PDE-14, stała niezależna od u, maksimum/minimum. |
| 1204–1283 | PASS | PASS | Alternatywa na obszarze: różnice u_p-u_n≥0, K∪{a}, kryterium Cauchy'ego; w przypadku nieograniczonym v_n=u_n-u₁≥0, dolne oszacowanie minimum. Rozłączność i równoważność warunku ograniczenia w jednym punkcie. |

15/15 dowodów czystych, 27/27 grup jednostek R3 i S3 bez nowych defektów. Odczyt ostrości Harnacka obejmuje argumentację w tekście, nie wprowadzono nowych przykładów. Druga stabilizacja domknięta. Nie jest to sceptyczny odbiór ani formalny DG-01/E3.

## Zależności i technika
10/10 bezpośrednich blobów zgodnych z poprzednimi raportami (AZ1-02/04/19, PDE-03/14, HA-03/20, ME-08/13, AM2-19), 23/23 różnych celów kwalifikowanych, 28 wystąpień. Zgodność hipotez wykorzystanych wyników sprawdzono w odczycie; poprzednie porównanie 7/7 z ITER6 dotyczy commitu 79ea93d79ac4ffe6577a1f44cc522be4dc73f31d, nie ponawiano go w tej partii. Statyka 24 unikatowe etykiety, 16/16 lokalnych wystąpień z celem, 28 kwalifikowanych, zbilansowane środowiska. Bez checkoutu, wykonawczego resolvera, CLI, pełnego skanu archiwów, CI/PDF i aktywacji; nie zmieniono formalnych rejestrów. Następnie odrębny sceptyczny odbiór 2+1: próby obalenia, przypadki graniczne, ukryte hipotezy i logiczne zależności wszystkich 15 dowodów oraz tekstu ciągłego.
