# GW — zamrożenie bazy przed podziałem

Baza: ITER6 `1c8459b85d803f064977ab31d4d61dcc95d52330` (drzewo `bb78720900f4dfc78c9781993ea3a3a23e3df8aa`), po odbiorze PRMO. Zatwierdzony plan: [podział GW i luki wymiarowe](../2026-12-25-plan-podzialu-gw-i-luki-wymiarowe.md). Katalog i stary GW nadal aktywne. Tu utrwalamy stan wejść, nie nowy odbiór.

## Bilans rzeczywiście odczytanych źródeł

- 65/65 aktywnych jednostek (00–34, 37–66), 908 bloków dowodów, 381 przykładów/kontrprzykładów, 173 obrazy TikZ, 1642 etykiety, 1457 odsyłaczy źródłowych (1442 ref, 15 eqref), 439 sekcji według parsera Atlasu. Brak powtórzonych etykiet w GW.
- 65/65 zgodnych blobów DG-01 w globalnym rejestrze, 65/65 E3 w rejestrze przykładów; zachowujemy historię dowodów. Nie wynika z tego automatyczna akceptacja innego bloba.
- 70/70 rejestracji HTML w 29 jednostkach, wszystkie pliki obecne w drzewie, każda kotwica istnieje (etykieta lub dokładny wiersz środowiska). Rozliczenie według zasobu i kotwicy, nie tylko rozdziału. To kontrola źródłowa, nie test renderowania.
- 14 kwalifikowanych odsyłaczy przychodzących z dwóch aktywnych jednostek: DG-16 do GW-33 (przykłady chirurgii wzdłuż węzła), PRMO-40 ma 13 odsyłaczy do GW-04/05/06/38/39/40/46/47/48/49. Brak wykrytych użyć niekwalifikowanych etykiet GW z innych aktywnych książek. Po migracji sprawdzić dodatkowo historyczne aliasy i importy.
- [Pełny indeks](migration_baseline_2026_12_25/index.json) i siedem paczek JSON: dokładny blob każdego rozdziału, wszystkie sekcje z liniami, etykiety, odsyłacze, ilustracje, wpisy czterech rejestrów i przypisanie z zatwierdzonego planu. Liczba 173 w poprzednim planie dotyczy w aktualnej kwerendzie TikZ, nie wszystkich odsyłaczy źródłowych.

## Właściciele TD/DG i wolne identyfikatory

Aktualny katalog zawiera 20 aktywnych jednostek DG, brak samodzielnych TD3/TD4/DG3/DG4. Plan rozdzielenia DG w `docs/pl/plan_geometrii_i_topologii_rozniczkowej.md` oraz pakiet `sources/pl/dg_td_split_2026_12_16` wskazują konkretne nieaktywne pierwsze materiały. Etap 58 potwierdza izolowany odbiór DG4-13/15 i TD4-15–19, ale **nie aktywację**. Zachować GW-21–34/65–66, dopóki rzeczywisty właściciel zostanie przyjęty z zachowaniem etykiet; nie przenosić ich mechanicznie do nieaktywnych plików. Powiązanie GW-33 z aktywnym DG-16 wymaga szczególnej migracji kwalifikowanej. Gałąź draft/geometrie-modelowe (693540ff310120b7f88610456631c44d04755881) zawiera starszy katalog z 20 DG i 42 GW; nie jest nowszym właścicielem TD/DG. Lista 271 gałęzi z GitHuba nie wskazała odrębnej aktualnej gałęzi TD3/TD4/DG3/DG4. Gałąź review/rozdzialy-matematyka (b66fd91d9bc83e0ee3c8f1c14b43ac4222755dc0) nie udostępniła oczekiwanego katalogu; nie wnioskujemy z tego o kompletności roboczych prac Codex. Ponowne sprawdzenie przed zmianą właściciela.

GRF, AGRF, TGRF, DGR, TWZ nie występują w aktualnych mapach REPOSITORY_CATEGORIES i PREFIX_DOMAINS. Nowe identyfikatory planowane: graph_theory, graph_algorithms, topological_graph_theory, discrete_differential_geometry, knot_theory. Przypisanie nowych ID sprawdzić również w routingu CI, indeksie, preambułach, rejestrach i frontendzie. Stary GW zachowuje wszystkie aktywne ID do rozliczenia pełnej migracji. Stary kwalifikowany cel (GW-xx::etykieta) nie może przestać istnieć przed potwierdzeniem nowego właściciela i aliasu równoważnego matematycznie. Mechanizm `qualified_label_aliases` w konfiguracji i `reference_migration_approvals.json` przewiduje dokładną stary/nowy blob oraz importerów. Zmiany po uzgodnieniu nie mogą osłabiać bramek.

## Tryb realizacji

1. Budowa nieaktywnych kandydatów GRF po rozdziałach, z zachowaniem wszystkich starych dowodów, przykładów i rysunków. Nie kopiować kandydatów do aktywnego indeksu przed walidacją i ustaleniem jednoznacznego właściciela etykiet. Kontrolny PDF kandydatów co około pięć rozdziałów z jasną informacją o statusie.
2. GRF-01: GW-01 ma już 7 sekcji, automorfizmy, homomorfizmy, przechodniość wierzchołkową/krawędziową, algebraiczne operacje i iloczyny grafów, kryteria Havla–Hakimiego oraz Erdősa–Gallaia. Zachować te wyniki i dowody, uzupełnić rzeczywistą lukę: izomorfizmy multigrafów i grafy łukowo przechodnie, rozróżnienie symetrii. W GRF-21 nie powtarzać podstawowych wzorów iloczynów.
3. Dalsza realizacja według kolejności z planu. Nie usuwać ani nie nadpisywać treści GW/DG/TD z aktualnej biblioteki przy tworzeniu nowego kandydata.
