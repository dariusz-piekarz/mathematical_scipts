# AT / AG / KAT — kontrola terminologii snopów (13.12.2026)

Dyspozycja użytkownika: po sekcji 9 AT-24, przed sekcją 10, skontrolować całe AT, AG i CAT/KAT. Reguła: stalk = źdźbło, germ = kiełek sekcji, costalk = koźdźbło; zachować włókno wiązki, odwzorowania i systemu lokalnego. Nie wykonywać globalnej mechanicznej zamiany. Stabilne etykiety, ścieżki, odsyłacze i historyczne odbiory bez zmian. Uzgodnić modyfikacje cudzych przydziałów z właścicielami.

Inwentaryzacja katalogu ITER6: catalog/books.json blob de62a642352e6ae05e27e006a6e08afd450485e0: AT 37, AG 25 (tomy 11+11+3), KAT 50, łącznie 112 pozycji katalogowych. Osobno uzupełnić szkice niewystępujące w katalogu i sprawdzić aktualność blobów przed zapisem. AT-24 ma poprawioną terminologię na gałęzi naprawczej (blob bb625bfefe072f6e70389fa1bc2329bc794a1ee3), nie oznacza to scalenia do ITER6.

Pierwsza potwierdzona partia odczytu ITER6 (wyszukiwanie kandydatów, nie pełny odbiór):
| Plik | Blob | Kandydaci | Wniosek |
|---|---|---:|---|
| AT-00 | 2295d523188174bec9bf3b1a1b37933cb2f1f229 | 0 | brak |
| AT-01 | be4bbef428226b18de40264f31f5a3c4d09b067b | 0 | brak |
| AT-02 | 251d08b192459f5ffda32a23121a8062f26c78b0 | 1 | włókno odwzorowania |
| AT-03 | 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b | 0 | brak |
| AT-04 | 2f9c415001ae94d1a5b61d542f3aa7733f178f40 | 10 | włókna nakrycia |
| AT-05 | 48b0cbe63af983517b750df1fcc5d74f3963be95 | 2 | włókna odwzorowania ilorazowego |
| AT-06 | 39c91f05c6c841b0e85e7709ea35c574ad8b629c | 2 | włókna odwzorowania |
| AT-07 | 219564f485aa8370427054f4be40b0207358a199 | 60 | kandydaci do pełnego odczytu kontekstowego; próbka dotyczy włókien rozwłóknień |

Próba pojedynczej partii całego AT przekroczyła limit wywołań API w jednym wykonaniu; nie rozliczono jej wyników. Kontynuować mniejszymi partiami, od pełnego kontekstu AT-07 i AT-08–15. Status: inwentaryzacja rozpoczęta, 8/112 pozycji odczytanych w potwierdzonej partii; 104 nieodczytane w tym przebiegu, plus szkice. Nie nadawano globalnego PASS i nie edytowano źródeł poza AT-24.

## Partia 2 — pełne przesiewanie katalogu AT

Odczyt źródeł z przypiętej gałęzi naprawczej na 0313727f2cae28daffd0bfba6ef9daa3eae83582; dla AT-00–06 zachowano poprzednią partię ITER6 (ich zgodność z gałęzią naprawczą do potwierdzenia). Skan w izolowanym JS, bez uruchomienia produkcyjnych walidatorów. Oceniono wystąpienia źdźbła, kiełka, kopiełka, kokiełka, stalk, costalk, germ i włókna; nie zmieniano identyfikatorów. Nie jest to pełny audyt matematyczny.

