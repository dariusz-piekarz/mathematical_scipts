# GRF-14 — minory, separatory i struktura klas grafów

Kandydat `adebd344b32f8a299b0913856cc62b445a395da3`, podstawa: dokładny fragment GW-52 (GRF-14) `0ad9975a07b62affb80abc4b96ccbc0407a94721` oraz definicja modelu i lemat model–minor z GW-10, dokładne linie 106–175. Stare źródła i ich dowody odbioru zachowane.

Rozstrzygnięcie właściciela: definicja minora jest od GRF-13 w `def:grf-graph-minor`; ogólna definicja modelu i dowód `lem:tg-kuratowski-model-minor` mają jednego docelowego właściciela GRF-14, nie TGRF-05. W związku z tym gw_10_minor.html należy po integracji przenieść do GRF-14 z niezmienioną kotwicą. TGRF-05 zachowuje wszystkie wyniki planarne; przy jej budowie zastąpić dwa przeniesione ogólne bloki (definicję minora i definicję modelu z lematem) odsyłaczami do GRF-13/14. Historyczne fragmenty nadal nieaktywne i dokładne. Twierdzenie Robertsona–Seymoura jest jawnie traktowane jako wynik zewnętrzny; dowód skończoności rodziny przeszkód zachowany.

## Audyty nowej teorii

Nowy wynik przenoszenia zrównoważonych separatorów przez model minora, z dowodem i przykładem, oraz wyjaśnienie przechodniości relacji minorowej. Pierwszy odczyt M/DG-01: zbiór X składa się z gałęzi przecinających S; wybór po jednym punkcie z rozłącznych zbiorów daje iniekcję X→S. Zbiory rozgałęzienia nieprzecinające S pozostają spójne w G−S, a krawędź między sąsiadami minora ma świadka w G−S. Przeniesienie własności wzdłuż wszystkich ścieżek składowej H−X daje jedną składową G−S zawierającą wszystkie jej gałęzie.

Drugi odczyt M/DG-01: reprezentanci z rozłącznych gałęzi są różni, co zapewnia dobrze określoną funkcję wag; nieujemność wag jest konieczna w nierówności sum częściowych. Dla każdej składowej H−X wspólna składowa G−S zawiera wszystkie reprezentanty, więc zachodzi zadane oszacowanie ważone. Przypadki S pusty, H pusty lub X=V(H) spełniają warunek (brak składowych, jeżeli H−X pusty). R3: wszystkie hipotezy o grafach, modelu, S, α i wagach potrzebne i jawne; S3: dokładne zbiory i typy odwzorowań oraz zakresy obu sum. E3: przykład drogi P6 i minora P4, cztery wagi jednostkowe, S={3} i X={b}, składowe wag 1 i 2, zachowanie połowy sumy wag i rozmiaru separatora. Brak nowych całek.

## Odbiór techniczny kandydata

Test `grf/test_grf14_models.py`: stare dowody modelu i skończoności przeszkód zachowane, wszystkie pierwotne etykiety, nowy wynik z dowodem i przykładem. Wyliczono 2162 modele minorów w grafach o co najwyżej 4 wierzchołkach oraz 33 822 przypadki separatorów z wagami, sprawdzając zawieranie składowych i granicę sum wag, PASS. 280 etykiet GRF-01–14 bez kolizji, odsyłacze lokalne rozwiązane. Kontrole terminologiczne 0 naruszeń.

Izolowany PDF 122 strony, SHA-256 `d17a41f58e580fc37d8c1ec919ead10eea98eb596dd7485771097305acf369c5`, spis i strony 119–122 przejrzane wizualnie, dodatkowa kontrola dowodu przenoszenia separatorów na stronie 120, log czysty. Odbiór merytoryczny i techniczny kandydata PASS; dopiero integracja przeniesie stare kwalifikowane cele i HTML.
