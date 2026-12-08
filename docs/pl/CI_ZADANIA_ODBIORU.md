# Żądania odbioru CI — pilotaż ALG, AT, DT, FA, ME i PDE

Mechanizm dotyczy 144 workflow ALG, AT, DT, FA, ME i PDE na gałęzi przygotowawczej, nie całej biblioteki. Nie jest aktywny na gałęzi roboczej przed scaleniem. Nie zastępuje obowiązkowych bramek z AGENTS.md.

Po odebraniu zakresu uruchom właściwy workflow ręcznie na dokładnym refie albo utwórz pojedynczy commit zmieniający tylko .github/ci-requests/<nazwa-workflow-bez-yml>.json. Przykład treści (SHA przykładowy, zastąpić rzeczywistym bieżącym HEAD):

```json
{
  "workflow": "algebraic-geometry-ch24",
  "reviewed_sha": "0123456789abcdef0123456789abcdef01234567",
  "scope": "ALG-24",
  "reason": "Odbiór techniczny po zakończeniu audytu matematycznego"
}
```

Wymagania: dokładnie jeden zmieniony znacznik, jeden commit bez merge, reviewed_sha równy jego jedynemu rodzicowi i SHA przed pushem. Nie łącz żądania ze zmianami raportów, źródeł, innych znaczników ani rejestrów. Nie używaj fikcyjnego SHA. Przy kolizji z równoległą pracą sprawdź nowy HEAD, zależności i dopiero wtedy ponów. Nie usuwaj znacznika jako sposobu uruchomienia. Zwykłe pushe zmian zależności nie muszą posiadać znacznika; historyczny znacznik nie jest wtedy ponownie interpretowany.

Walidator wykonuje się po checkout i przed istniejącymi zadaniami na push. Sprawdza rzeczywisty SHA, różnicę drzew, rodzica commitu, format JSON i zgodność celu. Przy braku poprzedniego commitu w płytkim checkout pobiera tylko wskazany przez zdarzenie SHA; błąd pobrania zamyka bramkę. Dla workflow_dispatch obowiązuje zwykła identyfikacja SHA przebiegu, bez znacznika. Pole scope jest deklaracją, a nie dowodem pokrycia. PASS żądania nie nadaje E3/DG-01 ani nie oznacza PASS kompilacji. Po przebiegu nadal sprawdź właściwy zakres, artefakty i aktualność wejść.

Testy: python3 tools/test_ci_requests.py -v oraz python3 tools/test_ci_routing.py -v. Drugi test obejmuje wyłącznie statyczny kontrakt 144 workflow ALG, AT, DT, FA, ME i PDE, nie symuluje wszystkich zdarzeń GitHub Actions, w szczególności limitów plików w filtrach push. Wykonawcze próby pozytywne i negatywne pozostają wymagane. Wciąż istnieją inne szerokie workflow (w tym aplikacji), które mogą się uruchomić przy zmianach źródeł.


W AT zachowano kontekst kompilacyjny i dotychczasowe testy (15 par rozdziałów i odbiór globalny). Workflow preflight renumeracji pozostaje niezależną bramką automatyczną. Odsyłacze między skryptami i wskazane zależności DG pozostają wyzwalaczami odpowiednich kontroli. Bezpośrednie zmiany preambuł osadzonych w books/pl oraz zmiany strukturalne katalogu nadal wymagają wcześniejszego odbioru zgodnie z AGENTS.md §6; sam statyczny kontrakt filtrów nie potwierdza jeszcze automatycznej klasyfikacji tych zmian. Przed scaleniem należy uszczelnić tę ścieżkę.

Klasyfikator zmian strukturalnych ALG/AT uruchamia się jako lekka bramka przy zmianach rozdziałów, dokumentów książek lub katalogu. Zwykła edycja i potwierdzony dopisek na końcu listy rozdziałów (nowy plik, zgodny katalog, bez innych zmian dokumentu książki) nie wywołują pełnego CI. Usunięcia i zmiany kolejności, preambuły, metadanych i pozostałe zmiany dokumentu książki uruchamiają odpowiedni globalny workflow jako zadanie zależne. Błąd klasyfikatora blokuje odbiór; nie jest dowodem braku ryzyka. Rozwiązanie dotyczy tylko ALG/AT i wymaga prób wykonawczych. Zmiany wspólnych plików nadal uruchamiają istniejące bramki. Możliwe jest zdublowanie globalnego CI, gdy ten sam push zmienia również wspólne zależności; nie usuwano zabezpieczeń w tym etapie.

Rozszerzenie: 26 rozdziałowych workflow DT i 16 aktualnie aktywnych rozdziałów FA oraz pełny odbiór FA/DT/HA. Historyczne workflow AF14–16, AF29–33 (w tym 15A/15B) dotyczą materiału przeniesionego i pozostają na późniejszy etap. Ochrona szerokich zależności DT od FA i pozostałych skryptów pozostaje celowo zachowana; zwykła edycja FA nadal może wyzwolić DT, podobnie automatyczny audyt integracji DT/HA pozostaje bez zmian. Klasyfikator obejmuje DT i FA; dodanie wpisu z dodatkową zmianą licznika w dokumencie książki jest konserwatywnie zmianą strukturalną. Przebiegi pozytywny 48026877748, negatywny 48027189659 (niezgodny rodzic), ponowny pozytywny 48027401168 potwierdziły rzeczywiste zdarzenia push znacznika na gałęzi przygotowawczej. Odbiór produkcyjnego routingu globalnych kompilacji pozostaje otwarty.

Rozszerzenie ME/PDE: 23 aktywne rozdziały ME, globalny odbiór ME, 33 rozdziały PDE i globalny odbiór PDE. Zachowano dotychczasowe zadania, testy i artefakty; zachowano bezpośrednio wskazane zewnętrzne zależności oraz wyzwalacze zmian narzędzi i testów. Wyjątki: siedem historycznych workflow ME24–30 należy obecnie do GMT, a specjalna bramka LII ME15 wymaga osobnego odczytu. Nie objęto ich migracją. Nie izolowano kosztownych kompilacji kontekstu ani nie zmieniano polityki concurrency. Na aktualnej gałęzi roboczej istnieje osiem równolegle zmienionych workflow AT, których uzgodnienie jest obowiązkowe przed scaleniem. Nie przypisuj wyniku kontraktu gałęzi przygotowawczej do zmienionej gałęzi roboczej. Wykonawczy test routingu produkcyjnych globalnych kompilacji nadal otwarty.

Uzgodnienie po renumeracji AT: historyczne nazwy plików workflow AT17–18, AT19–20, ..., AT29–30 odpowiadają teraz rzeczywistym parom AT18–19, AT20–21, ..., AT30–31. Zakres ustala się z aktualnego zadania, nie z nazwy znacznika. Nowy AT17 (widma) nie ma w tej migracji osobnego izolowanego workflow; należy korzystać z aktualnych dowodów odbioru i odpowiedniego globalnego CI, aż do wydzielenia osobnej bramki. Zachowano oryginalne testy, artefakty i trzy nowe workflow migracji/resolvera. Osobny wrapper algebraic-topology-global-staging.yml zachowuje automatyczne wyzwalacze globalnego audytu na at-17-renumbering-staging. Dotychczasowy workflow globalny zachowuje ręczne wywołanie oraz wywołanie przez router. Wymaga to wykonawczego odbioru po integracji; test statyczny nie dowodzi wykonania kompilacji.
