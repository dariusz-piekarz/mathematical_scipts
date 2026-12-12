# AA-17–20 — naprawy R3/S3 i jednorazowa lokalna rewalidacja

Właściciel AA-DK01-R3S3-2026-12-08. Wejście 168adf85fd42d6ce6e1bfbe7f029e6a571dba3ca; diagnostyka d431a34606be6ab9cff0f72e228f7f206212edb6, blob 0d27c6f04be66eacc6e1a6dfcbf61ea7d06c1091. AGENTS.md §5.1: jeden lokalny odczyt po naprawie, bez ponawiania historycznych audytów E3/DG-01 i bez 2+1/1+1.

## Źródła i wcześniejszy odbiór

| Rozdział | Blob diagnostyczny i wejściowy | Blob końcowy | Commity źródłowe |
|---|---|---|---|
| AA-17 | ea0c015f718cf24c16e274f8177226a16aabf2b4 | 594e63b05f47680ddc421098315375ea95dc07a2 | 28a54a68f361845dbedbfd8834b0d988c96f37a5, 7c8134a1cc9bb497213019daec6132b1b4400de3 |
| AA-18 | be03b5ffdaef6e8833da46e147799df82b0c322c | e7569717f17b0b5c40307406b5f783a444989aa4 | c60de46562f170c5876588db670de898f48d95ef, 2a731d05dbd7b9b1733c876c7a58829bc6344a82 |
| AA-19 | 6c3168fdb5170625112b35f855137f31011dc7ee | 42d81159d5736ca697d8263f63ca75084b683ef6 | ee6c0c36c90975271fe99c59a20b316943eb0a16, ccac6240d1b2f44b2fc5be1ab11cf8cccc949a90 |
| AA-20 | 907ce71ffc90f0dab6962b8732601880a0a6f313 | 37e9f93732c701d71863747575da253328a4bdaf | 20a0bb63cbb44d436f0392460f277492cc2ddfd8 |

Na wejściu catalog/example_detail_audit.json i catalog/global_detail_audit.json: AA-18–20 mają E3 i verified dokładnie na blobach diagnostycznych. AA-17 różni się formalnie: E0/in_progress, migration_technical_pending, reviewed_blob b15987f20c458a3c1ac64ba62edd548f10af2563; raport 2026-12-05-AA-14-17-skeptical-and-technical-acceptance.md dokumentuje wcześniejszy odbiór, a wpis migracyjny z 07.12 zapisuje przejście 7050fb173bb62333a3c9023eeb4bebf9c1ef7d01 → ea0c015f718cf24c16e274f8177226a16aabf2b4 oraz zachowanie wcześniejszego odbioru merytorycznego. Nie awansujemy AA-17 ani nie przypisujemy mu formalnego E3/verified na obecnym blobie.

## Lokalny odczyt

PASS dotyczy konkretnego pierwotnego zgłoszenia i poprawności dotkniętego argumentu, nie pełnego DK-01. Zakresy identyfikowane przez ID i wiersze z raportu diagnostycznego; odczyt po poprawkach obejmował diff i odpowiadające mu argumenty z przypiętych źródeł. Dodatkowe korekty znalezione podczas tego odczytu w AA-17–19 sprawdzono wyłącznie w ich diffach końcowych.

