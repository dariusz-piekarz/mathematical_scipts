# Rewalidacja terminologii AT-30 i AT-31 — 08.12.2026

Punkt odniesienia roboczy 94f10b0e87e46f0328167e8498dd717ce015691d; 18 nowych commitów, 13 zmienionych ścieżek, brak nakładania się z 222 zmianami przygotowawczymi. Uzgodniono wszystkie na drzewie przygotowawczym. Plan AT ogranicza aktualny przydział innej sesji do kandydata AT32, więc nie edytowano kandydata ani innych aktywnych rozdziałów.

CI 48077405343 PASS; 48077405335: alias DA10, indeks, graf, odsyłacze PASS, terminologia FAIL. Wykonano cztery korekty zgodnie z §5 standardu terminologicznego: AT30 w.874 karcie→mapie; AT31 w.18 kart→map, w.101 karty→mapy, w.124 kartach→mapach. Bez zmiany liczby wierszy. Sprawdzono dokładne cztery różnice liniowe, identyczność wszystkich pozostałych linii, etykiet, odsyłaczy i tokenów matematycznych; zachowano 18 etykiet, 13 przykładów, 11 dowodów. Nie ma zmiany semantycznej, więc nie zerowano merytorycznych stabilizacji 2+1 i 1+1. Historyczne bloby i wyniki formalne zachowano; w rejestrach zapisano rewalidację lokalnej różnicy i oczekujący odbiór techniczny aktualnych blobów. Nie przypisano wcześniejszych CI/PDF do nowych źródeł.

- 30-dalsze-narzedzia-homotopii-granice-odwrotne-przeszkody-operacj.tex
  - stary blob: aacd16fb572f7232dda6079d7ac880ce200c1cea
  - nowy blob: 87a149cdf47a1419372371f3a40776e5b8670c42
- 31-minimalne-przypomnienie-geometrii-rozniczkowej.tex
  - stary blob: 0f31174e18f3e938ed04d383c7952dea5857141d
  - nowy blob: f8299aa8e1629f667114c2311753d5b91ad65584

Następnie aktualny CI treści, lokalna kompilacja AT30/31 oraz odbiór PDF, potem formalne uzgodnienie i kontrolowane wdrożenie. Pozostałe źródła i wpisy rejestrów niezmienione. Bez scalenia produkcyjnego.

## Odbiór wykonawczy i naprawa kontraktów testów

- 48079222221 (ca2355d7b048ee99d2e8a2cac86de6583c8fdd53): content-only PASS; 722 dokumenty, 18023 etykiety, 0 nierozwiązanych i 0 niejednoznacznych odsyłaczy, 0 kolizji wewnątrz skryptu. Ścisły skan terminologii: 0 nieoczekiwanych wystąpień, 43 dopuszczalne użycia w znaczeniu kart do gry. Pełne bramki grafu i terminologii na końcu workflow były pominięte w tym trybie; skan terminologii wykonano i sprawdzono jego log. Import DG: 20/36, zakres niekompletny. Nie jest to odbiór pełnej aplikacji.
- 48079366509 (c78471e3dbb11a05359a2385d3e1c4a8993d33bb): 17/18 testów PASS, jeden FAIL w test_ci_workflow_tracks_reviewed_pair_and_canonical_book z powodu wymagania dawnych wyzwalaczy własnych rozdziałów i dokumentu książki. Kompilacji nie rozpoczęto, PDF nie powstał.
- f16a1006772557ee1a6b76cda042b0b3b2276310: dostosowano kontrakt AT30–31 do jawnego znacznika CI, workflow_dispatch, walidatora żądania, zachowanych zależności DG/shared i pełnego kontekstu 31 rozdziałów; pozostałe testy i TeX bez zmian. Identyczny blob testu 88e4d587b37dbb459c98bf128ab0865ab1a5fcd8 na gałęzi próbnej w 5e08a35849aa0305b54f39e392911f6b2690ff3a.
- 48080200955: ponowne testy regresyjne PASS; kompilacja w toku w chwili zapisu, PDF jeszcze nieodebrany.
- 8f9abae2ef553d60eadd04d4739dd815e4fca196: analogiczna korekta kontraktu AT28–29, zachowanie 29 uporządkowanych wejść kompilacji, znacznika, ręcznego uruchomienia i zależności shared. Kontrola statyczna wykonana; wykonawcza pozostaje otwarta. Przejrzano pozostałe dostępne testy par AT03–AT27 pod kątem metod testujących workflow; nie znaleziono analogicznej metody. Historyczna ścieżka testu AT01–02 nie istnieje pod sprawdzoną nazwą; wymaga osobnego odczytu rzeczywistej konfiguracji.
- Porównanie gałęzi przy HEAD roboczym e73839dbaecf3ff1a38b59617d1135e6d00eda79: przygotowawcza 27 commitów naprzód, robocza 28 commitów naprzód względem 94f10b0e87e46f0328167e8498dd717ce015691d. Wspólne zmienione ścieżki: catalog/example_detail_audit.json, catalog/global_detail_audit.json i catalog/global_library_inventory.json. 15 ścieżek tylko na roboczej. Wymagane semantyczne uzgodnienie wpisów i zachowanie bieżącej pracy DA, LIE i AT; bez force push. Nie nadano nowych statusów formalnych ani nie scalono.

