# AZ1-29 — audyt naprawczy, partia 1: sekcje 1–2

13.12.2026. Przydział czatu AZ I i gałąź az1-29-boundary-2026-12-13 bez zmian. Źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex; commit faf6e07e7c76e60e024acffe00df494a6e8c3664, blob 2fb75e74f82ab1b6af847001f8d7edf987a61449, poprzedni blob b598978c64c0d65cb7270f016bd6c7235da8f9d9. Odczyt AGENTS.md (763afaeca98643e8f8aed77158cfb218cd010b2c), wymaganych standardów i planów, inwentaryzacji i rejestrów na gałęzi. Zakres wiersze 1–793, 10 numerowanych jednostek, 9 dowodów i tekst ciągły. Sekcje 3–5 zachowano bajtowo.

## R3/S3 i szczegółowość — odczyt naprawczy

| Jednostka | R3 | S3 | Kontrola dowodu i naprawy |
|---|---|---|---|
| az1:lem:holomorphic-gluing-diameter | bez defektu | naprawiono | Jawna domkniętość, niezdegenerowanie i orientacja S; sprawdzono przesunięcie, zwartość, jednostajną ciągłość, znoszenie całek i Morerę. |
| az1:thm:schwarz-reflection | bez defektu | bez defektu po doprecyzowaniu kontekstu sekcji | Sklejanie na zbiorach względnie domkniętych, iloraz różnicowy po sprzężeniu, jednoznaczność. |
| az1:cor:schwarz-reflection-affine-lines | naprawiono uzasadnienie | bez defektu | Jawna przynależność argumentu odbicia do U_+, sprawdzone czynniki alfa² i beta², normalizacja i jednoznaczność. |
| az1:def:jordan-domain | bez defektu | naprawiono kontekst gamma w tekście | Warunek ciągłości i różnowartościowości, istnienie i jednoznaczność ograniczonej składowej zależne od przytoczonego twierdzenia. |
| az1:lem:jordan-closed-disk-model | naprawiono uzasadnienie | naprawiono | Homotopia z ustalonym punktem bazowym, spójność drogowa, obrazy składowych, ograniczoność i brzeg. |
| az1:lem:disk-outside-boundary-cap | bez defektu | bez defektu | Oba znaki kąta, obrót i odcinek radialny, przypadek z=0. |
| az1:lem:small-boundary-arcs | naprawiono uzasadnienie | naprawiono | Jawne miary, współrzędne i pochodne, borelowskość i mierzalność L, usunięcie nieużywanego I_r, brak kolizji b; sprawdzono całkę pola, wybór promieni, parametryzację jednego łuku i oszacowanie średnicy. |
| az1:thm:jordan-continuous-extension | naprawiono uzasadnienie | naprawiono | Typ h, zakres eta, składowe obrazów czapek, jawna granica przez odwrotność, średnice domknięć, ciągłość wzdłuż brzegu i surjekcja. |
| az1:lem:jordan-boundary-fibers | naprawiono uzasadnienie | naprawiono | Typ h, jawne przecięcie M i jego zwartość/niepustość, sprawdzono spójność i obie inkluzje włókna. |
| az1:thm:caratheodory-jordan | naprawiono uzasadnienie | naprawiono | Jawny homeomorfizm okręgu bez punktu z R, obraz średnicy pod Cayleyem, odbicie i zasada tożsamości, kontrakt Riemanna z ustalonym punktem i odwróceniem mapy. |

25 lokalnych zamian tekstu (obejmują też komentarz zakresu, bibliografię i oznaczenia wspólne); nie dodawano jednostek ani przykładów. Odczyt ujawnił braki szczegółowości/kompletności uzasadnień i notacji, nie kontrprzykład do twierdzeń. Naprawiono je w źródle. R3/S3 w tabeli opisują wynik diagnostyki i wykonane naprawy, nie czysty odczyt po zmianie; formalne PASS DK-01 i stabilizacja pozostają otwarte. Wspólny zapis B(a,r)=D(a,r) pozostawiono dla zgodności z sekcjami 3–5; ujednolicenie z notacją biblioteki rozważyć przy ich audycie, bez mechanicznego naruszania lokalnych symboli.

## Odsyłacze i zależności
Wszystkie 10 wystąpień atlasref do 7 różnych celów odczytano w rzeczywistych źródłach:
- AZ1-06 eab47f367439aabfbadbf3b7351e2b7886b2ed31: az1:thm:cauchy-goursat-triangle.
- AZ1-08 364977f823fb630b0b4527625b960e003c1d8ba8: az1:thm:morera.
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559: az1:thm:identity-principle (właściciel: zasada identyczności).
- AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271: az1:thm:riemann-mapping.
- AM2-30 2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb: ma2:thm:multiple-change, ma2:eq:multiple-polar, ma2:thm:multiple-tonelli.
Kontrakty zgodne z użyciem w sekcjach 1–2; odczyt API, nie produkcyjny resolver. Zewnętrzny wynik Jordana–Schoenfliesa: potwierdzono bibliografię Cairnsa (1951), 860–867 i DOI 10.1090/S0002-9939-1951-0046635-9, https://www.jstor.org/stable/i335854. Nie odtwarzano dowodu Cairnsa. Pełna kwerenda semantyczna właściciela wyniku pozostaje otwarta. Statycznie zgodne środowiska, unikatowe etykiety, lokalne cele ref istnieją. CI/PDF nie uruchomiono.

## Punkt wznowienia
Audyt naprawczy: 10/44 jednostek, 9/35 dowodów; 2/5 sekcji. Następnie sekcja 3 partia 1 (przekroje, granice radialne, małe przeciwobrazy i rozcinanie, wczesne definicje łańcuchów); potem dalsze partie sekcji 3, sekcje 4–5 i dwa czyste odczyty oraz sceptyczny odbiór. Bez aktywacji, zmian ITER6, wcześniejszych odbiorów AZ1-01–28 ani awansowania formalnych rejestrów.
