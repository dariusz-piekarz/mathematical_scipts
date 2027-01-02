# TA — globalny odbiór lokalny i przygotowanie produkcji

26 rozdziałów oraz wprowadzenie. Zakres zgodny z zatwierdzonym planem; TA jest teorią aproksymacji, w tym istnieniem, jednoznacznością, dowodami oszacowań błędu i zbieżności dla interpolacji; AN zachowuje algorytmy i implementacje, koszt oraz stabilność numeryczną.

## Dowody odbioru
- 189 pełnych dowodów, 47 przykładów, 280 jednostek formalnych; 403/403 odsyłacze (lokalne i kwalifikowane), 307 unikalnych etykiet, parser TA-00–26 bez ostrzeżeń. Macierz globalna: 2027-01-02-TA-globalna-macierz.json.
- 26/26 regresji rozdziałowych, 923 539 dokładnych asercji PASS. Nie są zastępstwem dowodów. Wszystkie bieżące bloby źródeł i zależności w macierzach identyczne po rebase na ITER6 169b8c34d851aa9cfa1738c80370b129e0048e3a; porównano równoległe zmiany (poza TA i jego zależnościami).
- DG-01/S3/R3/E3: lokalne raporty każdej jednostki zawierają zakres i statusy. W szczególności pełne dowody m.in. równoważności ważonego modułu Ditziana–Totika z funkcjonałem K, ostrej nierówności Remeza, pełnego twierdzenia Müntza–Szásza w zadanym zakresie, jednostajnej stabilności bazowych funkcji sklejanych, obu kierunków twierdzenia Newmana, ilościowej aproksymacji zespolonej na regularnym K. Wyniki kanonicznie istniejące powiązano z właścicielami, nie powtórzono całej ich teorii. Przeglądy autorskie; nie deklarujemy recenzji ludzkiej.
- Kontrole nazwisk maskujących pojęcia, kontekstu matematycznego, terminologii polskiej, chart, gradacji i zwartości ciągowej: PASS w 27 źródłach i identycznych kopiach. Brak ćwiczeń. 148 preambuł kodu sprawdzonych bez rozbieżności.
- Nowy tom w katalogu, preambułach, generatorze, routingu CI i manifeście. Dedykowane testy 2/2 struktury, 3/3 Reader, test strukturalnego routingu PASS.
- Pełny lokalny skład diagnostyczny ze zgodnym fontem Unicode: 152 strony, 27 rozdziałów w spisie (wprowadzenie + 26), log bez przepełnień, niezdefiniowanych odsyłaczy, powtórzonych miejsc docelowych, ostrzeżeń zakładek i brakujących znaków. Lokalny skład Tectonic nie jest zamiennikiem produkcyjnego pdfLaTeX z CI; środowisko lokalne nie posiada formatu pdflatex, próba uruchomienia wykazała brak instalacji. W produkcji zastosowana dedykowana bramka GitHub PDF. Poprawiono jedynie krótką nazwę w spisie treści TA-23 po lokalnym overfull, zachowując dowody, etykiety, pełny tytuł i aktualizując jego blob.

Status: **materiał merytorycznie zakończony — oczekuje na centralny odbiór produkcyjny CI/PDF i rejestrów**.

Uwaga archiwalna: liczby i bloby pierwszego odbioru zachowano w 2027-01-02-TA-pierwsza-globalna-macierz.json. Po drugim audycie bieżąca macierz jest osobnym, zaktualizowanym dokumentem.
