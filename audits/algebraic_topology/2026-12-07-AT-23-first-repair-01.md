# AT-23 — pierwszy audyt naprawczy, sekcje 1–3 (2026-12-07)

Zakres wyłączny tej sesji: AT-23, bez edycji AT-22, AT-24 ani innych skryptów. Stan wejściowy e6de29037aa7f1246d96590b5c80113829999c4a. Źródło chapters/pl/algebraic_topology/23-kohomologia-snopow-z-nosnikami-i-podstawy-dualnosci-verdiera.tex, przed 95b80c92f86eac68bd56c275e558904f7515cb4e, po e56a4ef8422023b6972fd653f7124d2109419efe. Odczyt AGENTS.md, standardów, planu globalnego, wpisów rejestrów i historycznego raportu AT-23/24 (application/docs/AUDYT_TOPOLOGIA_ALGEBRAICZNA_23_24_2026-11-20.md). Raport historyczny nie wystarcza do E3/DG-01. Zachowano granicę samodzielności twierdzeń głębokich.

## Poprawki
- Sekcja 2: puste pokrycie, definicje sekcji i morfizmu, dobrze określone odwzorowania na włóknach. Rozwinięto sklejanie funkcji, form, funkcji holomorficznych i rozwiązań operatora liniowego. Istniejący kontrprzykład dla kohomologii singularnej: dwa dopełnienia różnych punktów okręgu, oba ściągalne, identyczne ograniczenia dwóch różnych klas.
- Lemat lem:stalk-exact-v12: opis obrazu snopowego, lokalne podniesienia, oba kierunki dokładności, bez błędnego wniosku o surjektywności na sekcjach globalnych.
- Istniejący przykład snopu stałego i systemu lokalnego: odróżnienie presnopu, konstrukcja transportów z reprezentacji przez wybór dróg, zgodność ze składaniem, lokalna trywializacja i sklejanie rodzin. Wykorzystano AT-04 i AT-11 zamiast powtarzać konstrukcję nakrycia uniwersalnego.
- Sekcja 3: sprawdzono, że definicja j_! daje przestrzenie liniowe i snop; ograniczenia, sklejanie i oba przypadki włókien. W istniejącym przykładzie j_! kontra j_* obliczono obydwa końce przedziału, wnętrze i dopełnienie domknięcia. W prop:jbang-sections-v12 jawnie wykorzystano hausdorffowskość dla domkniętości zwartego nośnika i uzasadniono naturalność.
- Sekcja 1: pozostawiono rozdzielenie wyników udowodnionych i jawnie przyjętych.

## Zależności i kontrola
AT-04 2e080724ae143e5f8b4e33b263ef2477f37d8011 (thm:uniwersalne-nakrycie); AT-08 40218103c524744bd32c689e0683157b5c946efe (ch:kohomologia-singularna); AT-11 739627de81c28127018f6d79883524c405fc19b5 (def:system-lokalny-16); AT-22 3c55da6df36a944563cca8e8e77038bf7100930b (wprowadzenie); CAT-29 3d8de4c42ba711ae30bfb99d222ecbb0c37b849d (porównanie zakresów: ogólny formalizm pozostaje w CAT). Sprawdzono wskazane trzy cele nowych odsyłaczy i zachowanie wszystkich 22 etykiet oraz identyczną sekwencję środowisk. Sekcje od 4 do końca są bajtowo niezmienione w treści pobranej przez API. Brak nowych przykładów, twierdzeń i rysunków.
Uwaga koordynacyjna: zmiana bloba AT-23 dotyka zapisanych zależności m.in. AT-22 (tematyczny) i ALG-14; nie aktualizowano ich statusów ani dowodów bez odrębnej rewalidacji. Zmiany w sekcjach 1–3 wymagają sprawdzenia zakresu tych zależności przed ostatecznym globalnym odbiorem.

## Stan
Pierwszy audyt naprawczy pozostaje otwarty. E2 (lokalne uzupełnienia), DG-01 in_progress; brak czystej stabilizacji. Nie uruchomiono CI ani kompilacji, nie oglądano PDF. Następnie sekcje 4–6 (funktory pochodne sekcji, Mayer–Vietoris, twierdzenie Leraya, rezolucja de Rhama).