| Zakres | Wynik kontroli nazw snopowych |
|---|---|
| AT-07–10 | Włókna odwzorowań, nakryć, wiązek, rozwłóknień; bez zamian. |
| AT-11–15 | Włókna wiązek, systemów lokalnych (AT-11: także powiązanie z lokalnie stałym snopem), rozwłóknień i odwzorowań; bez zamian. |
| AT-16–23 | Włókna/kowłókna homotopijne, włókna wiązek i systemów lokalnych; bez zamian. |
| AT-24 | Blob bb625bfefe072f6e70389fa1bc2329bc794a1ee3; terminologia w większości poprawna. Wiersz 2027: dwa reprezentanty wyznaczają ten sam **kiełek**, nie to samo źdźbło. Wiersz 115: jawnie zaznaczony historyczny synonim, nie definicja konkurencyjna. |
| AT-25 | Blob 89e5c6ac5430f3c77c58a288a0a9201ca155f6ab; Wiersze z błędnymi nazwami obiektów stalk/costalk (499, 521, 523, 689, 700–701, 703, 773, 776, 855, 898, 1008, 1018, 1060–1061, 1093, 1097, 1099, 1108, 1123, 1197, 1236; lista kotwic, nie liczba jednostek). Nazwę podpisu w 855 przeformułować na „Krótki ciąg dokładny normalizacji na źdźbłach”. |
| AT-26 | Blob 6ccb8de7d7f04eb548a681f8b74a71efe6417dbd; 11, 190, 689, 790, 809, 812, 818–819, 1294, 1305: nazwy źdźbeł/koźdźbeł; 730 i 1291: kiełek funkcji pozostaje. Wiersz 649: sprawdzić, czy chodzi o system lokalny, nie snop. |
| AT-27 | Blob f35063e07a08c959f9c0b216383b761efa752d59; włókna rodzin, wiązek i systemów lokalnych; bez zamian. |
| AT-28 | Blob 7f75cea7c624e2a44bee44a7596dfff718d6254c; błędna nazwa obiektów w 22, 179, 181–182, 187, 211, 214, 219, 275, 282, 291, 322, 329–330, 332, 358, 385, 399, 434, 695, 699, 702, 749, 769, 784–785, 790, 802, 809, 815, 915, 924, 932, 945–946, 1049. Wiersz 81 (kiełek sekcji) i 929 (kiełek funkcji) poprawne; 410 (identyfikator Python stalk_dimensions) pozostaje. |
| AT-29–36 | Włókna odwzorowań, wiązek, systemów lokalnych, produkty włókniste i (ko)włókna homotopijne; bez zamian w zakresie snopów. |

Wynik przesiewania pozycji katalogowych: 37/37 AT odczytanych łącznie z partią 1 (AT-07 odczytany ponownie kontekstowo); 4 rozdziały z kandydatami na konieczne korekty (AT-24–26, AT-28). Dodatkowa obserwacja poza bieżącym zakresem stalk/germ/costalk: historyczna nazwa „fibracja” w AT-07, AT-12 i innych rozdziałach, podczas gdy standard preferuje rozwłóknienie; nie wykonywano automatycznych zamian. Nie sprawdzono jeszcze szkiców poza katalogiem ani wszystkich rozbieżności względem ruchomego ITER6. Nie edytowano źródeł w tej partii: plan lokalny i bieżące przydziały AT-25/26/28 wymagają potwierdzenia przed zapisem. Nie nadawano PASS ani nie zmieniano historycznych odbiorów.

Następny krok: uzgodnić przydziały i wykonać kontekstowe poprawki czterech AT wraz z porównaniem blobów, kontrolą niezmienności etykiet/formuł i lokalnym odbiorem; rozliczyć szkice. Dopiero potem AG (25 rozdziałów) i KAT (50), na końcu sekcja 10 AT-24.

## Partia 3 — korekty AT i lokalna kontrola różnic

Z polecenia kontynuacji wykonano korekty na istniejącej gałęzi naprawczej AT-24, nie na ITER6. Odczyt AGENTS.md i standardów zgodny z poprzednią partią. Sprawdzono gałęzie zawierające „at-” i otwarte PR AT: #33 (AT-22), #35 (AT-23); nie ujawniono równoległego PR dla AT-25, 26, 28. Ich bloby źródłowe przed edycją zgodne z ITER6. Nie przejmowano prac matematycznych tych rozdziałów. Pełny lokalny plan przydziałów nie został odnaleziony; kontrola gałęzi/PR nie wyklucza niezapisanej pracy innej sesji.

| Rozdział | Blob przed | Blob po | Liczba zmienionych wierszy | Ostatni commit źródła |
|---|---|---|---:|---|
| AT-24 | bb625bfefe072f6e70389fa1bc2329bc794a1ee3 | 07273f584cd2d9d0a43f32fa11290bb1b9bba334 | 1 | b6950906ce3c6c66fc91700e2bb71e7a14d63814 |
| AT-25 | 89e5c6ac5430f3c77c58a288a0a9201ca155f6ab | a37426eda4b975747171dcb4ef5792070a367e00 | 23 | 63e03ae1f552939056d78c6cdeff2782c0d59529 |
| AT-26 | 6ccb8de7d7f04eb548a681f8b74a71efe6417dbd | 6c7b799493a4c7fb6d99525820969fb62997bffa | 10 | 466b274037534f95534495623bc92736774a4cc6 |
| AT-28 | 7f75cea7c624e2a44bee44a7596dfff718d6254c | d331bf4a3857ae3859910aaa8422dad02a792ae4 | 36 | 73c78f3cb8df990a533f696884608c4a754a095f |

