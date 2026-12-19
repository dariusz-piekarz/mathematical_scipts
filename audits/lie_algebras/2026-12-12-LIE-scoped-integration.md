# LIE — uzgodnienie z zakresem produkcyjnym

Baza 967c2359cf891b2fc5ebfb23b50bea31041c3098, wcześniejszy kandydat 23055a567916519529df5c93f0a03f9c29685ad2. PR #23 wdrożony w 967c2359cf891b2fc5ebfb23b50bea31041c3098; zakresowa próba LIE 49008623006 PASS, 0 nowych regresji. CI RTPC/FSG 49007882687 PASS. Odbiór wcześniejszych źródeł LIE: 48996516238 PASS, 322 strony, 27 rozdziałów, 3730/3730 regresji; formalne E3/DG-01 27/27 według centralnego uzgodnienia. Nie powtarzano audytów matematycznych.

Uzgodniono drzewa na poziomie blobów: źródła i wejścia kompilacji LIE zachowane z 23055a567916519529df5c93f0a03f9c29685ad2; niezależne zmiany produkcyjne zachowane. Cztery rejestry: przeniesiono wyłącznie rekordy LIE, stan AT z produkcji. W rejestrze terminologii zachowano historyczne 11 akceptacji AT-35 (właściwe dla ich dawnego bloba) i 302 migrowane konteksty. Korekta AT-35, dołączona wcześniej dla globalnej bramki, nie wchodzi do tego scalenia; zachowana w rodzicu 23055a567916519529df5c93f0a03f9c29685ad2 i raporcie centralnym, do niezależnego odbioru AT. Dawne raporty pozostają historyczne; nie oznaczają aktualnego PASS AT-35.

Końcowy odbiór techniczny: automatyczna bramka zakresowa na wynikowym PR, bez ponawiania CI/PDF identycznych wejść; scalenie po jej wyniku. Nie użyto obejścia ochrony GitHub.
