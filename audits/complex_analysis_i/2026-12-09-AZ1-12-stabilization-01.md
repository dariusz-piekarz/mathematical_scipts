# AZ1-12 — pierwsza czysta stabilizacja

Wejście 12df037386060feb19c1260d7df5e725b7bdd900. Źródło drafts/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex, blob 82335b419a849c91613bae086a7d007a291f69df, niezmieniony. Pełny ponowny odczyt 6 sekcji, 21 oznaczonych jednostek teorii, 19 dowodów, konwencji wstępnej, definicji nieetykietowanych i tekstu łączącego. R3 i S3 oceniono osobno, bez nowych defektów wymagających naprawy. Nie dodano przykładów.

| Etykieta | R3 | S3 | Uzasadnienie odczytu |
|---|---|---|---|
| az1:def:dbar-distribution | PASS | PASS | Typ operatorów na D', liniowość, pochodne rzeczywiste, S i T w tej samej przestrzeni. |
| az1:prop:dbar-transpose | PASS | PASS | Nośnik testów nie rośnie; i bez sprzężenia; znak minus w obu operatorach. |
| az1:prop:dbar-classical | PASS | PASS | C¹ zapewnia lokalną całkowalność f i pochodnych; DT-05 oraz liniowość T_f. |
| az1:prop:dbar-laplacian | PASS | PASS | (-i)i=1, pochodne mieszane komutują; C² w wersji klasycznej. |
| az1:lem:cauchy-fundamental-kernel | PASS | PASS | Rozłączne półotwarte pierścienie pokrywają koło bez zera; suma 2^{1-k}R daje 4R; zwarty zbiór mieści się w kole. |
| az1:thm:dbar-fundamental | PASS | PASS | Nośnik testu w kole, dodatnia orientacja i zerowa całka brzegowa; minus 1/π w Cauchy–Pompeiu zgodny z transpozycją. |
| az1:def:cauchy-transform | PASS | PASS | L¹_c, reprezentant przed całką, DT-07 gwarantuje istnienie p.w.; zmiana g na zbiorze zerowym nie zmienia całki dla żadnego ustalonego z. Liniowość klas. |
| az1:thm:cauchy-transform-solution | PASS | PASS | Zwarty nośnik T_g, przeniesienie pochodnej na E, delta jako jedynka splotu; poprawność typów. |
| az1:prop:cauchy-transform-bounded | PASS | PASS | Każdy z: z−K zwarty; podział na koło 2r i dopełnienie, 4(3r+2r)=20r, mianowniki ≥r i ≥2r; dobór r także M=0. |
| az1:cor:cauchy-transform-smooth | PASS | PASS | Test g(z−·) ma zwarty nośnik; odbicie i translacja zachowują miarę, identyfikacja z gładkim splotem; równość p.w. ciągłych funkcji daje punktową. |
| az1:prop:cauchy-transform-exterior | PASS | PASS | K pusty obsłużony; δ>0, z0+h poza K, dominanta 2\|g\|/(πδ²), znak pochodnej minus, zanik 1/(\|z\|−R). |
| az1:thm:distributional-holomorphy | PASS | PASS | U pusty osobno; ΔT=0, Weyl w d=2 w tej samej przestrzeni testowej, CR po ciągłości; wstecz C∞; jednoznaczność. |
| az1:cor:weak-holomorphic-function | PASS | PASS | Iloczyn z pochodną testu całkowalny, warunek całkowy ⇔ d-bar T=0, identyfikacja klas i ciągłego reprezentanta. |
| az1:thm:dbar-local-solvability | PASS | PASS | Promień niezależny od danych, odcięcie na otoczeniu domkniętego koła; przedłużenie zerem gχ oraz testów; klasyczne rozwiązanie dla gładkich danych. |
| az1:cor:dbar-solution-difference | PASS | PASS | Różnica w jądrze, odwrotnie dodanie h; rozróżnienie klas i równości punktowych. |
| az1:thm:local-dolbeault | PASS | PASS | Współczynnik jednoznaczny przez d-bar-z(1,0)=1; lokalne rozwiązanie i jądro; lokalna dokładność bez tezy o globalnej surjekcji, d nie jest d-bar. |
| az1:lem:rectangle-morera | PASS | PASS | Dwie drogi o tej samej całce, również dla zdegenerowanego prostokąta; F_x=f i F_y=if, C¹, F'=f. |
| az1:lem:rectangle-reduction | PASS | PASS | Homotetie we wnętrzu; dwa trójkąty; jednostajna zbieżność parametrów i pochodnych. Cztery paski poza R0, poprawne orientacje także dla degeneracji. |
| az1:lem:lm-interval | PASS | PASS | Końce każdej luki w K0, jeden w K; Lipschitz przez punkt v, dwa przypadki; AC, równość pochodnych p.w. na K, mierzalność ilorazów, oszacowanie Mλ1(I−K). |
| az1:lem:lm-rectangle | PASS | PASS | Mierzalność pochodnych i ograniczenie M na K, także brzegi; degeneracja; pusty przekrój kontrolowany 3Mw0+Mh0≤4AMh; Fubini z miarą produktową i właściwy znak if_x−f_y. |
| az1:thm:looman-menchoff | PASS | PASS | E względnie domknięty, Baire na zwartym K, K_n domknięte i pokrywają K, wybór q i V średnicy <1/n; siatka o stałych proporcjach, regularność na zwartym L, sumowanie poza L, sprzeczność. Nie użyto założenia ciągłości pochodnych ani warunku p.w. |

Kontrola konwencji: U dowolny otwarty (w tym pusty), D(c,r) skończony promień, λ2 uzupełniona, metryki odziedziczone, C^k i L¹_loc nad C, przestrzeń testowa lokalnie wypukła, D' liniowe bez sprzężenia. Przesłonięcie E w ostatnim dowodzie jawne; K, K_n, R, R0, K_x, L, L_ν, V i W mają określony typ i zakres.

Dodatkowo zweryfikowano źródło bibliograficzne Narasimhana, Complex Analysis in One Variable, rozdz. 1 §6: https://mathweb.ucsd.edu/~lni/math220/Narasimhan-LM.pdf (obejrzano skany stron drukowanych 44–51, część dowodowa 44–50). Zgodność zakresu hipotez, metody interpolacji i stałej 8AM. W szkicu własna lokalizacja Baire'a na zwartym K i regularność na zwartym L zapewniają kompletność argumentu bez domyślnej zupełności E. Bez dopisywania nowej wersji twierdzenia.

Statyka: 22/22 unikatowe etykiety, 19 dowodów, 19/19 lokalnych odsyłaczy, 32/32 wystąpień kwalifikowanych (31 różnych celów) w 16 odczytanych plikach właścicieli, 0 bezpośrednich kwalifikowanych odsyłaczy powrotnych AZ1-12 w tych plikach. Prefiksy parsera sprawdzone, w szczególności GT-11. Środowiska zbilansowane. Kontrola statyczna nie zastępuje wykonania globalnego resolvera. Brak środowisk przykładów w szkicu, formalne E3/DG-01 pozostają otwarte. Pełny przegląd archiwów, testy wykonawcze, kompilacja i odbiór PDF szkicu nie wykonane. Bez zmiany źródła, bez aktywacji i zmian ITER6.

Wynik: pierwsza czysta stabilizacja PASS (1/2), R3 21/21, S3 21/21. Następnie drugi czysty odczyt całego rozdziału, potem sceptyczny odbiór.
