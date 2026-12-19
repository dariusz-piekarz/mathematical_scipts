# OP03 — stabilizacja 03, 29.11.2026

Migawka 35738bd8da05bee70e9cba6ca1b153bc1766d285; źródło OP03 777fd8d7ee6a4d11c36fffecefea1f24969ac1e7, identyczne z wersją aktywowaną w dd87e41. OP01 b025f0f89bf57041cbe9908e110089525017753c, OP02 4b1e4fa1cdc2a80388eb5eee87668230fc397d29.

## Matematyka
Sprawdzono rekurencję c_n, równanie 2(1−t)g' = −g, jednostajną zbieżność pochodnych na podprzedziałach wnętrza, sumę współczynników na brzegu i jednostajny warunek Cauchy'ego. Konstrukcja S jest poprawna także przy ||D||=1: bezwzględna zbieżność wynika z sumy współczynników; oszacowanie ogona iloczynu Cauchy'ego uzasadnia przejście od sum kwadratowych do trójkątnych. Dodatniość zachowana przez granicę normową. Jednoznaczność pierwiastka wynika z komutowania, znikania różnicy na obrazie i jądrze B+C, także przy niezerowym jądrze. Sprawdzono charakterystyki izometrii częściowych, domkniętość obrazu, rzuty początkowy i końcowy, przedłużenie U z obrazu |T|, obie implikacje kryterium normalności oraz przykłady. Nie znaleziono nowej usterki wymagającej zmiany. Pierwsza czysta stabilizacja po aktywacji.

## Technika
9 etykiet OP03, 19 lokalnych i 2 zewnętrzne wystąpienia odsyłaczy, cele lokalne sprawdzone w OP01–03, brak kolizji, zbilansowany stos środowisk. Cele zewnętrzne potwierdzone w AF32 (42164826cae471ebcdbb01f9d76cf23a2be479c9) i LA15 (aeb62dbcdb676106ca7ad444a34adc1fd9936453). CI OP 46251337202 PASS (kompilacja i kontrola logu), CI Atlasu 46251337193 PASS (regresje, odsyłacze, Chromium, reader-ui), terminologia 46251337375 PASS, styl listingów 46251337208 PASS na dd87e41. Workflow logiki 46251337362 failure, AA 46251337227 in_progress w chwili pierwszego odczytu; nie diagnozowano ich przy OP. Nie deklaruje się PASS całej gałęzi.

Artefakt 15306113059: PDF 17 stron, 322359 bajtów, SHA256 1374dfe506b06548fe408f965369447caa9c97f7b53abe083c946b54e8e96eab. Końcowy log: 0 overfull hbox, niezdefiniowanych odsyłaczy, błędów makr, powielonych etykiet, brakujących znaków, duplikatów kotwic i niedozwolonych tokenów zakładek. Render 17 stron w 129,6 dpi i przegląd planszy miniatur: brak widocznych kolizji, 15 zakładek, 46 linków, 0 bloków tekstu poza stroną, 0 znaków zastępczych w ekstrakcji. Nie jest to kontrola każdego znaku w pełnym powiększeniu; atlasref zewnętrzne w samodzielnym PDF mają formę tekstową.

Bez zmian źródeł. AF32 pozostaje aktywny; pełny cross-check archiwum i migracja etykiet otwarte. Następnie druga czysta stabilizacja, kontrola matematyczna i OP04.
