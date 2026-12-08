# Żądania odbioru CI — pilotaż ALG i AT

Mechanizm dotyczy 43 workflow ALG i AT na gałęzi przygotowawczej, nie całej biblioteki. Nie jest aktywny na gałęzi roboczej przed scaleniem. Nie zastępuje obowiązkowych bramek z AGENTS.md.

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

Testy: python3 tools/test_ci_requests.py -v oraz python3 tools/test_ci_routing.py -v. Drugi test obejmuje wyłącznie statyczny kontrakt 43 workflow ALG i AT, nie symuluje wszystkich zdarzeń GitHub Actions, w szczególności limitów plików w filtrach push. Wykonawcze próby pozytywne i negatywne pozostają wymagane. Wciąż istnieją inne szerokie workflow (w tym aplikacji), które mogą się uruchomić przy zmianach źródeł.


W AT zachowano kontekst kompilacyjny i dotychczasowe testy (15 par rozdziałów i odbiór globalny). Workflow preflight renumeracji pozostaje niezależną bramką automatyczną. Odsyłacze między skryptami i wskazane zależności DG pozostają wyzwalaczami odpowiednich kontroli. Bezpośrednie zmiany preambuł osadzonych w books/pl oraz zmiany strukturalne katalogu nadal wymagają wcześniejszego odbioru zgodnie z AGENTS.md §6; sam statyczny kontrakt filtrów nie potwierdza jeszcze automatycznej klasyfikacji tych zmian. Przed scaleniem należy uszczelnić tę ścieżkę.

Klasyfikator zmian strukturalnych ALG/AT uruchamia się jako lekka bramka przy zmianach rozdziałów, dokumentów książek lub katalogu. Zwykła edycja i potwierdzony dopisek na końcu listy rozdziałów (nowy plik, zgodny katalog, bez innych zmian dokumentu książki) nie wywołują pełnego CI. Usunięcia i zmiany kolejności, preambuły, metadanych i pozostałe zmiany dokumentu książki uruchamiają odpowiedni globalny workflow jako zadanie zależne. Błąd klasyfikatora blokuje odbiór; nie jest dowodem braku ryzyka. Rozwiązanie dotyczy tylko ALG/AT i wymaga prób wykonawczych. Zmiany wspólnych plików nadal uruchamiają istniejące bramki. Możliwe jest zdublowanie globalnego CI, gdy ten sam push zmienia również wspólne zależności; nie usuwano zabezpieczeń w tym etapie.
