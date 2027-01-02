# AZ2-06 — pełny audyt naprawczy (30.12.2026)

- Właściciel: AZ2-owner, wyłączny przydział AZ2-06, raport i lokalny plan; bez zmian przydziałów innych skryptów.
- Baza `91c166497304e3e8f14673194cecd59cdc77fef0`; uzgodniony rodzic `9780dec750cb1d86d8ed0a4283014df7e7f4a3bc`.
- Źródło: `drafts/pl/complex_analysis_ii/06-dzielniki-i-holomorficzne-wiazki-liniowe.tex`.
- Blob po przygotowaniu `33b864455bde2d097d4fdadca4e6aabdb4b27499` (901 wierszy) → blob po audycie naprawczym `15def1829c2cd150dc45fd26bc3171b4f60f665c` (1306 wierszy).
- Przeczytano pełne 5/5 sekcji oraz tekst przed sekcjami, 8/8 definicji, 9/9 stwierdzeń, 2/2 twierdzenia, 11/11 dowodów, 2/2 przykłady, uzasadnienia poza środowiskami. Po poprawkach sprawdzono zmienione sformułowania i argumenty. Brak pominiętych jednostek tego rozdziału. To jedna runda naprawcza, nie formalny E3/DG-01 ani DK-01.

## 1. Rozliczenie właścicieli i wejść

- ALG-04: `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` — `35888fbcc5b7415a0c06d763b76573ee37be49d3` (zgodny z przygotowaniem).
- ALG-15: `chapters/pl/algebraic_geometry/15-dywizory-weila-i-cartiera-grupy-picarda.tex` — `2e68046d3f47c900c3c7ab23dee497b2e112a64d` (zgodny z przygotowaniem).
- KAT-29: `chapters/pl/category_theory/29-presnopy-snopy-i-topologie-grothendiecka.tex` — `3d8de4c42ba711ae30bfb99d222ecbb0c37b849d` (zgodny z przygotowaniem).
- AZ1-15: `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` — `3069de24d94968db4b7f016c192c1badbea7f516` (zgodny z przygotowaniem).
- AZ2-01: `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` — `e792f462da2ac7adbf29e8196e36826fc8cae4a3` (zgodny z przygotowaniem).
- AZ2-02: `drafts/pl/complex_analysis_ii/02-odwzorowania-holomorficzne-i-funkcje-meromorficzne.tex` — `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` (zgodny z przygotowaniem).
- AZ2-05: `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex` — `79e2d1f0682225ba95bc157ffcaaf84177469afc` (zgodny z przygotowaniem).

7/7 wejść bez zmiany. Odczytano użyte definicje i wyniki na przypiętych blobach; bez ponownego audytu ich całej treści. KAT-29 zachowuje ogólny warunek snopowy; ALG-04/15 zachowują ogólną teorię snopów i algebraiczną teorię dzielników, przy czym nie przeniesiono argumentu z punktem generycznym, teorii Zariski, ani algebraicznego twierdzenia o surjekcji. AZ2-01: powierzchnia Hausdorffa i drugi aksjomat przeliczalności; AZ2-02: meromorficzność, rzędy, identyczność i stopień niestałego odwzorowania ze zwartego źródła; AZ2-05: pojęcie wiązki, reguła dla różniczek oraz oba modele; AZ1-15: arytmetyka rzędów. Katalog, audit_registry, example_detail_audit, global_detail_audit i global_library_inventory nie zmieniły się względem przygotowania. Statusy: ALG-04/15 E2 na starszych blobach, R/CI/PDF stale, detail in_progress; KAT-29 E0, detail pending, R/CI/PDF unknown; AZ1-15 E3/detail verified na zgodnym blobie. AZ2-01/02/05 są nieaktywnymi szkicami z lokalnymi odbiorami; bez formalnego awansu zależności.

## 2. Kontrola semantyczna i matematyczna wszystkich jednostek

W poniższej tabeli rozliczono R3 oraz S3 w ramach rundy naprawczej osobno; "po korekcie" oznacza lokalnie zweryfikowany zakres danej poprawki, nie końcowy status DK-01. Wszystkie wiersze z wynikami obejmują przynależny dowód.