Łącznie 70 zmienionych wierszy. Odczyt końcowych różnic na czterech aktualnych blobach: liczby wierszy, wyrażenia matematyczne w delimitowanych trybach, polecenia label/ref/eqref/atlasref oraz begin/end zachowane (porównanie statyczne JS, nie produkcyjny resolver). Poprawiono również uzgodnienie rodzaju gramatycznego; podpis normalizacji na źdźbłach i tytuł dotyczący kohomologii włókna Milnora nie utożsamiają różnych obiektów. AT-26 wiersz 649 dotyczy systemu lokalnego, więc pozostawiono „włókno”. Pozostałe kiełki w AT-26 (730, 1291) oraz AT-28 (81, 929) odnoszą się do funkcji lub sekcji. Nie zmieniano formuł, hipotez, przykładów rachunkowych ani historycznych odsyłaczy. AT-24 w 2027 doprecyzowano element źdźbła, nie jego całość. Historyczne dowody odbiorów nie są nadpisywane; lokalna kontrola językowa nie nadaje nowego E3/DG-01. AT-24 zależność AT-28 zmieniła się językowo; uwzględnić przy uzgodnieniu rejestrów i odczycie wpływu.

Katalog new_chapters.json oraz lista drafts global_detail_audit.json nie wskazały ścieżek AT; brak pełnego drzewa repozytorium uniemożliwia wykluczenie niezarejestrowanych szkiców. Przesiewanie 37/37 katalogowych AT zakończone, korekty czterech wskazanych źródeł zapisane. Pozostaje rozliczenie aktualnych rejestrów, zgodności wejść ITER6, ewentualnych szkiców i CI/PDF. Nie uruchomiono pełnego CI ani nie scalono. Następny zakres kontroli odczytowej: AG, następnie KAT. AT-24 sekcja 10 nadal wstrzymana.

## Partia 4 — AG/ALG, wszystkie trzy tomy

Źródło odczytu: ITER6 przypięte do 60000be6ae98496ea10800bc2aa133a7f847986a. Kontrola kandydatów w 25/25 aktywnych pozycjach katalogowych (AG = ALG w odsyłaczach), z oceną kontekstu. Odczyt AGENTS.md i standardów z gałęzi naprawczej, bez zmian względem partii 3. W terminologii geometrii algebraicznej zachować również odrębne **włókno snopa modułów nad ciałem reszt**, tj. M(x)=M_x/m_x M_x, różne od źdźbła M_x; nie zamieniać nazw włókien wiązek, morfizmów ani produktów włóknistych.

| Rozdziały | Wynik |
|---|---|
| AG-00–03 | Brak kandydatów do korekty; AG-03: włókna rozdmuchania. |
| AG-04 | Poprawne rozróżnienie źdźbła i kiełka; włókna rodzin zachowane. |
| AG-05–10 | Włókna geometryczne, wiązki, kiełki funkcji i zbiorów analitycznych; bez zamian. |
| AG-11–15 | Źdźbła snopów i kiełki sekcji używane zgodnie z kontekstem. |
| AG-16 | Włókno snopa nad ciałem reszt zdefiniowane jawnie w wierszach 1987–1988; poprawne, zachowane. |
| AG-17–20 | Włókna rodzin, morfizmów, wiązek; źdźbła w AG-18 poprawne. |
| AG-21 | Wiersz 4994: element pierścienia lokalnego to kiełek funkcji, nie źdźbło. |
| AG-22 | Włókna deformacji; bez zamian. |
| AG-23 | Dziewięć wierszy: nazwy źdźbeł modułów i sprawdzanie własności na źdźbłach. |
| AG-24 | Włókna ilorazów i wiązek; bez zamian. |

Zarejestrowane szkice z global_detail_audit.json na przypiętej ITER6: drafts/pl/algebraic_geometry/22-teoria-deformacji-i-kompleks-kotangensowy.tex (7cf7644591267d4d1a3522cee2bb40dedd7487f8), drafts/pl/algebraic_geometry/24-geometryczna-teoria-niezmiennikow.tex (615c7407e5321976c1b82251fc647e16899b9c45) — 2/2 odczytane, bez koniecznych korekt terminologii snopów. Nie wykluczono szkiców poza rejestrami.

Korekty zapisano na gałęzi naprawczej AT-24 po sprawdzeniu identyczności blobów obu źródeł z bieżącą ITER6. Wyszukanie otwartych PR dla ALG zwróciło PR #36 AP-10; jego lista zmienionych plików obejmuje AG-04/17 i manifesty, nie obejmuje AG-21/23. Tych zakresów AP nie modyfikowano. Brak kompletnego potwierdzenia lokalnych przydziałów — przed integracją wymagana koordynacja z właścicielem AG.

| Rozdział | Blob przed | Blob po | Zmienione wiersze | Commit |
|---|---|---|---|---|
| AG-21 | a662663f7a7bdba2b60d75cf179a439001e70709 | b436194b51bdedff016faf22c5dd432d2bcf4c14 | 4994 | c55af9f060b44f420f6327baddd65a005495eec2 |
| AG-23 | 14095365c42fff688a6d30ab7e2b29fb483f44cb | c809617bf37db38bf32730e57d42e7d8e51aa0ac | 143, 230, 281, 396, 812, 941, 988, 1011, 1024 | 9fbe025d24731b00fb55331268d48f842469e52c |

