# AA — rozliczenie 11 regresji blokujących pełny CI (09.12.2026)

Na polecenie użytkownika przejęto ograniczony zakres 11 regresji technicznych zgłoszenia #18, bez przejmowania innych prac AA. Źródła matematyczne, manifesty i formalne odbiory niezmienione. Porównanie z aktualnymi źródłami na f61eec01698f2a5cda658340c258baac39da213d i wcześniejszym 79ad5f5b27047f0be2526c344c4ee3626a4a58cf.

| Test | Przyczyna i korekta asercji |
|---|---|
| ch02 | AA-02 lokalnie uzasadnia strukturę pierścieniową klas modulo n, a definicję ogólną zapowiada w AA-09. Jedyny nowy cel aa:def:pierscien; wymagana jego dokładnie jedna etykieta w AA-09. |
| ch04 | AA-04 lokalnie konstruuje formalny rachunek wielomianowy, a definicja i aksjomaty ogólne są w AA-11 (aa:def:poly-ring, aa:lem:poly-ring-axioms); definicja grupy prostej podana lokalnie i zapowiedziana w AA-05 (aa:def:prosta). Dokładny zbiór trzech nowych celów i jednoznaczność właścicieli, nie dopuszczenie dowolnego celu. |
| ch07 | Działanie w części Banacha–Tarskiego ma jawne aksjomaty i nowy odsyłacz aa:def:dzialanie do AA-03. Zachowana kontrola aa:def:finite-multiset w AA-05 i dokładny zbiór celów zewnętrznych. |
| ch08 | Definicja wolnego Z-modułu podana lokalnie, ogólna definicja w AA-16; iloczyn tensorowy grup abelowych opracowany lokalnie, ogólny tensor prawy/lewy w AA-18. Dokładne dwa cele i unikalne etykiety właścicieli. |
| ch17 | 11→12, drugi odsyłacz aa:tw:pid-structure odsyła wyłącznie do definicji torsji z dowodu, w przykładzie nad dziedziną S, nie do twierdzenia wymagającego PID. Wymagane dwie referencje do tego celu. |
| ch19 | 6→7, drugi aa:def:complex-as-pairs jawnie wskazuje model ciała C w izomorfizmie; wymagana liczba dwóch referencji, unikalność 20 etykiet i domknięcie zachowane. |
| ch38_independent | AA-22 używa I_s zamiast I: w A^s (aI_s-C)v=0, macierz dołączona, det(aI_s-C)v_i=0, det(aI_s-C)·1=0, moniczny det(TI_s-C) w B[T]. Test sprawdza cały ten łańcuch zamiast starego nieotagowanego wymiaru. |
| ch40 | AA-24 wyraźnie rozróżnia (2) w Z i (2)B w B=Z[i]. Ponieważ 2=-i(1+i)^2, (2)B=q^2, q=(1+i); zastąpiono jedynie dokładny wzorzec tego równania; pozostałe warunki o ilorazie i nilpotencie zachowane. |
| cross_aa06_07_15_41 | 48→51 w rdzeniu: AA-06 odwołuje się do aa:lem:jednostki-grupa (odwracalność niezerowych klas w F_q) oraz aa:lem:dwumian-p (rachunek formalny); AA-07 dodatkowo aa:def:free-universal w definicji wolnej bazy. Dodano sprawdzanie tych celów, trzech wystąpień ostatniego w rdzeniu, zachowano 99 etykiet i globalną kontrolę celów. |
| cross_aa11_28 | 24→25, AA-11 jawnie wskazuje aa:def:multi-polynomial przy iterowaniu konstrukcji jednej zmiennej. Zachowano pozostałe asercje. |
| cross_aa12_17_23 | 34→37, AA-12 nowe aa:tw:localization-residue-field (mapy do ciała reszt) i aa:def:multi-polynomial (wielomiany o skończonym nośniku); AA-17 jak wyżej. Zachowano 82 etykiety, cele i sprawdzanie właścicieli. |

Commit testów 9847f1f4e4869ed3356cf94e0d7b35f43c8bf810. Kontrola diffu ujawniła techniczny błąd ucieczki znaku dolara przy zapisie jednego testu (ch38_independent); poprawiono w 9e208ca0195431e989bb4c07154c9994e8e3ae41, po sprawdzeniu konkurencyjnego HEAD i zachowaniu jego zmian. Końcowy diff względem wejścia: dokładnie 11 plików testów w zakresie AA; bez zmian TeX-u i innych asercji. Pierwszy automatyczny przebieg 48289468468 dotyczy zastąpionego wejścia i nie stanowi dowodu końcowego.

## Dowód wykonawczy
Właściwy wspólny CI [48289634170](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/48289634170), head 9e208ca0195431e989bb4c07154c9994e8e3ae41, job 148253375773: ukończone sukcesem Validate manifests oraz Run algebra regression tests. Zatem 11 regresji usunięto wykonawczo. Instalacja TeX w toku podczas odczytu; kompilacja/PDF i pełny status workflow otwarte. Odrębny workflow Algebra split regression validation 48289634008 w toku; nie deklarujemy jego PASS. Nie uruchomiono dodatkowego znacznika CI. Historyczne E3/DG-01 i ich dowody bez zmian; formalne rozliczenie AA/PDF pozostaje otwarte.
