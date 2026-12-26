# GMK — interaktywne trójkąty i twierdzenia Cevy/Menelaosa, 23 XII 2026

Na życzenie Dariusza dodano osiem samodzielnych, interaktywnych ilustracji. Każda ma istniejącą, dokładną kotwicę w odpowiednim rozdziale. Sterowanie umożliwia zmianę trójkąta oraz wybór rodzin prostych; dwuwymiarowe wizualizacje stosują metrykę danej geometrii, a nie odległości euklidesowe na rysunku.

| Moduł | Zasób | Kotwica |
|---|---|---|
| GMK-03 | gmk_03_euclidean_triangle_centers.html | gmk:fig:cztery-obiekty |
| GMK-13 | gmk_13_spherical_triangle_centers.html | gmk:fig:sfera-srodkowa-dwusieczna-symediana |
| GMK-15 | gmk_15_spherical_circumcircle.html | gmk:fig:sfera-centra-circum |
| GMK-25 | gmk_23_elliptic_triangle_centers.html | gmk:fig:el-srodkowe-znak |
| GMK-37 | gmk_35_hyperbolic_triangle_centers.html | gmk:fig:hip-centers-altitudes |
| GMK-18 | gmk_18_spherical_ceva_menelaus.html | gmk:fig:sfera-ceva-menelaos |
| GMK-28 | gmk_28_elliptic_ceva_menelaus.html | gmk:fig:el-ceva-menelaos |
| GMK-37 | gmk_37_hyperbolic_ceva_menelaus.html | gmk:fig:hip-centers-menelaus |

Wersje sferyczne oraz eliptyczne dają obracaną sferę. W GMK-15 domyślnie pokazano wspólny okrąg opisany, mniejsze koło i oba antypodalne środki. W eliptycznej respektowane są oba znaki obwodu, różne symetralne oraz brak współpękowości środkowych/symedian w przypadkach antypodalnych. W hiperbolicznej są oba dyski, poprawnie rozróżnia się typy punktów rzutowych (skończony, idealny, zewnętrzny), w szczególności nie przedstawia się pozornego ortocentrum w dysku. Ceva i Menelaos: odpowiednie sinusy lub sinusy hiperboliczne oraz odcinki skierowane; nie każda konfiguracja jest realizowalna w danej części modelu.

Testy matematyczne:
- Euklidesowa: 250 trójkątów, 6000 asercji.
- Sferyczna: 3000 konfiguracji (2995 dopuszczonych) + 2000 Cevy/Menelaosa (1996 dopuszczonych) oraz presety.
- Eliptyczna: 6000 prób (5749 dopuszczonych, 3912 dodatnich i 1837 ujemnych), maksymalny błąd 2,31e-14.
- Hiperboliczna: 6000 konfiguracji (4456 ortocentrów skończonych, 1 idealne, 1543 zewnętrzne).
Wszystkie PASS. Trwałe testy `test_gmk_triangle_figures.py` sprawdzają też zgodność rdzeni obliczeniowych z osadzonym kodem. Testy przeglądarkowe wykonane w Chromium desktop/mobile, zero błędów JS i przepełnień. Dodatkowy rzeczywisty test Readera: każda z ośmiu kotwic ma jeden przycisk, właściwy iframe i właściwy tekst; zero błędów JS. Rejestracja i wszystkie pliki zweryfikowane osobnym testem aktywów. Treść LaTeX i PDF pozostają bez zmian. Łącznie 34 ilustracje interaktywne GMK.