Lokalna kontrola końcowa 2/2: porównanie aktualnych blobów z przypiętą ITER6 potwierdza identyczną liczbę wierszy, zachowanie wyrażeń matematycznych w delimitowanych trybach, label/ref/eqref/atlasref oraz begin/end. Łącznie 10 zmienionych wierszy, brak pozostałych błędnych wystąpień kiełka w AG-23; bez ponawiania matematyki i nadawania E3/DG-01/DK-01. Nie uruchomiono produkcyjnego resolvera/CI/PDF. Manifesty, rejestry i integracja pozostają otwarte. AG-04/17 wymagają jedynie kontroli terminologii rzeczywistej różnicy po integracji AP-10, nie ponawiania całego audytu.

Pokrycie katalogowe AT+AG: 62/112 (55,36%), AG 25/25 i 2/2 zarejestrowane szkice; łącznie 6 źródeł skorygowanych (80 wierszy). Następnie KAT-00–49 i szkice, przed powrotem do AT-24 sekcji 10.

## Partia 5 — KAT/CAT i podsumowanie kontroli katalogowej

Źródło odczytu: ITER6 przypięte do de07ce8c8cb8dd60ae512a30f3a554d270b13b26. Odczyt AGENTS.md (763afaeca98643e8f8aed77158cfb218cd010b2c), standardu terminologicznego i instrukcji pilotażu. Przesiano 50/50 plików katalogu category_theory, w pięciu partiach po 10 rozdziałów. Oceniono kontekst terminów snopowych; włókna funktorów, odwzorowań, torsorów, iloczyny włókniste i włókna/kowłókna homotopijne zachowano. Długie wyniki dotyczące włókien były miejscami obcięte w wyświetleniu; odczyt źródeł i wyszukiwanie wykonano dla całych plików, dodatkowo osobno wypisano kandydatów źdźbło/kiełek/stalk/germ/costalk w KAT-30–39. Nie jest to audyt wszystkich terminów kategorialnych.

| Zakres | Wynik |
|---|---|
| KAT-00–28 | Brak koniecznych korekt nazw snopowych; włókna odwzorowań i iloczyny włókniste. |
| KAT-29 | Rozróżnienie źdźbła i kiełka poprawne poza niejednoznacznym sformułowaniem w wierszu 347. |
| KAT-30 | Funktor źdźbła i kiełki jako klasy reprezentantów poprawne. |
| KAT-31–46 | Brak kandydatów do zamian nazw snopowych. Włókna funktorów i (ko)włókna homotopijne zachowane. |
| KAT-47–48 | Źdźbła snopów przestrzeni oraz funktor źdźbła poprawne. |
| KAT-49 | Brak kandydatów. |

KAT-29: „wybieramy kiełek $G_x$ przechodzący na $h_x$” zmieniono na „wybieramy kiełek należący do źdźbła $G_x$ i przechodzący na $h_x$”. Blob przed 3d8de4c42ba711ae30bfb99d222ecbb0c37b849d, po 93f65d46aba0695f016c4d66e849018a2b28d6b4; commit c133f3dbb88039d91d041ec7c23093098bad8c39. Potwierdzono identyczność źródła przed zmianą z bieżącą ITER6, brak otwartych PR znalezionych przez osobne zapytania KAT i CAT, odczyt nowego bloba i niezmienność delimitowanych formuł, label/ref/eqref/atlasref oraz begin/end. Zmieniono jeden wiersz. Wyszukanie gałęzi w łącznym wywołaniu nie powiodło się; nie potwierdzono pełnego planu przydziałów. Zmiana pozostaje na gałęzi naprawczej, bez scalenia.

W new_chapters.json (f7b395151d9f8878158e463461859d48b354d8a9) i global_detail_audit.json (b848f2daeb8a07303329206f94b5fe5c420dd52e) brak pozycji szkiców KAT/CAT. Nie wykluczono niezarejestrowanych plików. AG-04/17 na przypiętej ITER6 nadal mają bloby f651403adf7059bb40803f0e6dae53b39d872faf i afa5955de3ffc871b0740060cc713cf8ed5d3ac1, zgodne z partią 4. Po rzeczywistym scaleniu AP-10 sprawdzić wyłącznie ich różnicę.

