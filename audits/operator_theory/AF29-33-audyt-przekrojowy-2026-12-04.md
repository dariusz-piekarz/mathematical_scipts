# AF29–33 — audyt przekrojowy migracji, 04.12.2026

Przypięta rewizja inwentaryzacji: f68b72f4b871fe6547f11425c710f5741ccd7e8a. Odbiór rozdziałowy OP01–15 zapisany w dotychczasowych raportach. Niniejszy raport nie zastępuje globalnego certyfikatu aplikacji.

| Źródło | Etykiety archiwum | Aliasy | Cele |
| --- | ---: | ---: | --- |
| AF29 | 23 | 23 | OP04/05/06 |
| AF30 | 16 | 16 | OP05/09/11 |
| AF31 | 19 | 19 | AM2-07, OP09/10/12/13 |
| AF32 | 16 | 16 | OP02/03/13/14 |
| AF33 | 15 | 15 | OP07/08/15 |
| Razem | 89 | 89 | 15 plików docelowych |

Każdy z pięciu blobów archiwalnych jest identyczny z source_blob w rejestrze. Etykiety archiwum dokładnie odpowiadają starym etykietom aliasów, bez duplikatów. Każdy z 89 celów występuje dokładnie raz w przypisanym pliku docelowym. Każdy kwalifikowany klucz aliasu występuje dokładnie raz w ALIASY_PO_SCALENIACH.json, z właściwym celem. Trzy współdzielone niekwalifikowane etykiety AF31 pozostają w AM2-07 zgodnie z rejestrem. Wszystkie cele są zarejestrowane w catalog/books.json, wszystkie stare aktywne pliki fizycznie nie istnieją i archiwa nie są zarejestrowane. Na rewizji inwentaryzacji katalog zawierał 703 ścieżki rozdziałów. Na bieżącej gałęzi ponownie sprawdzono brak zmian źródeł OP, archiwów, rejestrów migracji, konfiguracji aliasów, AM2-07 i plików głównych AF/OP względem rewizji inwentaryzacji. Pliki główne AF (16 aktywnych jednostek) i OP (28) zawierają odpowiednie listy rozdziałów, nie importują wycofanych źródeł AF29–33 ani archiwów.

Pokrycie matematyczne: raporty rozdziałowe OP01–15 i raporty rozbudowy dokumentują porównania materiału archiwalnego. AF29: zwartość, kryteria, ideały, norma istotna, Hilbert–Schmidt. AF30: Fredholm, indeks, alternatywa, Riesz–Schauder. AF31: algebry Banacha i Neumann w AM2-07, widmo, rachunek holomorficzny, charaktery i C* w OP. AF32: klasy operatorów, rozkład polarny, ciągły i borelowski rachunek, miary spektralne. AF33: dziedziny, sprzężenie, rozszerzenia samosprzężone, twierdzenie spektralne i Stone. Zależności CA/SCV pozostają otwarte zgodnie z planem 30f67f9.

Dowód CI konsumentów: odczyt logu job 144962505905, run 47309663522, rewizja 11ee33e67b884275c8f11e0470495ed37a817116 (wcześniejsza od rewizji inwentaryzacji). Wszystkie cztery testy inwentaryzacji AF29, AF30, AF31, AF32/33 przeszły, podobnie test_operator_cross_volume_links (19 wymaganych odsyłaczy i graf) oraz pięć testów test_api_qualified_migrations. To dowód na tej rewizji, nie nowy lokalny przebieg na f68b72f.

Pełna suita na 11ee33e: 1361 testów, 2 FAIL, 12 SKIP. Jeden FAIL związany z OP13: test_operator_theory_thirteenth_chapter_references oczekiwał starej etykiety AM2-12::ma2:thm:approx-stone-weierstrass. Aktualne źródło OP13 wskazuje AM2-12::ma2:thm:approx-stone-complex; sprawdzono treść twierdzenia AM2-12 i zgodność hipotez. Poprawiono dokładnie oczekiwaną etykietę w application/tests/test_latex_parser.py, commit 339d5581d467690fbdd23a63719c04e11fc83dcc. Nie usunięto asercji i nie zmieniono źródła OP13. CI aplikacji dla poprawki 47311374669 było pending w chwili kontroli. Drugi FAIL dotyczył rejestru wykresów AM2 (test_registered_plots_belong_to_current_canonical_chapters), pozostawiono innemu wątkowi naprawczemu; reader-ui także zakończony failure na 11ee33e, bez odbioru przeglądarkowego w tym audycie.

Wniosek: inwentaryzacja statyczna AF29–33 PASS, 89/89; historyczne testy konsumentów PASS na wskazanej rewizji, wykryta regresja oczekiwania OP13 naprawiona, ponowne CI oczekuje. Nie zmieniano statusów active_pending_validation AF31–33, dopóki brak potwierdzenia po poprawce. AF29/30 zachowują status active. Nie uruchomiono lokalnej kompilacji ani całej suity lokalnie. Następny etap: weryfikacja nowego CI, formalne domknięcie statusów migracji po pozytywnych wynikach, następnie OP16.
