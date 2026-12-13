# AZ1-29 — druga stabilizacja, partia 1: sekcje 1–2

13.12.2026. Przydział AZ I, gałąź az1-29-boundary-2026-12-13. Odczytano źródło przypięte do d0aee565a4627dfed94f56f17ac3513e90321937, drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, blob 81efe0826139ec9f8112a9b6bcc4b476bf02b4e8, wiersze 1–793, 10 jednostek, 9 dowodów i tekst ciągły. Porównanie z pierwszym odczytem (783faab7f0503526c9b672e1592a8552fb264bbf) potwierdziło bajtową identyczność zakresu. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, aktualny plan, zgodne bloby standardów i rejestrów. Odrębny ponowny odczyt matematyczny; nie jest to niezależna recenzja ludzka.

| Jednostka | R3 | S3 | Wynik drugiego odczytu |
|---|---|---|---|
| az1:lem:holomorphic-gluing-diameter | PASS | PASS | Dodatni margines m, przesunięcia w obu półpłaszczyznach zachowują zawieranie w D, zwarty pas i jednostajna ciągłość. Podział trójkąta tylko gdy prosta przecina wnętrze, redukcja ewentualnych współliniowych wierzchołków, znoszenie całek na wewnętrznych odcinkach, Morera. |
| az1:thm:schwarz-reflection | PASS | PASS | Zgodność wzorów na I, względnie domknięte części D, sprzężony iloraz różnicowy z poprawnym mianownikiem, sklejanie, symetria i jednoznaczność na spójnym dysku. |
| az1:cor:schwarz-reflection-affine-lines | PASS | PASS | Normalizacja przez jednostkowe alfa i beta, przekształcenie górnego półdysku, argument odbicia należy do U_+, czynniki alfa² i beta², jednoznaczność. |
| az1:def:jordan-domain | PASS | PASS | Typ parametryzacji, zwarta iniekcja, istnienie i jednoznaczność ograniczonej składowej na podstawie przytoczonego twierdzenia, brak założenia gładkości. |
| az1:lem:jordan-closed-disk-model | PASS* | PASS | Obrazy składowych przez homeomorfizm płaszczyzny, ograniczoność obrazu dysku i nieograniczoność drugiej składowej, brzeg i domknięcie, jawna homotopia z ustalonym punktem bazowym. |
| az1:lem:disk-outside-boundary-cap | PASS | PASS | Obrót do xi=1, wybór argumentu i monotoniczność cosinusa na odpowiednich półprzedziałach, promień do zera, przypadek z=0. |
| az1:lem:small-boundary-arcs | PASS | PASS | Rzeczywisty jakobian |f'|², skończona całka pola, mierzalność b i L, Cauchy–Schwarz także przy nieskończonej prawej stronie, Tonelli i biegunowe, rozbieżność całki dr/r wymusza małe wartości L, rekurencja, pojedynczy łuk i oszacowanie średnicy. |
| az1:thm:jordan-continuous-extension | PASS | PASS | Jednostajna ciągłość h i h^-1, punkty z_n uciekają ze zwartych dysków przez homeomorfizm, s_n dodatnie i maleją do zera w sensie granicy, spójność zewnętrznej części, składowe dopełnienia, zstępujące zwarte K_n i pojedynczy punkt graniczny, wykluczenie wnętrza, ciągłość również przy zbieżności punktów brzegu, surjekcja i jednoznaczność. |
| az1:lem:jordan-boundary-fibers | PASS | PASS | Niepuste wypukłe A_n, obrazy przez g^-1, zstępujące zwarte spójne domknięcia; spójność przecięcia przez rozłączne otoczenia i własność skończonych przecięć; obie inkluzje włókna. |
| az1:thm:caratheodory-jordan | PASS | PASS | Niejednopunktowe włókno zawiera otwarty łuk, rzeczywiste wartości i odwrotność odwzorowania Cayleya, wybór odcinka, odbicie i zasada tożsamości przeczą wartości brzegowej we wnętrzu; zwarta bijekcja, ogólny przypadek przez Riemanna i złożenie. |

* Lokalny PASS przy jawnie przyjętym zewnętrznym twierdzeniu Jordana–Schoenfliesa; kwerenda właściciela i archiwów nadal otwarta. Bez nowych defektów i bez zmian źródła.

## Zależności i kontrola statyczna
10 wystąpień atlasref do 7 celów, bloby zgodne z pierwszym odczytem: AZ1-06 eab47f367439aabfbadbf3b7351e2b7886b2ed31 (cauchy-goursat-triangle); AZ1-08 364977f823fb630b0b4527625b960e003c1d8ba8 (morera); AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559 (identity-principle); AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271 (riemann-mapping); AM2-30 2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb (multiple-change, multiple-polar, multiple-tonelli). Zastosowania zgodne z kontraktami z pierwszego odczytu. 11 lokalnych ref do 7 celów. Cały rozdział: 50 unikatowych etykiet, stos środowisk bez błędów, wszystkie lokalne ref/eqref mają cele. Odczyt ręczny API, bez checkoutu i produkcyjnego resolvera. CI/PDF nie uruchamiano.

## Punkt wznowienia
Pierwsza stabilizacja 44/44 jednostek, 35/35 dowodów, 5/5 sekcji (raport partii 7, commit 86f4cc3cee2ab3c49f454da0542f0f2d06b31c97). Druga stabilizacja 10/44 jednostek, 9/35 dowodów, 2/5 pełnych sekcji. Następnie druga stabilizacja sekcji 3, część 1 (od crosscut do prime-chain-equivalence włącznie, 9 jednostek, 6 dowodów). Sceptyczny odbiór, kwerenda archiwalna, formalne DK-01, E3/DG-01, CI/PDF, aktywacja i integracja otwarte. Bez zmian ITER6 i ponawiania AZ1-01–28.