Łączne pokrycie przesiewania: AT 37/37, AG 25/25, KAT 50/50 = 112/112 (100%), dodatkowo AG 2/2 zarejestrowane szkice. Siedem poprawionych źródeł, 81 zmienionych wierszy, lokalne porównania różnic 7/7. Bez ponawiania matematyki. Nie nadawano statusów formalnych E3/DG-01/DK-01; CI/PDF, rejestry, uzgodnienie przydziałów i centralna integracja pozostają otwarte. Wspólny standard terminologiczny nadal wymaga formalnego dopisania uzgodnionego rozróżnienia (źdźbło, kiełek, koźdźbło; zachowanie włókien geometrycznych i nad ciałem reszt), bez ingerowania w historyczne raporty. Następnie uzgodnić ten zakres i przejść do AT-24 sekcji 10 bez powtarzania odebranego materiału.

## Partia 6 — rozszerzenie na całą Bibliotekę

Dyspozycja użytkownika: objąć również AP, AA, LIE, teorię reprezentacji oraz wszelkie inne skrypty zawierające snopy. Standard globalny docs/pl/standardy_terminologiczne.md rozszerzono o sekcję „Snopy: źdźbła, kiełki i koźdźbła”, commit e97de62709666c34c73a6973a92b65358117e93a, blob 4966d5e7a4f5c1c4df353cb0d8943a78c172129a (na gałęzi naprawczej, bez scalenia). Poprzedni blob identyczny z bieżącą ITER6. Reguła obejmuje również kiełki funkcji i zbiorów, włókna snopów modułów nad ciałem reszt oraz systemów lokalnych w interpretacji włóknowej.

Przypięta ITER6: 158a49424cf655bcea4b7c11fe489878d39323b2. Katalog global_library_inventory.json obejmuje 782 pozycje w 37 działach/tomach. Wyszukiwanie GitHub na domyślnej gałęzi zwróciło 0 wyników dla wszystkich zapytań (snop, snopów, kiełek, kopiełek, kokiełek, costalk, stalk, źdźbło), wobec znanych wystąpień z wcześniejszych partii nie uznano tego za wiarygodny skan ITER6. Zamiast tego odczytano pełne źródła poniższych działów z przypiętego commitu i przesiano wystąpienia snop/źdźb/kieł/kopieł/kokieł/stalk/costalk/germ (pomijając stabilne identyfikatory odsyłaczy).

| Dział | Pozycje | Wynik |
|---|---:|---|
| AP (commutative_algebra) | 9/9 | Brak kandydatów; AP-10 nie występował w tym katalogu. |
| AA (abstract_algebra) | 26/26 | Brak kandydatów. |
| LIE | 27/27 | Brak kandydatów. |
| Teoria reprezentacji | 5/5 | Brak kandydatów. |
| DG | 20/20 | DG-01/02: poprawne kiełki gładkich funkcji, derywacje i reprezentanty. |
| AZ I | 28/28 | Brak kandydatów. |
| DA | 19/19 | DA-17 w. 852, 854, 1421: snop ilorazowy/usnopowienie i snop form; bez błędnych nazw. |
| TG | 26/26 | Brak kandydatów. |
| DT | 26/26 | DT-04 w. 489–491: poprawne określenie snopa dystrybucji. |
| PDE | 33/33 | Brak kandydatów. |

Łącznie 219/219 dodatkowych pozycji odczytanych; brak koniecznych zmian w treści tych rozdziałów. Razem z wcześniejszymi partiami 331/782 pozycji katalogowych (42,33%), na różnych jawnie przypiętych wersjach ITER6/gałęzi naprawczej; nie jest to jeden atomowy skan bieżącego HEAD. Katalog szkiców global_detail_audit.json na 158a4942 zawiera pięć pozycji: dwa wcześniej sprawdzone AG, dwa HA, jeden LA; nie odczytano jeszcze trzech ostatnich. Brak pełnego drzewa repozytorium i dostępu wykonawczego do lokalnego grep oznacza konieczność dalszego przesiewania partiami. Nie nadawano globalnego PASS.

Następny zakres: pozostałe 451 pozycji katalogowych (w pierwszej kolejności logika, teoria modeli, teoria Galois, AM1/AM2, RTPC, HA/FA/OP), pozostałe zarejestrowane szkice oraz nowe AP-10 i inne przyrosty względem przypiętego katalogu. W razie wystąpień rozróżnić snopy, ich źdźbła, kiełki i koźdźbła oraz zachować rzeczywiste włókna; poprawki kontekstowe z kontrolą blobów i uzgodnieniem właścicieli. Bez ponawiania matematyki. Centralna integracja standardu, dotychczasowych siedmiu korekt i rejestrów pozostaje otwarta.

## Partia 7 — teoria Galois i działy logiczne

