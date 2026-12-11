# AP-01–04 — kontrola przedmigracyjna, partia 1 i szkice robocze

AP-owner; migawka f8d5479f87e57bda01234723b43c84175e6f0e05. 739 plików chapters/pl/**/*.tex. Skan leksykalny 20/739 (AA-01–19, KAT-09), 93 etykiety źródłowe z raportu preflight, makra atlasref/ref/eqref/autoref/pageref/cref/Cref, bez weryfikacji semantycznej resolvera. 25 wystąpień: AA-12 6, AA-13 6, AA-14 11, KAT-09 2. Pozostałe 16 odczytanych źródeł bez trafień. KAT-09 w.154 AA-12::aa:tw:localization-universal i ALG-04::tw:loc-up → jeden cel AP-02. Nie przesądzano o pozostałych 719 plikach. Nie oznaczano globalnego skanu jako zakończonego.

14 sprawdzonych plików technicznych: books/pl/{abstract_algebra,algebraic_geometry,algebraic_geometry_volume_ii,algebraic_geometry_volume_iii,differential_algebra}.tex; application/tests/test_{abstract_algebra_advanced_graph,abstract_algebra_geometry_category_graph,algebraic_geometry_graph,api_qualified_migrations,included_labels,label_registry}.py; tools/tests/test_abstract_algebra_ch{12,13,14}.py. AA master w.145–147; DA master w.18 externaldocument[AA-]{abstract_algebra}; test AA/ALG/KAT w.22–30, ALG graph w.23–231 (13 trafień), label registry w.64–69; testy rozdziałowe zależą od ścieżek źródłowych. Przy aktywacji zachować matematyczne regresje, zaktualizować oczekiwane cele grafu i zweryfikować zarówno importy LaTeX jak i aliasy aplikacji. Nie uruchomiono testów.

## Szkice nieaktywne

- AP-01: 01-idealy-pierwiastniki-i-spektrum.tex, 349 wierszy, 13 etykiet kanonicznych, brak powtórzeń i niezbilansowanych środowisk w kontroli leksykalnej.
- AP-02: 02-lokalizacja-pierscieni-i-modulow.tex, 832 wierszy, 23 etykiet kanonicznych, brak powtórzeń i niezbilansowanych środowisk w kontroli leksykalnej.
- AP-03: 03-noetherowskosc-i-twierdzenie-hilberta.tex, 591 wierszy, 21 etykiet kanonicznych, brak powtórzeń i niezbilansowanych środowisk w kontroli leksykalnej.
- AP-04: 04-pierscienie-artinowskie-lokalne-i-lemat-nakayamy.tex, 750 wierszy, 25 etykiet kanonicznych, brak powtórzeń i niezbilansowanych środowisk w kontroli leksykalnej.

Źródła i bloby (kolejność):
- chapters/pl/abstract_algebra/12-pierwiastniki-idealow-i-lokalizacja-pierscieni.tex: 4f9f42bcdb3a30bd310e38232a8977f7b9a58f7e
- chapters/pl/abstract_algebra/13-pierscienie-noetherowskie-i-twierdzenie-hilberta.tex: 8745f0b833ee65bba44655ce8f905f966d85a425
- chapters/pl/abstract_algebra/14-pierscienie-artinowskie-lokalne-i-lemat-nakayamy.tex: d84ca5e5115dc8455d5a306845e085b260f85e7e
- chapters/pl/abstract_algebra/23-wymiar-krulla-i-lancuchy-idealow-pierwszych.tex: c9487f8c6e9945cf403329eded4de3bfe7cf4785
- chapters/pl/algebraic_geometry/00-teoria-pierscieni-od-arytmetyki-do-geometrii-rownan.tex: 5da4153f9802f312fe4c2dc03408e3f5863beace
- chapters/pl/algebraic_geometry/01-geometria-afiniczna-rownania-idealy-i-twierdzenie-hilberta-o-z.tex: 4ec44141b30fb14f5920038d2b1f2737068cef99
- chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex: ae439f8c70f08db07b339bf94118b71202a7ca52

Zakres: AP-01 AA-12 9–273,275–283 i ALG-00 1034–1062 (zastąpiono powtórzony dowód wnioskiem), ALG-04 1793–1848 (dowód przez wcześniejszy wynik o przecięciu pierwszych); AP-02 AA-12 285–860, AA-23 176–244 (porządek i iloraz), ALG-04 405–444, 4570–4618 (adaptacja algebraiczna), 4703–4789 (kompleks); AP-03 AA-12 861–949, AA-13 7–228/277–455 bez powtórzonej definicji, ALG-01 589–629/1110–1129, ALG-04 469–472/486–519; AP-04 AA-14 cały rozdział. Historyczne etykiety niekanoniczne oczekują na bezpośrednie aliasy. AA-13 229–276 i 456–528 pozostają kolejką dalszych AP. Nie dodano nowych przykładów; nie ruszono aktywnych AA/ALG ani katalogu.

Otwarte: globalny skan 719 źródeł oraz pozostałych importerów/testów, niejawne zależności, kontrola aliasów, ujednolicenie odsyłaczy i kontekstu (w tym AA-09/11/16/19), dokładny odczyt zmodyfikowanych dowodów, lokalizacja modułu (dobre określenie działań), przypadek 0∈S i pełna zgodność odpowiedniości z ALG, algebraiczne ograniczenia w kompleksie, importy makr i zgodność zakresów. Szkice nie stanowią dowodu DK-01/E3/DG-01/CI/PDF. Przed aktywacją uzgodnić własność AA/ALG, wykonać kontrolę źródeł i aliasów oraz atomowe przeniesienie bez duplikatów. Nie powtarzać niezmienionych odbiorów.

Zapis oparto na nowszej głowie 378c23a29c690903e848fca7b0a8c9f14ed531ee, po porównaniu zmian z migawką źródłową; brak zmian w plikach AP i źródłach migracji. Wyniki skanu dotyczą wyłącznie migawki f8d5479f87e57bda01234723b43c84175e6f0e05.
