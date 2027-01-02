# DA-04 — sceptyczny odbiór teorii i diagnostyka CI

2026-12-07. Aktualny blob bf0dd0d54eb63cb980365a2e8722c443555b3d1b; zależności DA-01 88b323410312d10d60d9fd39bf99ce2b6f4002b7, DA-03 88f0a55b7e85425a9d0e78c9cf2d92c31683ad3f. Odbiór dotyczy zmienionych fragmentów, nie ponawia 12 dowodów historycznie odebranych w AA-45.

## Próby podważenia zmienionej teorii
1. Wstęp: brak nowych stałych jest konieczny dla zejścia po wieży Liouville'a; nie jest tu twierdzeniem o dowolnych rozszerzeniach. Odsyłacz DA-03 wskazuje dokładnie twierdzenie o tym zakresie. Zapowiedź nie nakłada sztucznej liczby całek.
2. Biegun: kontrprzykład r=1, h=s=1/x ma wszystkie pozostałe założenia lematu (C(x), a=0, dokładnie prosty biegun s), a jednocześnie rozwiązanie r jest regularne. Nie można go użyć jako kontrprzykładu do kryterium hiperwykładniczego bez nowych stałych: przy Dt=t/x przestępny t daje nową stałą t/x. Uwaga nie formułuje takiego wniosku.
3. Przedziały: wykluczenie elementarnej funkcji pierwotnej e^x/x na dowolnym niepustym otwartym przedziale po dowolnej stronie zera jest lokalne; identyczność dwóch funkcji wymiernych w zarodku wymusza identyczność w C(x). Dla podstawienia x=e^u, obraz log(I) nie przecina zera, zaś pochodna złożenia wynosi e^u/u. Nie zakłada się przedłużenia hipotetycznej funkcji pierwotnej przez osobliwość.
4. Przypadek algebraiczny: y²=1-x⁴ oznacza, że y i 1/y są niezerowymi elementami ciała i obie ich pochodne logarytmiczne należą do C(x). Ich algebraiczność nie obala definicji hiperwykładniczości, lecz uniemożliwia użycie kryterium dla przestępnego generatora. Dowód eliptyczny stosuje Liouville'a bezpośrednio w K i osobny argument lokalny; nie ma błędnego porównywania niezależnych potęg y.
5. Residua: baza gamma_nu nad Q jest wybierana w skończenie wymiarowej rozpiętości c_j; warunek całkowitości rzędów dotyczy także biegunów. Wspólny mianownik pozwala zbudować U_nu w K^×; brak biegunów implikuje stałość zespoloną, nie rzeczywistość. Zerowość części logarytmicznej wynika z dU_nu=0, a nie tylko z zaniku residuów. Uwaga zachowuje tę różnicę.

Sceptyczny odbiór teorii: 5/5 PASS; procedura 2+1 zakończona. Odbiór przykładów 1+1 zakończony w poprzednim raporcie (5/5 z zachowaniem historycznych rachunków). Wszystkie 12 dowodów pozostają niezmienione. TeX niezmieniony. Lokalny odbiór merytoryczny zakończony.

## Diagnostyka CI
Rewizja źródłowa af688fb41c103c376223342bb1f9b0ac9ddee2e1. Algebra books validation 47926923591, job 147004642910: manifesty PASS, 3730 testów PASS, kompilacja do stabilizacji plików pomocniczych PASS; log potwierdza differential_algebra.pdf 65 stron, 695507 bajtów. Artefakt 16106164447. PDF nie został jeszcze wizualnie odebrany.

Algebra split regression 47926923462, job 147004642320: 5403 testy, 5 niepowodzeń. Z logu:
- test_algebraic_geometry_monolith_sync.ALGGlobalIntegration.test_monolith_matches_all_canonical_chapters (chapter=0 i chapter=4);
- test_distribution_theory_foundations.DistributionFoundationsRegression.test_inherited_chapter_regressions (layout canonical i restructured, historical_chapter=24), oba wywołują test_FA24_kernel_correspondence_01;
- test_functional_analysis_ch24.Chapter24.test_FA24_kernel_correspondence_01.

Żadne z pięciu zidentyfikowanych niepowodzeń nie dotyczy bezpośrednio DA-04. Nie zmieniano ALG/DT/AF ani testów należących do tych skryptów. Globalna regresja pozostaje FAIL; nie jest to lokalny błąd matematyczny DA-04. Pozostaje wizualny odbiór PDF, formalny zapis E3/DG-01 i globalna kontrola spójności/aplikacji. Nie oznaczać pełnego CI jako PASS.