Przypięte źródła ITER6: `05c82e19fe65d9fb4eb2b77ae368f0d631ec9b2e`, katalog `global_library_inventory.json` blob `97b6f464c2f395bba125198f6468ebd8e706451b`. Katalog nadal zawiera 782 pozycje w 37 działach. Odczytano pełne pliki UTF-8 wskazane przez tablice chapters poniższych działów (dokładne ścieżki i rzeczywiste bloby odtwarzalne z przypiętego commitu), przesiano każdy wiersz pod kątem snop/źdźb/kieł/kopieł/kokieł/stalk/costalk/germ/sheaf, bez stabilnych argumentów etykiet i odsyłaczy. Nie korzystano z indeksu wyszukiwarki GitHub. Większe wywołania przekroczyły limit narzędzia; ponowione mniejsze partie zakończyły się pełnym odczytem wszystkich wskazanych pozycji.

| Dział katalogowy | Odczytane źródła | Trafienia wymagające analizy |
|---|---:|---:|
| galois_theory | 16/16 | 0 |
| model_theory | 16/16 | 0 |
| logic_and_set_theory | 23/23 | 0 |
| metamathematics | 16/16 | 0 |
| nonclassical_logic | 10/10 | 0 |
| Razem | 81/81 | 0 |

Bez korekt źródeł i bez zmian formalnych statusów matematycznych. Skumulowane pokrycie przesiewania: 412/782 (52,69%), 370 pozycji katalogowych pozostaje. Nadal jest to suma odczytów z przypiętych wersji, nie atomowy odbiór najnowszego HEAD; kontrola zmian, szkiców i niekatalogowanych przyrostów pozostaje otwarta. Bez ponawiania matematyki. Następnie AM1, AM2, RTPC, HA, FA, OP i pozostałe nieprzesiane działy; na końcu różnice względem przypiętych wersji oraz szkice. Centralna integracja i bramki techniczne dotychczasowych korekt pozostają otwarte.

## Partia 8 — AM1, AM2 i RTPC

Przypięte źródła ITER6: `0ac7efa4bb1e424d02980cfeed1a0a2a78870aca`, katalog `global_library_inventory.json` blob `97b6f464c2f395bba125198f6468ebd8e706451b` (782 pozycje, 37 działów). Odczytano AGENTS.md i standard terminologiczny z gałęzi naprawczej. Pełne źródła UTF-8 z tablic chapters poniższych działów przesiano w ośmiu partiach (13+12+12, 14+13+13, 15+14), bez korzystania z indeksu wyszukiwania. Wzorzec snop/źdźb/kieł/kopieł/kokieł/stalk/costalk/germ/sheaf, z pominięciem stabilnych argumentów etykiet i odsyłaczy. Ścieżki i rzeczywiste bloby odtwarzalne z przypiętego commitu.

| Dział katalogowy | Odczytane źródła | Trafienia wymagające analizy |
|---|---:|---:|
| mathematical_analysis_i (AM1) | 37/37 | 0 |
| mathematical_analysis_ii (AM2) | 40/40 | 0 |
| extended_differentiation_integration (RTPC) | 29/29 | 0 |
| Razem | 106/106 | 0 |

Bez korekt źródeł, bez dodatkowych audytów matematycznych i bez awansu formalnych statusów. Skumulowane pokrycie przesiewania: 518/782 (66,24%), pozostają 264 pozycje katalogowe. Jest to nadal suma kontroli przypiętych wersji, nie atomowy odbiór bieżącego HEAD. Następnie HA, AF/FA, OP, pozostałe działy oraz szkice i przyrosty; końcowa kontrola zmian i centralna integracja pozostają otwarte.

## Partia 9 — HA, AF, OP i LA

Przypięte źródła ITER6: `a475207d1e87d5cc0a6a2a8457722360a33de2ea`, katalog `global_library_inventory.json` blob `97b6f464c2f395bba125198f6468ebd8e706451b` (782 pozycje). Odczytano AGENTS.md i standardy na gałęzi naprawczej. Pełne źródła UTF-8 z tablic chapters przesiano w siedmiu partiach (13+12, 16, 14+14, 14+14), wzorzec snop/źdźb/kieł/kopieł/kokieł/stalk/costalk/germ/sheaf, pomijając stabilne argumenty etykiet i odsyłaczy. Ścieżki i rzeczywiste bloby odtwarzalne z przypiętego commitu.

| Dział | Odczytane źródła | Trafienia (wiersze) | Konieczne korekty |
|---|---:|---:|---:|
| harmonic_analysis (HA) | 25/25 | 0 | 0 |
| functional_analysis (AF) | 16/16 | 0 | 0 |
| operator_theory (OP) | 28/28 | 5 | 0 |
| linear_algebra (LA) | 28/28 | 4 | 0 |
| Razem | 97/97 | 9 | 0 |

