# AT-35 — sceptyczny odbiór teorii sekcji 1–2

Data 09.12.2026. Odczyt na 9d516e5172c881ca241e0c4d884a98da2676fab3, zapis na 9d516e5172c881ca241e0c4d884a98da2676fab3; źródło 22a1e4bb8a69f6e11be085de1e03bc4b8a212e8f, wejście i wyjście identyczne. Sekcje 1–2 identyczne bajtowo z 9d48f6d5e3823d55f57eace1e173072b88434b9b. Zachowano dwie stabilizacje 14/14 oraz 5/5 dowodów. Trzeci odczyt ukierunkowany na próby obalenia, hipotezy i przypadki brzegowe, a nie mechaniczne powtórzenie poprzednich raportów. Jest to odrębny odczyt asystenta, nie niezależna recenzja ludzka.

| Jednostka | R3 | S3 | Próba podważenia i wynik |
|---|---|---|---|
| U01 | PASS | PASS | G trywialna, X puste, brak metryki i lokalnej zwartości: konwencje nie wykluczają tych przypadków, dowody nie zakładają więcej. Zmiana kategorii w sekcji 4 jawna. |
| U02 | PASS | PASS | Działanie nie musi być wierne ani swobodne; definicja i typ Map_G nadal poprawne, brak ukrytej topologii zbioru odwzorowań. |
| U03 | PASS | PASS | Działanie przez homeomorfizmy nie zawsze daje ciągłość dla niedyskretnej grupy; tutaj dyskretność wystarcza do sumy otwartych prostokątów. |
| U04 | PASS | PASS | Stabilizatory mogą się różnić i nie być normalne. Przestrzeń orbit jest zbiorem orbit, nie grupą ilorazową. Dla X pustego obie własności działania są próżniowe. |
| U05 | PASS | PASS | Nieskończona suma domkniętych translatów mogłaby nie być domknięta; skończoność G eliminuje problem. Nie założono normalności przestrzeni Hausdorffa: rozdzielenie dwóch skończonych orbit przez skończone przecięcia wystarcza, a nasycone otoczenia otrzymuje się przez przecięcie wszystkich translatów. Sprzężenie punktów stałych nie wymaga normalności H. |
| U06 | PASS | PASS | Dla nienormalnego H użyto lewych warstw i zmiany reprezentanta przez mnożenie z prawej przez h w H. Dla H=G i H={1_G} ewaluacja daje odpowiednio X^G i X; dla X pustego obie strony są puste. Naturalność nie wymaga topologii Map_G. |
| U07 | PASS | PASS | Warunek ekwiwariantności obejmuje cały przedział, nie tylko końce. Dla pustej dziedziny homotopia istnieje, lecz równoważność wymaga odwrotnego odwzorowania; definicja nie myli tych pojęć. |
| U08 | PASS | PASS | Zwykły iloczyn dowolnego ilorazu z I nie musi być ilorazowy. Użyto silniejszej własności otwartej surjekcji, więc przejście homotopii na orbity jest uzasadnione. Ograniczenia na punkty stałe respektują homotopie; twierdzenie nie głosi odwrotnej implikacji. |
| U10 | PASS | PASS | D^0 jest punktem, brzeg pusty; nie wprowadzono ujemnych wymiarów komórek. |
| U11 | PASS | PASS | Dopuszczono nieskończenie wiele komórek i szkieletów, warunek topologii słabej nie jest zastąpiony lokalną skończonością. Przyklejenia ekwiwariantne i trywialne działanie na dysku są niezbędne: bez nich wnętrze komórki mogłoby mieć zmienny stabilizator. |
| U12 | PASS | PASS | Sprawdzono sytuację, w której wnętrze komórki nie jest H-stałe, lecz część brzegu jest: brzeg należy do niższych szkieletów, a opis dotyczy otwartych komórek. Dla H-stałej warstwy całe odwzorowanie charakterystyczne trafia w X^H. Przy nieskończonym X kryterium domkniętości dziedziczone jest przez dołączenia i słabą topologię; iloraz szkieletu ma właściwą topologię dzięki domkniętemu rzutowi. Równość domknięć obrazu i obrazu domknięcia wymaga zarówno ciągłości, jak i domkniętości rzutu, obie wykazane. Skończoność domknięć przechodzi na orbity. |
| U13 | PASS | PASS | Dla nienormalnych H,K nie wolno zastąpić g^{-1}Hg przez H; kierunek sprzężenia wynika z hgK=gK. Zmiana g na gk sprzęga przez k wewnątrz K i zachowuje warunek. |
| U14 | PASS | PASS | Samo pi_n dla n>=1 pomija składowe i puste przestrzenie; dodano pi_0. Kwantyfikacja po wszystkich H i wszystkich punktach bazowych wyklucza utożsamienie słabej równoważności z równoważnością zwykłą po zapomnieniu działania. |
| U15 | PASS | PASS | Whitehead wymaga G-CW, nie arbitralnych przestrzeni Hausdorffa. Przybliżenie jest ekwiwariantne i respektuje szkielety. Warunek pi_0 dla H trywialnej wykrywa niepustość, więc przypadki puste poprawne. Zachowano źródłową kontrolę May 1982 s.210 (1)–(2) oraz May 1996 I.3.4–3.5 z pierwszej stabilizacji; nie deklaruje się nowego pobrania PDF. |

Wynik: 14/14 jednostek, 5/5 dowodów, R3/S3 PASS, bez nowych defektów. Łącznie sceptyczny odbiór teorii 14/64 (21,875%). U09/U16/U17 pozostają w osobnej ścieżce przykładów 1+1; nie przeliczano ich rachunków.

Zależności: zgodne bloby AA-03 11b4178f0c6a9959a97d7f23799c1a45c0f58a95, AT-04 c121a2d27a0a95276f4cfdc0dbe512fd38261c2f, AT-06 e4e8fee73a5edffeaa50fbe308e8e6fb59e60416, AT-13 aab968a4e677ea29594378a4d57261ac50772fcf (zależność przykładu). Zachowano wcześniejsze dowody kontroli celów odsyłaczy i źródeł. Odczytano AGENTS, standardy DG-01/E3/DK-01, plan i rejestry; bez zmiany formalnych statusów. Pilotaż: brak wykonawczego checkoutu, zastosowano porównanie blobów przez API i statyczny odczyt źródła, bez deklarowania wykonawczego P2.

Kontrola statyczna: 64 unikalne etykiety, brak nierozwiązanych lokalnych ref/eqref, zrównoważone środowiska. Pełny odczyt May I.4 oraz globalny skan archiwów otwarte. Bez CI/PDF, aktywacji i formalnych awansów. Następnie sceptyczny odbiór sekcji 3–4.
