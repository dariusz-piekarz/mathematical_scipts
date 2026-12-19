# LIE — końcowy odbiór techniczny kandydata (12.12.2026)

LIE-owner; kandydat 2efadd808a34847218d0088c5189a29456ae12dc. Izolowany commit 0bbf0ff913d02b28777df87cf86272f24da34bbe różni się wyłącznie dodanym .github/workflows/lie-final-ci-resolver.yml. Oba zadania potwierdziły SHA i jedyną zmianę workflow. Przebieg 48996516238, compile 150702904672 i content-index 150702904315: success. Manifesty AA/TG/TR/LIE/DA/AL 6/6 PASS, 3730/3730 testów regresji PASS. Siedem PDF skompilowanych do stabilizacji aux/toc; końcowa bramka logów bez błędów. LIE: trzy przebiegi, 318/322/322 strony, końcowe 2340461 bajtów.

Produkcja indeksu na kandydacie: 745 rozdziałów, 18751 etykiet, 25047/25047 rozwiązanych odsyłaczy (23105 lokalnych, 1834 zewnętrznych, 4 included, 104 aliasowych), 0 brakujących i niejednoznacznych; 0 kolizji wewnątrz skryptów, 353 współdzielone nazwy między skryptami. Kontrola makr, grafu (0 invalid reading references), triage i terminologia map PASS. Artefakty 16626385772 i 16626370872. Odbiór content-only, nie pełnej aplikacji; DG 20/36 zaimportowanych, poza zakresem LIE.

## Kontrola PDF

Pobrano rzeczywisty ZIP 16626422050, sprawdzono validated-revision.txt, wyodrębniono books/pl/lie_algebras.pdf. SHA-256 2268ad7e01ffe7ed0e352e45a1b495c25f333d174e7b93ab3eff304d7962c868. 322 strony, 27 zakładek rozdziałów. Przejrzano renderowane miniatury wszystkich stron (7 plansz), dodatkowo większe rendery stron fizycznych 12,13,28,43,85,119,173,205,224,253,273,322: diagramy, wzory, nagłówki i początki rozdziałów. Brak zauważonych defektów układu, brak pustych stron według ekstrakcji tekstu i brak bloków tekstu poza granicami stron. Kontrola wizualna układu całego tomu i celowana szczegółowa próba, nie ponowny odczyt każdego znaku/dowodu.

## Ograniczenia

Globalna bramka math-standards 48995697580: FAIL, 132 nierozstrzygnięte pozycje / 299 kandydatów, zero ścieżek LIE w logu. Nie zmieniano cudzych zakresów ani nie wyłączano bramek. PASS techniczny przypisany wyłącznie do wskazanego kandydata i identycznych wejść; nie do bieżącego ITER6. Aktualizacja rejestrów technicznych i końcowe uzgodnienie z aktualnym ITER6 pozostają otwarte. Bez ponawiania odbiorów matematycznych.