Kontekst trafień potwierdzony: OP-12 blob 5fb054c6df04bd6b96fd71a87e04b7dbb9c8a2f7 w. 102,104,124 — kiełki funkcji holomorficznych w otoczeniu widma; OP-24 blob f00f43cac58153bb659eef778ccb0b0735707f70 w. 1066,1069 — algebra kiełków funkcji w otoczeniu zbioru zwartego, zgodność na wspólnym otoczeniu; LA-28 blob ed91c5e9aff52d813fb42c18e7bd196aa1750c2d w. 373,581,592,1033 — snopy i kohomologia snopa przekrojów holomorficznych w kontekście transformaty Penrose'a. Wszystkie poprawne, bez zmian.

Skumulowane pokrycie przesiewania: 615/782 (78,64%), pozostaje 167 pozycji katalogowych: graph_and_knot_theory 42, control_theory 7, measure_theory 23, geometric_measure_theory 7, probability_volume_i–iv 16+15+17+33, fractional_calculus 5, function_space_geometry 2. Następnie te działy, szkice, przyrosty i uzgodnienie zmian źródeł. Nadal nie jest to atomowy odbiór HEAD. Bez ponawiania matematyki, bez zmian formalnych statusów. Centralna integracja dotychczasowych korekt i standardu pozostaje otwarta.

## Partia 10 — domknięcie przesiewania pozycji katalogowych

Przypięte źródła ITER6: `757760a6901d5ca79a558fb3bdccd5c9189236e1`, katalog `global_library_inventory.json` blob `97b6f464c2f395bba125198f6468ebd8e706451b` (782 pozycje). Odczytano AGENTS.md i standardy na gałęzi naprawczej. Pełne źródła UTF-8 z tablic chapters przesiano w 12 partiach (14+14+14, 14 wspólnie sterowanie/GTM, 12+11, 7 wspólnie rachunek ułamkowy/geometria przestrzeni funkcyjnych, 16+15+17+16+17). Wzorzec snop/źdźb/kieł/kopieł/kokieł/stalk/costalk/germ/sheaf, pomijając stabilne argumenty etykiet i odsyłaczy. Ścieżki i rzeczywiste bloby odtwarzalne z przypiętego commitu.

| Dział | Odczytane źródła | Trafienia (wiersze) | Konieczne korekty |
|---|---:|---:|---:|
| graph_and_knot_theory | 42/42 | 0 | 0 |
| control_theory | 7/7 | 0 | 0 |
| measure_theory | 23/23 | 0 | 0 |
| geometric_measure_theory | 7/7 | 16 | 0 |
| probability_volume_i | 16/16 | 0 | 0 |
| probability_volume_ii | 15/15 | 0 | 0 |
| probability_volume_iii | 17/17 | 0 | 0 |
| probability_volume_iv | 33/33 | 0 | 0 |
| fractional_calculus | 5/5 | 0 | 0 |
| function_space_geometry | 2/2 | 0 | 0 |
| Razem | 167/167 | 16 | 0 |

Kontekst wszystkich trafień GTM-07 (chapters/pl/geometric_measure_theory/07-dzety-od-geometrii-rozniczkowej-do-teorii-miary.tex, blob e8d2e922a4d7c094ad7fd83ac7c9f833b97b3a42) sprawdzony: w. 22,36,37,42,44,48,54,56,66,131,152,167,170,627,1579,1580 — kiełki odwzorowań i przekrojów jako klasy równoważności, pierścień kiełków funkcji gładkich, ideały kiełków, dżety i kiełki holomorficzne. Zgodne ze standardem, bez zmian.

Skumulowane pokrycie przesiewania pozycji katalogowych: 782/782 (100%), 37/37 działów, siedem dotychczas poprawionych źródeł i 81 zmienionych wierszy. Jest to suma kontroli jawnie przypiętych wersji, NIE atomowy odbiór HEAD. Nie nadawano formalnych statusów matematycznych ani globalnego PASS. Otwarte: zarejestrowane i niekatalogowane szkice, przyrosty (w tym AP-10), uzgodnienie zmienionych blobów względem aktualnej ITER6, centralna integracja standardu oraz siedmiu korekt i wymagane bramki techniczne. Bez ponawiania matematyki.

## Partia 11 — drzewo, szkice, przyrosty i uzgodnienie wersji

Przypięta ITER6: `757760a6901d5ca79a558fb3bdccd5c9189236e1`, drzewo `68936b21beacb62b85b0f180e095f8dacd8a6ebc`. Po raz pierwszy pełny odczyt rekurencyjnego drzewa GitHub powiódł się: 8977 wpisów, truncated=false. books.json blob 6346661e73d38fb9cecbd0d02f326c0fef37d6d1 oraz inwentaryzacja 97b6f464c2f395bba125198f6468ebd8e706451b: te same 782 ścieżki, brak przyrostów katalogowych na ITER6. Cztery dodatkowe pliki TeX w supplements/ GTM i teorii miary odczytano 4/4; jedno poprawne wystąpienie „Kiełek odwzorowania” w indeksie GTM.