| ID | R3 | S3 | Wynik lokalnego odczytu |
|---|---|---|---|
| AA17-01 | PASS | PASS | Rangi nieujemne, moduł zerowy, A jako mapa i macierz n×m, p jawne; indukcja dla n=0 i konstrukcja z bazy jądra pozostają poprawne. |
| AA17-02 | PASS | PASS | K ciało, E zmienna i epsilon klasa; niezerowy nilpotent anihiluje ideał, zaś I w K[t1,t2] jest modułem przez mnożenie; torsja nad dziedziną określona. |
| AA17-03 | PASS | PASS | GL_0, indeksy, rozmiary, różne wiersze i kolumny oraz niezerowa przekątna 1,…,s jawne; odwracalność operacji i konwencje minorów, w tym przypadki puste, zgodne z dowodami. |
| AA17-04 | PASS | PASS | M jako iloraz Z² przez obraz A, u,v klasy generatorów; relacje z kolumn; D1=(3), D2=(90), działanie na M/3M niezależne od klas, oba czynniki dają wymiar 2. |
| AA17-05 | PASS | PASS | Kojądro zdefiniowane, T(M), reprezentant p i wykładniki, Q[p^k] dla dowolnego modułu (także L), działanie R/(p) i dwie klasy w ilorazie. Zmiana c o pa daje klasę anihilowaną przez p^{k−1}, jądro jest zerowe przez skracanie w dziedzinie. |
| AA17-06 | PASS | PASS | Pełne działanie f(T) na V, także wielomian zerowy przez zerowe współczynniki; liniowość T i składanie potęg zapewniają aksjomaty. |
| AA18-01 | PASS | PASS | Tensor prosty przed dowodem, typ b i A, jednoznaczny izomorfizm h z hτ=t; dowód przez uniwersalność obu par daje dokładnie tę mapę. |
| AA18-02 | PASS | PASS | R-dwuliniowość określona przed użyciem, właściwe strony regularnych modułów; mapy r⊗n↦rn i m⊗r↦mr z odwrotnościami na jedynce są zgodne z bilansem. |
| AA18-03 | PASS | PASS | Suma prosta indeksowana z regułą i przypadkiem pustym; skończony nośnik i inkluzje gwarantują poprawność; izomorfizm ilorazów daje rs+(I+J), zgodny z klasami. |
| AA18-04 | PASS | PASS | f⊗g z uniwersalności, A,B,C,N i mapy określone, płaskość z podpisanymi strzałkami. Dowód prawostronnej dokładności nadal identyfikuje obraz f⊗id z jądrem g⊗id. |
| AA18-05 | PASS | PASS | K=Frac(R) z działaniem przez zanurzenie, relacja i klasy lokalizacji, S^{-1}f oraz Θ_M jawnie R-liniowe. Wzór na klasy zachowuje relację, Θ_M zachowuje skalary na generatorach, dowód naturalności i dokładności zachowany. |
| AA18-06 | PASS | PASS | F↦G_F z typami i działaniem punktowym, dowód liniowości i odwrotności przez dwuliniowość; klasy [1]_m i [k]_m oraz całkowite m,n; pusta baza w wymiarze zero. |
| AA19-01 | PASS | PASS | Podciało z tym samym zerem i jedynką, a w K; H z bazą i mnożeniem R-dwuliniowym; rachunek normy kwaternionu nadal daje odwrotność obustronną. |
| AA19-02 | PASS | PASS | Pary w R×S, Frac(R), typy liczników/mianowników; wzór uniwersalny poprawny na klasach, zanurzenie p↦p/1; N0→Z jest zanurzeniem półpierścieni. |
| AA19-03 | PASS | PASS | Najmniejsze podciało jako zawarte w każdym; pary rzeczywiste, C i iota z zachowaniem działań; klasy modulo X²+1 mają jednoznaczną resztę, w tym zero, a obrazy stałych i X wyznaczają homomorfizm. |
| AA19-04 | PASS | PASS | z w C, −1 jako (-1,0); rozkład (z−i)(z+i) i brak dzielników zera; K w ilorazie przez klasy stałych, [X] jest pierwiastkiem f, a w K[X]/(X²) pozostaje niezerowym nilpotentem. |
| AA20-01 | PASS | PASS | S_n ze składaniem, podstawienia ustalające A; niezmienniki domknięte na działania i jedynkę, zakresy n,k całkowite. |
| AA20-02 | PASS | PASS | Dla f=0 przeciwobraz P=0; stopień całkowity określony tylko dla f≠0; eliminacja w skończonym zbiorze jednomianów kończy się, iniektywność w kroku 4 pozostaje niezależna. Przykłady wskazują porządek i regułę M_a. |
| AA20-03 | PASS | PASS | Rozszerzenie rozkładające f, pierwiastki z krotnościami, e_k nad L; rozwinięcie iloczynu daje Viète'a, tożsamości sum kwadratów i sześcianów nie wymagają dzielenia przez 2 ani 3. |
| AA20-04 | PASS | PASS | Pierścienie bazowe Z i K w charakterystyce 2 jawne; n=deg f, α w L, P symetryczny nad K. Automorfizmy permutują pierwiastki, zaś wniosek o wartości w K wynika z Viète'a również bez rozdzielczości przy krotnościach. |

## Kontrola techniczna zakresu i dalszy krok

20/20 pierwotnych zgłoszeń z naprawą i lokalnym odczytem. Na ccac6240d1b2f44b2fc5be1ab11cf8cccc949a90 porównano sekwencje label/begin/end z wejściem: zgodność 4/4, 65 etykiet (16+20+20+9). Nowe lokalne odsyłacze wskazują etykiety już występujące w odpowiednich rozdziałach. Nie zmieniano manifestów, rejestrów formalnych ani nie uruchamiano CI/PDF. Historyczne E3/DG-01 zachowano merytorycznie; formalny stan AA-17 i odbiór techniczny pozostają otwarte. Nie nadano pełnego DK-01. Wątpliwość LA-22 w celu/LA-21 w tekście z diagnostyki AA-17 pozostaje do kontroli resolvera i uzgodnienia technicznego; nie zmieniano tego odsyłacza. Duplikaty właścicieli pozostawiono do globalnego audytu.

Globalnie 112/145 zgłoszeń z naprawami, pozostały 33. Następnie AA-21–24 (21 zgłoszeń), a potem AA-25–26 (12 zgłoszeń).
