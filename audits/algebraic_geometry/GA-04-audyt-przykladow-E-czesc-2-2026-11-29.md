# GA-04 — druga część audytu przykładów

29.11.2026. Zakres: wyłącznie przykłady i kontrprzykłady. Blob wejściowy ac0e0d60c87be6433e0f91f2b3a985f23cae82c2; blob po zmianach 564f12074f4cbff59380f4586773667b30cd4391; commity a4e4e10c8a29f9eef28ebb93f47de2fbcb18ec15 i faad1ea4807145beb138b85a95ec0e81178589bd.

Przeczytano i oceniono przykłady 25–48. Rozbudowano 23 z nich; przykład nr 40 (trzy typy wiedzy o dualności) pozostawiono jako poprawne podsumowanie metod i statusu dowodów. Łącznie z częścią pierwszą przeczytano 48/48 wydzielonych przykładów i rozbudowano 46.

## Zakres zmian

25. Stopień gładkiej krzywej płaskiej określa topologię
26. Sprawdzenie gładkości
27. Skąd bierze się rysunkowa reguła siecznych?
28. Dlaczego krzywe hipereliptyczne mają zadany rodzaj?
29. Residua obliczane bez całkowania
30. Znaki w nieskończoności
31. Cały rachunek dla $n=-4$
32. Ciało funkcji krzywej Weierstrassa: konkretna baza
33. Podwójne nakrycie prostej z czterema punktami rozgałęzienia
34. Dlaczego do równań osobliwych używamy normalizacji?
35. Trzy części pokrycia i warunek na trójkrotne przecięcie
36. Dlaczego funktor sekcji globalnych nie jest prawostronnie dokładny?
37. Krzywa eliptyczna i regularność różniczki
38. Przeszkoda w wyznaczeniu funkcji o zadanym biegunie
39. Dlaczego prosty biegun na torusie nie istnieje — dowód z residuów
40. Trzy różne typy wiedzy o dualności — bez zmiany (podsumowanie statusu dowodów)
41. Sfera i torus: dwa odmienne wyniki dla prostego bieguna
42. Residuowe odczytywanie współczynników
43. Jakobian i znak residuum
44. Jakobian znika, lecz residuum nie
45. Nietrywialne przecięcie zdegenerowane
46. Residuum wzdłuż paraboli
47. Cztery wspólne zera i suma jakobianowa
48. Sprawdzenie progu stopnia

Wyprowadzono między innymi indeksy rozgałęzienia przy pierwiastkach i w nieskończoności dla obu parzystości stopnia, lokalne krotności przecięcia kubiki z prostymi, bazy L(mO), macierz parowania Serre'a, dokładność ciągu snopów w obu mapach oraz klasę przeszkody, rachunek różniczki eliptycznej, warunki Mittag–Lefflera, współczynniki Laurenta i residua wielowymiarowe. Doprecyzowano hipotezy dotyczące krzywych płaskich i pola bazowego oraz odróżniono kohomologię Čecha danego pokrycia od kohomologii snopa. Etykiety zachowane; zagnieżdżenie środowisk poprawne; 23/23 różnych odsyłaczy ref w wydzielonych przykładach wskazuje etykiety w rozdziale.

## Testy faktycznie wykonane w Python/SymPy

28/28 PASS: rodzaje dla stopni 1–5, pochodne kubiki rzutowej i afinicznej, faktoryzacja przecięcia pionowego, podstawienia w nieskończoności (obie parzystości i kwartika), rachunek Riemanna–Hurwitza, ułamki proste i residua skończone oraz nieskończone, macierz parowania i jej wyznacznik, podstawienie do wyróżnika, liczność bazy dla m=1..100, parametryzacja ostrza i gradienty homogenizacji, różniczka Čecha, złożenia map ciągu snopów i różnica lokalnych podniesień, wyrażenie różniczki eliptycznej, część główna w nieskończoności, współczynnik Taylora, jakobiany, transformacja układu zdegenerowanego, mieszane pochodne, tabela i sumy czterech residuów. Testy skończone i symboliczne nie zastępują dowodów ogólnych. 

## Stan odbioru

CI dla ostatniego commitu źródła: {"workflow_runs":[{"id":46303018900,"name":"Mathematical analysis II validation","status":"completed","conclusion":"skipped","run_number":3571,"jobs_url":"https://api.github.com/repos/dariusz-piekarz/mathematical_scipts/actions/runs/46303018900/jobs","logs_url":"https://api.github.com/repos/dariusz-piekarz/mathematical_scipts/actions/runs/46303018900/logs","workflow_id":430619322},{"id":46303018916,"name":"Mathematical analysis I validation","status":"completed","conclusion":"skipped","run_number":3823,"jobs_url":"https://api.github.com/repos/dariusz-piekarz/mathematical_scipts/actions/runs/46303018916/jobs","logs_url":"https://api.github.com/repos/dariusz-piekarz/mathematical_scipts/actions/runs/46303018916/logs","workflow_id":428924834}]}; statusy: {"statuses":[]}. Brak potwierdzenia pełnej kompilacji i wizualnej inspekcji PDF. Uwagi, przykłady w tekście ciągłym, rysunki, ponowna kontrola całości przykładów i niezależna akceptacja nadal wymagają osobnego etapu. E1 pozostaje otwarty. Ogólny audyt bez zmian.