Przesiano 77/77 plików drafts/pl na pełnym drzewie (AA 3, AG 10, AP 6, AZ I 20, DA 11, LIE 10, LA 8, AM1 8, AM2 1). Każdy odczyt porównano z rzeczywistym blobem drzewa. W rejestrze global_detail_audit.json nadal pięć wpisów szkiców, w tym dwie nieistniejące już ścieżki HA-10 i HA-19; nie oznacza to nieistnienia odpowiadających im rozdziałów kanonicznych. W 23 plikach szkiców blob identyczny z którymś aktywnym plikiem TeX, pozostałe są odrębnymi wersjami. W DA-17 poprawne określenia snopów. W AG-15/16/18/19/24 poprawne wystąpienia źdźbeł, kiełków i rzeczywistych włókien; kontekst włókien AG-16,19,24 potwierdzony. W starszych kopiach AG-21 (wiersz 4994: źdźbło zamiast kiełka), AG-22 (1466–1467: łodygi), AG-23 (9 wierszy błędnych nazw źdźbeł) wykryto rozbieżności względem ustalonej terminologii. Nie zmieniano tych starszych kopii: potrzebne rozliczenie ich statusu archiwalnego i właściciela, aby nie nadpisać historycznych dowodów. Kanoniczne AG-21/23 już poprawione na gałęzi naprawczej.

Nowa korekta kanonicznego ALG-22: `chapters/pl/algebraic_geometry/22-teoria-deformacji-i-kompleks-kotangensowy.tex`, zgodność bloba przed na ITER6 i gałęzi naprawczej eadcf2bc22b3cd529554f3e3d3ebe99c9d060a31, po 944384974fb721fbfce40cb7649ba116220d705e, commit 5a47375941a6c960f24536bc12fff963db284c5e. Wiersze 1473–1474: „na łodygach” → „na źdźbłach”, „łodygą” → „źdźbłem”. Porównanie całych źródeł po normalizacji dokładnie tych dwóch podstawień i ponowny odczyt po zapisie potwierdziły brak innych różnic. Odczyt planu ALG i otwartych PR nie wykazał migracji AP w ALG-22; centralne uzgodnienie właścicieli nadal wymagane. Wzorzec dotychczasowych kontroli nie obejmował rdzenia łodyg, więc nie należy traktować 782/782 jako dowodu wykluczenia tej nazwy. Uzupełniono standard o wykluczenie „łodyga” w znaczeniu stalk, commit 8f8a219edfd1876fd8effea86071ead8226d6e40, blob 9f14f993015d542eb24efc30e6487b547487bcd9. Następnie celowany przesiew tego wariantu, bez powtarzania dotychczasowych kontroli matematycznych.

AP-10: PR #36 nadal open, mergeable=true, head 499f9e608bb5cee686cc9b7e2a49a76f8c5fd30f. Nowe źródło 17fcd41efc20f5a780647e71a12645988d8180f6 odczytano w całości bez trafień rozszerzonego wzorca. Lista różnic źródłowych AA-13, ALG-04, ALG-17 nie zawiera zmian szukanej terminologii w dostępnych patchach. Po scaleniu sprawdzić zgodność tego wejścia, nie ponawiać całego rozdziału.

Porównanie pełnych drzew przypiętych wersji z bieżącą migawką ITER6: AG 25/25, KAT 50/50, partia 6 219/219, partia 7 81/81, partia 8 106/106, partia 9 97/97 — zero różnic ścieżek i blobów (578/578). Partia 10: ta sama migawka 167/167. AT: między drzewem 0313727f2cae28daffd0bfba6ef9daa3eae83582 a ITER6 różni się wyłącznie AT-24 (bb625bf... kontra b74964d9431599d1ecb099008f9256be9dcebc09); AT-25/26/28 mają w gałęzi naprawczej dokładnie zapisane wcześniej poprawione bloby. Nie traktować całej gałęzi AT-24 jako czysto terminologicznej — zawiera niezakończony zakres matematyczny. Przy centralnej integracji wyizolować korekty leksykalne i nie scalać przedwcześnie AT-24. Pozostałe źródła i rejestry bez nadpisywania równoległych zmian.

Stan: 8 poprawionych kanonicznych rozdziałów, 83 wiersze, żadnego nowego audytu matematycznego. Otwarte: dodatkowy przesiew wariantu łodyga, rozliczenie starszych szkiców AG-21/22/23 i dwóch nieistniejących ścieżek HA w rejestrze, końcowe uzgodnienie AT-00–06 z pierwszą partią i AT-24, manifesty i rejestry na aktualnym kandydacie, bramki CI/PDF/resolver i centralna integracja. Bez globalnego PASS.