| Etykieta (prefiks az2:) | R3 — sensowność, dowód, hipotezy | S3 — typy i kontekst |
|---|---|---|
| def:divisor | Bez defektu: lokalna skończoność, dyskretność i zwartość w tekście sprawdzone. | Bez defektu: funkcja do Z i formalna suma, nośnik, kolejność i ograniczenie. |
| def:principal-divisor | Bez defektu tezy; podgrupa uzasadniona w następnym dowodzie. | Po korekcie: zbiór Prin zdefiniowany przed twierdzeniem o podgrupie; nie stosujemy div do 0. |
| prop:principal-divisor-hom | Po korekcie: lokalny rozkład uzasadniony niezerowym zarodkiem, punktowy rachunek homomorfizmu, jądro jednostek i warstwy. | Po korekcie: mapa V,z, punkt p, promień i dziedzina h; jawne f,g. |
| def:divisor-degree | Bez defektu: stopień tylko na zwartym X, pusty nośnik. | Bez defektu: skończona suma do Z. |
| prop:principal-degree-zero | Po korekcie: rozróżnienie stała/niestała, użycie AZ2-02 z hipotezami, krotności w mapach celu nad 0 i nieskończonością; addytywność i efektywność. | Po korekcie: f:X→sfera; jawna interpretacja krotności i znaków. |
| prop:line-bundle-gluing | Po korekcie: równoważność, przedstawiciel, dobrze określona bijekcja, otwartość trywializacji, Hausdorff, drugi aksjomat przeliczalności, holomorficzne zmiany i odwrotności, jednoznaczność izomorfizmu. | Po korekcie: indeksy i przecięcia, jawna projekcja, typ izomorfizmu przed zastosowaniem, kierunek mnożnika i dziedzina zmiany map. |
| prop:line-bundle-section-sheaf | Po korekcie: lokalna wolność na każdym otwartym podzbiorze, sklejanie snopów w obie strony i zgodność lokalnego izomorfizmu wiązek na przecięciach. | Po korekcie: L jawna w tezie, lokalne bazy obu snopów, typy współczynników i izomorfizmów. |
| def:analytic-picard | Po korekcie w tekście: operacje na klasach, tensor i dual, neutralność, ewaluacja i łączność; kanoniczny formalizm pozostaje w ALG-04. | Po korekcie: wspólne pokrycie, izomorfizmy wiązek i ich wpływ na tensor/dual. |
| def:divisor-sheaf | Po korekcie: nierówność dla sumy i iloczynu, zarodek zerowy, moduł, restrykcje, oba aksjomaty snopa i zbiór pusty. | Po korekcie: moduły nad O_X(U) na wszystkich otwartych U. |
| prop:divisor-sheaf-locally-free | Po korekcie: q_V ma rzędy D na V, rząd iloczynu daje równoważność holomorficzności, odwrotności mnożeń i zgodność cocyklu. | Po korekcie: W⊂V, ograniczenie q_V, q_V^{-1} jako baza snopa, L_D jako odpowiadająca wiązka. |
| prop:divisor-tensor-product | Po korekcie: nierówności i przypadek zerowego zarodka, tensor snopów, generator w otoczeniu z jednym punktem nośnika, sklejanie odwrotności, znak mnożenia przy E=D+div f. | Po korekcie: D/E i współczynniki n_p,m_p przed użyciem, U/W, h,k i typ morfizmów. |
| def:meromorphic-section | Po korekcie: relacja równoważności przy zmianie baz i pokryć, sklejanie, przekrój zerowy, bieguny niezależne od bazy, lokalny zerowy zarodek i zasada identyczności. | Po korekcie: inne pokrycie, współczynniki w porównanych bazach; ograniczenia do zbiorów otwartych; w biegunie nie ma wektora włókna. |
| def:section-divisor | Po korekcie: lokalna skończoność, niezależność rzędu i równoważności holomorficzności/efektywności oraz braku zer. | Bez defektu: niezerowy s na spójnym X; rząd p przez bazę. |
| prop:section-divisor-rules | Po korekcie: niezerowe zarodki, zgodne ilorazy i iloczyny, reguła przejścia tensoru oraz rzędy punktowo. | Po korekcie: wspólne pokrycie, lokalne s_i,t_i,u_i, ograniczenia f. |
| prop:divisor-canonical-section | Po korekcie: współczynniki q_i sklejają się, div=D (nie −D), warunek efektywności. | Po korekcie: baza snopa i odpowiadająca baza wiązki odróżniona od funkcji 1; q_i nie musi być holomorficzna. |
| thm:bundle-of-section-divisor | Po korekcie: dobrze określone mnożenie dla każdego U, lokalna jednostka s_i/q_i, odwrotny iloraz t_i/s_i, zgodność i obraz przekroju kanonicznego. | Po korekcie: wspólne rozdrobnienie, morfizm snopów, t holomorficzny; równości meromorficzne. |
| thm:divisor-picard-injection | Po korekcie: homomorfizm, jądro przez przekrój bez zer, jawne dobre określenie i injektywność mapy ilorazowej, obraz przez niezerowe przekroje. | Po korekcie: typ klasy D+Prin, [L_D], izomorfizm przenosi przekroje meromorficzne; brak surjektywności w tezie. |
| def:bundle-degree | Po korekcie w tekście: różnica główna, zachowanie rzędów, addytywność w im Φ, dual i wiązka trywialna. | Po korekcie: zwarty X i wiązka z niezerowym globalnym przekrojem; stopień na podgrupie, bez definicji dla wszystkich klas. |
| prop:degree-holomorphic-sections | Bez defektu: efektywność ⇒ stopień nieujemny; zero ⇒ wszystkie współczynniki 0 ⇒ globalna baza; wniosek dla ujemnego stopnia. | Bez defektu: jawnie zwarta powierzchnia i istnienie przekroju meromorficznego; drugi wniosek pozostaje w przypadku niezerowego przekroju holomorficznego. |
| ex:sphere-canonical-divisor | Po korekcie: rachunek pochodnej w drugiej mapie, rzędy w obu mapach, stopień −2 i zastosowanie twierdzenia o stopniu z hipotezami. | Po korekcie: X=widehat C, mapy, globalny przekrój i stopień tej wiązki. |
| ex:torus-canonical-divisor | Po korekcie: pochodna translacji 1, niezerowy współczynnik, dzielnik 0, zwartość i stopień 0. | Po korekcie: krata generowana przez dwie liczby niezależne nad R, projekcja q i różniczka theta zgodne z AZ2-05. |

