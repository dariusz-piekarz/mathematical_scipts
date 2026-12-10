# DA-18 — druga czysta stabilizacja sekcji 1–4

Data 10.12.2026. DA-owner. Rewizja odczytu `008d7928fab686ac2fa89f3cf236cb8a98bf0641`, źródło `6e124365dc4f0917d23cbe658505fd36fd2f3c58`, identyczne z pierwszym czystym odczytem. Odrębny odczyt wierszy 1–969. Bez zmian TeX.

| Jednostka | Wiersze | R3 | S3 | Wynik drugiego odczytu |
|---|---|---|---|---|
| Kontekst i domknięcie | 1–49 | PASS | PASS | Charakterystyka zero, jedna derywacja, ewaluacja w rozszerzeniu, puste rodziny. |
| Redukcja do równań | 51–80 | PASS | PASS | Niezerowość iloczynu w ciele, zmienna z i równanie zQ=1; t=0 rozliczony. |
| Język DF₀ | 82–92 | PASS | PASS | Arności, aksjomaty ciał bez symbolu odwrotności, podstruktury będące modelami. |
| Interpretacja modelowa | 94–169 | PASS | PASS | Nazwy wartości zastępują tylko wolne wystąpienia. m=0 przez zachowanie zdań bez kwantyfikatorów; m≥1 przez ewaluację termów, DNF i przeniesienie świadków. Pusta koniunkcja rozliczona. |
| Rząd i warunek Bluma | 171–196 | PASS | PASS | Stała niezerowa ma rząd −1; zerowy wielomian wykluczony, P niestały. |
| Rozwiązanie w rozszerzeniu | 197–339 | PASS | PASS | n=0: przedłużenie algebraiczne. n≥1: nierozkładalny czynnik F, separowalność daje m′(α)≠0 nawet dla wielokrotnych czynników F; d:A→L nie musi zachowywać A; kontrola reprezentacji i reguł ilorazowych, e zeruje (m), przechodzi na ciało ilorazowe. Dla n=1 pierwsza grupa równań jest pusta. Q zależy od pochodnych niższego rzędu. |
| Domknięcie ⇒ Blum | 341–353 | PASS | PASS | Lemat daje rozwiązanie w rozszerzeniu przed użyciem domknięcia; brak cyklu. |
| Schemat | 356–407 | PASS | PASS | n=0: v odpowiada stałemu jednomianowi; d≥1, e≥0; kwantyfikacja po współczynnikach i formalne rozpoznanie rzędu. |
| Równoważność schematu | 409–453 | PASS | PASS | Oba kierunki, fałszywy poprzednik, stopnie P,Q i brakujące współczynniki. |
| Istnienie rozszerzenia | 465–603 | PASS | PASS | κ nieskończona, λ≤κ. Nie wymaga się, by każdy początkowo realizowalny układ pozostał realizowalny; potrzebne są jedynie układy realizowalne w rozszerzeniu F⁺, które rozszerza każdy Fξ. Nośniki w U, kopie ustalające aktualne ciało, wybór ze zbioru struktur i kroki graniczne, także dla osobliwej κ. Po ω iteracjach skończone wsparcie współczynników zawarte w jednym K_r. |
| Istnienie modelu | 605–628 | PASS | PASS | Nie korzysta z QE ani zupełności; rozszerzenie Q z zerową derywacją daje model. |
| Przenoszenie warunków | 638–771 | PASS | PASS | Przypadek różniczkowo przestępny: P_i=0, Q_j≠0, n>ord Q. Minimalna ranga w drugim przypadku daje iniekcję ewaluacji na B i nierozkładalność A w U[T], niezerowość I,S(a). Redukcja DA-10 dla jednoelementowego zbioru autoredukowanego: R_P=0, R_Q≠0. Bézout dla A i W, bez założenia niskiego stopnia W; g,I w B niezerowe, n=0 rozliczony. Warunek Bluma przenosi wszystkie równania i nierówności. |
| Typy i QE | 773–900 | PASS | PASS | Izomorfizm podpierścieni termów z równości atomów, przedłużenie do ciał ułamków zgodne z D. Π obejmuje zdania. Przeniesienie struktury przez σ i lemat dają skończoną realizowalność bez nasycenia M; MOD-30 realizuje typ w rozszerzeniu elementarnym, negacja zapewnia pełny typ. MOD-32 dopuszcza puste krotki. |
| Zupełność | 902–932 | PASS | PASS | Wspólne Q z zerową derywacją zapewnia zgodność zdań bez kwantyfikatorów, wraz z QE daje zupełność, nie tylko modelową. |
| Charakterystyka DCF₀ | 934–968 | PASS | PASS | K i M są modelami, pośrednie E nie musi nim być. Elementarność K⊆M przenosi świadka do K. Brak cyklu dowodowego z konstrukcją istnienia. |

Wynik: drugi czysty odczyt 11/11 dowodów sekcji 1–4, 0 nowych defektów R3/S3. Nie jest to sceptyczny odbiór.

## Zależności i technika

10/10 blobów zależności zgodnych z pierwszym raportem: DA-01 a2d6edf529f67907c62a601032665960209a21e6; DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539; DA-10 e4c376aaec2144df516310bf939f1e5b5745a743; DA-16 4a40491faebc47186b8ad69a620aad921b41f0df; MOD-30 c22eeb15c74c20ec1d1c14b7faa17b64c567d10c; MOD-32 ccc78d9e071d24ce2eca99562dec4698e6fa1b1f; DA-11 cb3f47ddc352d97de914262e9361d6b1440f5e9f; DA-12 145a959374721b5f81ff33cd1ec6c51665337f76; MOD-34 e6dea11ff43bba99b3566176347ea705b33293a6; MOD-35 d4d01f029a2e1b117b10fb04b6ddc679a946c514.

35/35 różnych celów ref/atlasref odnalezionych jednoznacznie w 11 kontrolowanych źródłach. 20 etykiet, 15 dowodów, stos środowisk PASS. Nie jest to produkcyjny resolver. Sekcje 5–6 zachowują 2+1 na niezmienionym blobie i zależnościach; nie ponawiano odbioru. Odczytano AGENTS, standardy, plan, katalog, rejestry i manifest. Przed zapisem kontrola zmian równoległych: wyłącznie AM1 i LIE, bez konfliktu z DA; nowa podstawa `708a74d879cfd737ff34d5e92d95f621c121b185`. Nie zmieniano formalnych rejestrów ani aktywnych rozdziałów. Pełne archiwa, resolver, CI/PDF otwarte.

## Stan

Stabilizacja całego szkicu 2/2 (15/15 dowodów), sceptyczny odbiór 4/15. Następnie odrębny sceptyczny odbiór sekcji 1–4 i rozliczenie pokrycia DK-01/DG-01/E3. Bez aktywacji i formalnych statusów.
