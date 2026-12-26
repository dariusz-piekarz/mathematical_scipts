# AT-26 — przekazanie do odbioru technicznego (13.12.2026)

Przydział 7ef1dbf, gałąź repair/at-26-dk01-2026-12-13. Źródło końcowe: commit d0a52073760790ee5a0885df715e69d0490e2f1a, blob d47be09233a2418a096b58ab311832730df2d345. Plan domknięcia: 4cc0742158ca05c7019738c9375c58209ead118f. Matematyka DK-01 zakończona: 12/12 sekcji, 13/13 proof (w tym statusy), 9/9 przykładów, 27/27 różnych celów odsyłaczy źródłowo; zachowano historyczne E3/DG-01. Nie zmieniano ponownie źródła.

## Rozliczenie wizualizacji — korekta wcześniejszej diagnozy

Historyczny raport 2026-12-07-AT-25-technical-acceptance.md (blob raportu 568a49062fe264310c74e8655cd1a1e8b34285d8, historyczny numer rozdziału) wprost identyfikuje oba napisy HTML jako identyfikatory fabryk JS, a nie fizyczne pliki LaTeX. Potwierdzono aktualnie na źródłach:
- application/frontend/preview.js, blob 75749bb0e79ddb212eb218ff75a3f8769eedc85e: jawne rozpoznawanie obu texttt w AT-26, mapowanie modułu na oba ID i tytuły. Na ITER6 blob 98c900d559421466defeb0c799ca49c44b37009c, odpowiednie wpisy identyczne.
- application/frontend/plots/at-figures.js, blob 1e94e9c1c126f36f47aa9a33a77eb51cf9922921 na obu gałęziach: obie fabryki istnieją. Pierwsza generuje projekcję (Re z, Im z - Im w, Re w) modelu zw=t w jednostkowym polidysku, t od 0 do 0,9, cykl o promieniu sqrt(t), dla t=0 dwie składowe. Druga generuje punkty z^m=t przy |t|=1, m od 2 do 6, kąt od 0 do 360 stopni; po pełnym obrocie indeks j przechodzi w j+1 modulo m.
- application/tests/test_at_interactive_figures_25_30.py, blob eb04ced5a8a946f1210b2f0203bcfad145a9d679 na obu gałęziach: testy rejestracji oraz danych skrajnych fabryk. Historyczny przebieg 2/2 PASS na a1fb4a62 jest dowodem historycznym, nie nowym testem aktualnego kandydata.

Wcześniejsza klasyfikacja braku samodzielnych HTML jako defektu była błędna. Oba zgłoszenia z sekcji 8–9 zamknięte jako poprawne odwołania do fabryk; zachowano identyfikatory i etykiety, nie generowano zbędnych plików. Ręczny odbiór przeglądarkowy oraz aktualny PDF nadal otwarte. Nie deklarowano uruchomienia testu JS na obecnym refie.

## Odbiór dostępny i ograniczenie wykonawcze

Dwa wykonane przebiegi terminologiczne na końcowym commicie źródłowym d0a5207: 49166963866 success (grading/highest-weight), 49166963853 success (sequential compactness). Statyczna kontrola 18/18 etykiet, 27/27 różnych celów odsyłaczy, środowisk, zakresu i niezmienionego listingu zakończona. Nie jest to wykonawczy resolver ani PASS CI/PDF.

Najmniejsza właściwa kompilacja to .github/workflows/algebraic-topology-audit-ch25-26.yml (blob 6a65249a2b1bdf24f2c3b3d9da8d5dd24e05c3e9), po renumeracji rzeczywisty zakres AT-26–27 z kontekstem AT-01–27. Workflow uruchamia się przez push znacznika tylko na ITER6 albo ręczny workflow_dispatch. Dostępny konektor umożliwia odczyt przebiegów, ale nie dispatch nowego workflow; nie tworzono znacznika na gałęzi, która go nie obsługuje. Nie uruchomiono tej kompilacji, nie ma nowego artefaktu do odbioru PDF. Wspólny resolver i CI należy wykonać na przypiętym kandydacie centralnym, bez ponawiania matematyki.

## Uzgodnienie zakresu z ITER6

Porównano ITER6 na fa461fd1f3a3e392cf786c8e5300458450773f1f i gałąź naprawczą. Wszystkie 10 bezpośrednio sprawdzanych zależności matematycznych (KAT-24/25, DG-03, AT-09/11/12/24/25/27, GA-14) identyczne. Wśród 29 plików kontekstu kompilacyjnego (AT-01–27, master książki, styl listingu) jedyną różnicą jest naprawiany AT-26. Źródło AT-26 w ITER6 nadal 6ccb8de7d7f04eb548a681f8b74a71efe6417dbd. Plan ITER6 identyczny z bazą rozgałęzienia 5a1d427e37b43bd8893836bd9c7d7242b7218298, gałąź dopisuje wpisy AT-26. Nie nadpisano żadnego innego rozdziału.

Historyczny odbiór po renumeracji: dawny AT-25, walidowany commit 744360a52cdfb6c8280ff755e3c8861a79af5038 i blob źródłowy 9d968947839e5c04d0c4df82ba1a814540024e48. Wcześniejszy plan zawierał skrócony SHA; poprawiono zapis, nie zmieniając historycznych raportów. W rejestrach istnieją wpisy ze starym numerem raportu AT-26 — centralny odbiór ma uzgodnić tożsamość rzeczywistego materiału według renumeracji i dowodów, a nie samej nazwy. Nie nadawano nowego E3/DG-01 ani nie przepisywano wspólnych rejestrów bez aktualnego CI/PDF. Stary plik aktywnej ścieżki 25-kategorie-pochodne... nie występuje w drzewie ITER6; nie usuwano archiwów.

Decyzja: merytorycznie zakończony — oczekuje na centralny odbiór produkcyjny. Przydział merytoryczny AT-26 do zwolnienia przy przekazaniu kandydata. Centralny zakres: aktualny CI AT-26–27/PDF, wspólny resolver, rejestry i provenance, formalizacja i integracja. Bez ponawiania matematyki AT-26. Następny niezależny rozdział: AT-27, na odrębnej gałęzi po sprawdzeniu przydziału i podstawy.
