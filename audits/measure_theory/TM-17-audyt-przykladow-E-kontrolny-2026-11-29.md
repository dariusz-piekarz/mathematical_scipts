# TM-17 — kontrolny audyt szczegółowości przykładów

29.11.2026. Blob wejściowy b8e3514674af7ccbf5eb59c1f5a12f3aee620f4c; końcowy 055bac887817f29c183970646777a497e22271d9; commit f95a864339d5fb8988099ecb8ad60e705a76d5a8.

Ponownie przeczytano 7 wydzielonych przykładów, 4 uwagi, konstrukcję przybliżeń funkcji Cantora i źródło rysunku TikZ. Rozbudowano rachunek wariacji miary ze znakiem mimo zerowej masy całkowitej, kontrprzykład do warunku epsilon–delta (także dla miary sigma-skończonej), jawne hipotezy kryterium oscylacyjnego i przykład trzech składników rozkładu miary. Ujednolicono oznaczenia K dla zbioru, C dla funkcji, kappa dla miary na prostej i mu_C dla ograniczenia. Doprecyzowano sigma-algebry, zmienne całkowania i podpis rysunku. Zachowano wszystkie etykiety, zagnieżdżenie środowisk, 7 przykładów, 4 uwagi i 1 rysunek.

Testy rzeczywiście uruchomione w Python/SymPy/Fraction: 11/11 grup PASS: 210 ważonych przedziałów, dwie masy mieszaniny, wariacja, 10 całek 1/x na przedziałach dwójkowych, przedziały Cantora na poziomach 1–8, trzy pierwsze momenty, tożsamość symetrii momentów do rzędu 12, niezależne przybliżenie momentów 1–12 przez 512 skończonych sum cyfr i oszacowanie błędu, masa trzech składników, długości przedziałów dwójkowych. Pierwsze uruchomienie zatrzymało się na porównaniu niewystarczająco uproszczonych logarytmów; po poprawieniu skryptu (założenie dodatniości i uproszczenie logarytmów) wszystkie grupy przeszły. Testy nie zastępują dowodów ogólnych.

Sprawdzono 17 różnych ref/eqref (7 lokalnych, 10 międzyrozdziałowych) i 6 atlasref; wszystkie etykiety istnieją w aktualnych źródłach TM, RTPC i P3. Sprawdzono źródło rysunku i jego podpis, nie render.

CI: tylko dwa przebiegi AMI i AMII zakończone jako skipped, brak combined statuses. Brak potwierdzenia pełnej kompilacji, inspekcji PDF oraz niezależnej akceptacji. Ponowny przegląd przeprowadził ten sam asystent. E2 pozostaje otwarty. Audyt ogólny bez zmian.
