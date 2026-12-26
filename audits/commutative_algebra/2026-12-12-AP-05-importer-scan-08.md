# AP-05 — wykonawczy skan importerów, partia 8

AP-owner; wyłącznie szkic i dokumentacja. AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1, plan 865270fc429566409add846f89c2915356e544d2. Przypięto ITER6 d998e5dd4e2895075792f4a6a51b683a08e02b60, kandydata AP-01–04 e385eb49148013ee58d797021e7ddf6482a86f36. Drzewo ITER6 4a216c62971320d0279701caf14c618f9c792089, pełne (truncated=false). Próba dużych partii API przekroczyła limit wywołań; odczyt 16 rozdziałów AA na przypiętej rewizji potwierdził tylko 2 definicje w AA-13. Zamiast niekompletnego skanu uruchomiono tymczasowy workflow wyłącznie na gałęzi szkicu AP-05: .github/workflows/ap05-importer-scan.yml, commit a57ec863d6310cf3d506ebf45aa7b94379a4dee2, uprawnienie contents:read, dwa checkouty dokładnych SHA. Workflow 48995749730, job 150700407747, status completed/success, kroki checkout i skan success. Nie jest to CI kompilacyjne ani produkcyjny resolver. Wrapper wykluczyć z przyszłej integracji.

Metoda: git ls-files oraz git grep -n -I -F -e aa:tw:noether-finite-presentation -e aa:prz:noether-finite-presentation-z6 na wszystkich śledzonych plikach tekstowych; status grep 0/1 sprawdzony, dekodowanie UTF-8 strict, zweryfikowane rzeczywiste SHA, wszystkie ścieżki katalogu obecne. Odczyt logu AP05_SUMMARY/MATCH. Wynik:

| Licznik | ITER6 | Kandydat |
|---|---:|---:|
| śledzone pliki (zakres skanu tekstowego; binarne pominięte przez -I) | 7832 | 7845 |
| aktywne rozdziały katalogu | 735 | 739 |
| wszystkie tex w chapters/pl | 739 | 743 |
| definicje etykiet w aktywnym AA-13 | 2 | 2 |
| przychodzące jawne odsyłacze w aktywnych źródłach | 0 | 0 |
| definicje w archiwum sources | 0 | 2 |
| wiersze z trafieniami w testach | 0 | 1 |
| pozostałe wiersze (historyczne audyty) | 10 | 13 |

Cztery pliki poza katalogiem na obu migawkach to indeks definicji i twierdzeń oraz spis oznaczeń w supplements ME i GMT. Brak trafień w tych plikach. Brak trafień w masterach, produkcyjnej konfiguracji aliasów, katalogu, rejestrach i innych aktywnych źródłach. Literalny skan obu etykiet obejmuje także kwalifikowane klucze i prefiksy xr-hyper; nie jest testem dynamicznego resolvera. 12 oraz 18 wierszy trafień odpowiednio (nie liczba wystąpień etykiet; część wierszy ma obie). Historyczne trafienia: audyty AA (graf 04 i reference-graph 01–13), AP (inventory-01, migration-map-AA-12-14, ownership-boundaries-12, a na kandydacie dodatkowo AT-DG-handoff i source-and-proof-map-01). Pozostawić bez zmian. Archiwum kandydata sources/pl/commutative_algebra_migration_archive/AA-13-pierscienie-noetherowskie-i-twierdzenie-hilberta.tex zawiera obie definicje w w.230/258; zachować, nie włączać do aktywnego katalogu. Dodatkowo zachować dowód migracji aktualnego bloba ca00bd4.

## Plan atomowy — doprecyzowanie

Źródło AA-13 kandydata ca00bd4408ffab1bc6a388b72d408a49b68c25e4: granice sekcji skończonych prezentacji w.13–62, twierdzenie i proof w.14–40, przykład w.42–60. Zachować sekcję od w.63 (trzy etykiety ideałów pierwotnych do AP-10, nieobjęte przydziałem). Dostosować wyłącznie kontekst nagłówka i w.1–12, dodać lekturowy atlasref AP-05, nie zmieniać matematyki pozostałej sekcji. AP-05 9b05af4047daade14e3c5a890155e852d4085e8a odebrany 2+1, 13 etykiet, 8 proof, 1 historyczny przykład. Nie powtarzać odbiorów.

Test tools/tests/test_abstract_algebra_ch13.py (1d8ae928e593b59503e805d69c6828eafe6e961d): w.8–12 dołączyć AP05_SRC/TXT, w.16–26 rozdzielić 21 historycznych etykiet na 16 AP-03 + 2 AP-05 + 3 AA-13, kontrola unikatowości łącznego źródła, w.28–39 lokalne ref i środowiska dla AP-05 oraz liczby proof AP-03 12, AP-05 8, AA-13 1 (po wycięciu jednego). W.45–47 kontrola relacji im A=ker varphi wskazuje AP05_TXT. W.100–102 istniejące testy liczbowe Z/6Z pozostają. Pozostałe testy zachować. application/tests/test_ap_migration.py (9792991ef975e2e33fc8f19836092aaaf4ad882a): w.24 jawnie uwzględnić AA-13 w skanie właścicieli, w.35 liczba rozdziałów 5 po aktywacji; zachować 93/82 z AP-01–04, dodać osobny test dwóch bezpośrednich aliasów AP-05. W projekcie JSON z partii 7 zapisano te szczegóły i dowody skanu (commit 46a77c24ca707540e0ad6b7f78427a1050d36444, blob 3253c88e986bbc7b1088bdffa9cc617ffba4972d). Brak potrzebnych źródłowych aliasów na tych migawkach, ponownie sprawdzić zmienione pliki po integracji. Master, katalog, manifesty AA/AP, cztery rejestry i testy zgodnie z projektem; nie wykonywać przed przekazaniem AA-13 i odbiorem AP-01–04.

## Stan

Pełny skan wykonany dla dwóch dokładnych rewizji. Ograniczenia: binarne pliki poza skanem tekstowym, brak resolvera dynamicznego i aktualnego CI/PDF, brak potwierdzenia aktualnej integracji AP-01–04. Nie modyfikowano źródła AP-05 ani aktywnych plików. Przydział dwóch odroczonych bloków AA-13 wymaga jawnego potwierdzenia; obecna zgoda obejmuje szkic i przygotowanie migracji. Następnie uzgodnić to ograniczone przekazanie i aktualną bazę AP-01–04; wykonać przyrostową kontrolę nowych zmian, potem atomowy kandydat, bez ponawiania matematyki. Nie włączać tymczasowego workflow skanu do produkcji.