Tekst ciągły (nowe wiersze 1–47, 48–144, 170–188, 307–354, 574–605, 619–652, 671–698, 750–792, 881–928, 941–959, 1138–1151, 1164–1196, 1218–1249, 1303–1306):
- Uściślono znaczenie zwykłej topologii i odróżnienie od Zariski, ograniczenia funkcji meromorficznych na niespójne otwarte, reguły ilorazów i gęste zbiory zgodności, lokalny zerowy zarodek i arytmetykę z +infty (bez odejmowania dwóch nieskończoności). Pusty zbiór daje pierścień zerowy/snopy z jedyną sekcją.
- Dla wiązek uściślono współczynnik w bazie i kierunek przejścia; tensor i dual przez lokalne jednostki, snop tensorowy (nie tensor dowolnych globalnych przekrojów), operacje na klasach i globalną bazę.
- Wprowadzono oznaczenie H^0(X,L) i zapis L(D) jako sumę zbioru {0} oraz funkcji niezerowych, dla których div jest określony. Nie zakładano skończoności ell(D). Uzasadniono inkluzje snopów oraz warunek ideału dla efektywnego D, w tym przypadek p∉U.
- Dla wiązki kanonicznej uzgodniono dokładną regułę transformacji z AZ2-05 i definicję rzędu różniczki; klasa kanoniczna tylko przy istnieniu niezerowej meromorficznej różniczki. Nie użyto RR, dualności Serre'a ani algebraizacji; także nie przyjęto surjektywności Div→Pic ani formuły deg K_X=2g−2. Nie dodano nowych etykiet, wyników, dowodów formalnych ani przykładów.

## 3. Obliczenia i kontrole statyczne

Rachunki przykładów sprawdzono: na sferze d(1/w)/dw=−1/w², po pomnożeniu przez w² otrzymujemy jednostkę −1, zatem jedyny biegun różniczki ma rząd −2. Na torusie pochodna zmiany z↦z+λ wynosi 1, więc globalna różniczka nie znika. Stopnie −2 i 0 wynikają z definicji i skończonego nośnika. Pomocnicza kontrola SymPy obu rachunków, granicy w²(d(1/w)/dw) oraz 121 par wykładników n,m∈[−5,5] dla iloczynu lokalnych generatorów z^{−n}z^{−m}=z^{−(n+m)} i odwrotności z^n z^{−n}=1: bez błędów. Rachunek nie zastępuje dowodu; zachować jego dowód podczas E3/DG-01 i nie powtarzać testu bez zmiany danych.

- 27/27 etykiet zachowanych w identycznej kolejności; brak nowych, wobec czego brak kolizji z 98 etykietami wcześniejszych AZ2.
- 10/10 lokalnych i 25/25 kwalifikowanych wystąpień (20 różnych celów; każdy występuje dokładnie raz w przypisanym źródle). Kwalifikowane wystąpienia sprawdzono leksykalnie i merytorycznie; wykonawczy resolver pozostaje otwarty.
- Izolowana funkcja scan z audit_unit_extract.mjs: 65 segmentów, 50781/50781 znaków, 0 diagnostyk; 21/21 self-test. Nieaktywny szkic nie może wejść przez aktywny katalog do produkcyjnego ekstraktora.
- check_terminology.py i check_chart_terminology.py: 1/1 plik, 0 naruszeń; chart self-test PASS. Izolowany check_math_standards.py: 0 kandydatów/0 nierozliczonych, self-test PASS. Bloby wersji narzędzi identyczne z przygotowaniem.
- Trzy równoległe commity (11 ścieżek, DG/TD4), brak zmian źródeł AZ2, właścicieli, standardów, planu AZ2 i rejestrów; nie powtarzano odczytów zgodnych wejść.
- Nie wykonywano CI ani kompilacji/PDF. Nie uruchamiano produkcyjnego resolvera. Nie zmieniano AZ2-01–05, katalogu, rejestrów, standardów ani innych właścicieli. Aktualne centralne blokady AZ2 z przekazania AZ2-05 pozostają otwarte.

## 4. Przekazanie do następnej iteracji

**Następnie: jeden wspólny E3/DG-01 na blobie `15def1829c2cd150dc45fd26bc3171b4f60f665c`.** Pełny krytyczny odczyt obejmuje przykłady i teorię; zachowuje dowody rachunków przykładów bez ponawiania niezmienionych testów. Po nim jeden wspólny S3/R3 (DK-01) i lokalny odbiór techniczny. Odczyt naprawczy zakończony, formalny odbiór rozdziału otwarty.
