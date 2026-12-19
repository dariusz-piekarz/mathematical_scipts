# TM-17 — pierwszy audyt szczegółowości przykładów

29.11.2026. Blob wejściowy aef73c56e4dfe42482f38f4a85470dfe5523d162; po zmianach b8e3514674af7ccbf5eb59c1f5a12f3aee620f4c; commit 99a4c19e6e74b353a85b9ac7423dc06a88f1d1eb.

Przeczytano i uzupełniono 7/7 wydzielonych przykładów: przeliczalna addytywność miary z gęstością i wariacja w przypadku zespolonym; wzajemna osobliwość miar Diraca i Lebesgue'a; równoważność miar ważonych i rachunek na przedziałach; miara dyskretna z uwzględnieniem powtarzających się punktów i przypadku gęstego zbioru; hipotezy i jednoznaczność rozkładu Lebesgue'a oraz konkretne masy; bezpośrednia kontrola braku bezwzględnej ciągłości funkcji Cantora z definicji; rekurencja momentów i całka Stieltjesa. Doprecyzowano dziedziny całkowania i zmienne w kilku wzorach dotyczących miary Cantora. Zachowano etykiety, 7 przykładów, 4 uwagi, 1 rysunek i zagnieżdżenie środowisk.

Faktycznie wykonane testy Python/SymPy i Fraction: 10/10 PASS. 55 ważonych przedziałów, całkowita masa mieszaniny i masa na (0,1/2), suma skończonych mas atomowych, przedziały Cantora na poziomach 1–8 (rozłączność i długości), suma mas przedziałów, trzy pierwsze momenty, niezależne przybliżenie momentów rzędów 1–12 przez 1024 skończone sumy cyfr z jawnym oszacowaniem błędu ogona, rekurencja dla tych momentów, rachunek prawej strony wzoru całkowania przez części dla C. Kontrole skończone nie zastępują dowodów ogólnych.

W źródle sprawdzono 17 różnych ref/eqref (7 lokalnych, 10 międzyrozdziałowych) i 6 atlasref: wszystkie docelowe etykiety istnieją w aktualnych rozdziałach TM, RTPC i P3. Sprawdzono etykiety, nie działanie mechanizmu hiperłączy w PDF.

CI dla commitu źródła: jedynie dwa przebiegi AMI i AMII zakończone jako skipped, brak combined statuses. Brak potwierdzenia pełnej kompilacji i wizualnej inspekcji PDF. Pozostaje ponowny przegląd przykładów, uwag, tekstu ciągłego i rysunku oraz niezależny odbiór. Status E2; audyt ogólny bez zmian.