Następnie: odbiór 48080200955 i PDF, wykonawcze potwierdzenie kontraktu AT28–29, uzgodnienie trzech wspólnych rejestrów i aktualnego HEAD, walidacja kontraktu oraz kontrolowane scalenie.

## Odbiór AT30–31 i uzgodnienie rejestrów — 08.12.2026

CI 48080200955 PASS (18/18 testów, trzykrotny LaTeX, stabilne odsyłacze, brak overfull hbox), commit próbny 5e08a35849aa0305b54f39e392911f6b2690ff3a. Artefakt 16176906297, PDF 492 strony; odczytano render wszystkich 17 stron zmienionego zakresu: AT30 476–487, AT31 488–492, bez widocznych usterek układu, wzorów, rysunków, listingów. Zachowano historię odbioru i przygotowano aktualizację reviewed_blob w obu rejestrach. Nie jest to globalny odbiór aplikacji ani całego PDF.

AT28–29: przebieg 48081514265 na oddzielnej gałęzi próbnej, regresje i dwukrotny LaTeX PASS. Nie zmieniano treści matematycznej.

Uzgodnienie na migawce roboczej d023be1d71435e1cd972fbecee34371fec659dde: 30 zmienionych ścieżek, trzy wspólne rejestry. Trójstronne porównanie obiektów JSON według identyfikatorów książek: zmiany robocze LIE/DA i przygotowawcze AT rozłączne. Zachowano wszystkie 27 ścieżek wyłącznie roboczych oraz wpisy DA/LIE; poprawki AT30/31 nie ingerują w bieżącą integrację wymiernej homotopii. Metadane historyczne rejestrów zachowane; globalne statusy nie awansowane. Uzgodnione drzewo przeznaczone do dalszego odbioru na gałęzi przygotowawczej, bez aktualizacji produkcyjnego refa. Przed produkcyjnym scaleniem konieczna ponowna kontrola aktualnego HEAD, aktualnych wejść i kontraktu infrastruktury.

## Końcowy kontrakt i uzupełnienie równoległego LIE-03

Na drzewie 0b6dd918049e984a0753877fcfcc8afda12f7134: CI 48082297761 PASS, 71/71 testów (15 walidatora żądań, 15 routingu, 31 klasyfikatora, 10 właścicieli etykiet). CI 48082297518 PASS, 723 dokumenty, 18041 etykiet, brak nierozwiązanych i niejednoznacznych odsyłaczy oraz kolizji wewnątrz skryptów; 0 naruszeń terminologii map. Końcowe kroki wymuszające FAIL grafu/terminologii są warunkowe i pominięte poprawnie, ponieważ kroki kontrolne przeszły. Import DG nadal 20/36; nie jest to pełny odbiór aplikacji. Uzgodniono następny commit roboczy c1f1e1131bcde795554632d9b162b6f748e8b850, 7 ścieżek, w tym 3 wspólne rejestry: trójstronne porównanie obiektów wykazało rozłączne wpisy LIE i AT. Zachowano wszystkie 4 pozostałe ścieżki LIE i aktualizację trzech rejestrów bez zmiany statusów LIE. Nowy TeX LIE wymaga aktualnego CI treści; bez ponawiania AT PDF, jeśli jego wejścia nie zmieniły się. Przed fast-forward zweryfikować aktualny HEAD, wynik CI treści i aktualność kontraktu. Bez scalenia produkcyjnego.
