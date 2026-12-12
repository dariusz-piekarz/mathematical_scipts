# GA-04 — pierwsza część audytu przykładów

29.11.2026. Zakres: wyłącznie przykłady i kontrprzykłady. Blob wejściowy 9fa2d56483e5bffbfdbc37e7d3ba883bb22cdb97; blob po zmianach ac0e0d60c87be6433e0f91f2b3a985f23cae82c2; commit 5fc8a8758b139cadcdfad4bf9c2fb245e8c1bbc1.

Rozdział zawiera 48 jawnych przykładów. Przeczytano i oceniono pierwsze 24 (od lokalizacji do rachunku Riemanna–Rocha na P1). Rozbudowano 23; przykład o moniczności pozostawiono bez zmian, ponieważ zawiera pełny rachunek sprzeczności modulo 2. Pozostałe 24 nie są objęte tym zakończonym etapem.

## Zakres zmian

1. Trzy lokalizacje tych samych liczb całkowitych
2. Dwie funkcje w jednym punkcie
3. Moduł nie jest zwykle przestrzenią wektorową
4. Relacje mają znaczenie geometryczne
5. Dlaczego płaskość nie jest automatyczna?
6. Co oznacza płaskość geometrycznie?
7. Dlaczego moniczność jest ważna? — bez zmiany (argument kompletny)
8. Normalizacja ostrza---rachunek
9. Punkt i punkt pogrubiony
10. Punkty, krzywe i powierzchnie
11. Łańcuchy ideałów a obiekty geometryczne
12. Normalizacja nie zmienia wymiaru
13. Podstawowe snopy
14. Presnop, który nie jest snopem
15. Dwa różne wzory, ten sam kiełek
16. Przestrzenie upierścienione i lokalnie upierścienione
17. Snop modułu
18. Wiązka liniowa o niebanalnym sklejaniu
19. Ciało funkcji paraboli, prostej i kubiki
20. Punkt w nieskończoności na prostej rzutowej
21. Dywizor funkcji na $\PP^1$
22. Dlaczego kryterium Jacobiego wykrywa osobliwość?
23. Różniczka $dt$ na prostej rzutowej
24. Wzór Riemanna--Rocha dla funkcji racjonalnych

Szczególnie istotne: jawna identyfikacja modułu A²/A(y,-x) z ideałem (x,y) i wykazanie braku lokalnej wolności w początku; uzasadnienie normalizacji ostrza i wymiaru przez sprawdzenie hipotez; sklejanie snopów i obliczanie źdźbeł; nietrywialność O(n) dla n≠0; obliczenie rzędów dywizora w każdym punkcie, w tym w nieskończoności, z ograniczeniem wniosku do punktów k-wymiernych nad dowolnym ciałem; jawne obliczenie L(n∞). Etykiety zachowane, zagnieżdżenie środowisk poprawne, 7/7 różnych odsyłaczy z pierwszych 24 przykładów ma etykiety w rozdziale.

## Wykonane testy

Python/SymPy i skończone kontrole arytmetyczne: 12/12 PASS (podstawienie paraboli, relacja modułu, podstawienie ostrza, rozłączność wykładników w sprawdzonym zakresie, reszty modulo x³, przykładowe wykładniki w kryterium prymarności, postać ilorazu w nieskończoności, jego wartość w s=0, różniczkowanie 1/s, odwrotność funkcji przejścia, przykładowe rzędy wielomianów, nieparzystość potęg 5 w sprawdzonym zakresie). Kontrole skończone nie zastępują dowodów ogólnych. 

## Stan odbioru

Rozdział pozostaje otwarty. Kolejne 24 przykłady, uwagi i tekst ciągły wymagają przeglądu, podobnie jak niezależna kontrola, kompilacja, PDF oraz CI. Nie przyznano E3. Ogólny audyt bez zmian.
