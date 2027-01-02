# RTPC-28 — druga stabilizacja sekcji 4, partia 1 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization2-section3-part3.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: wprowadzenie do sekcji 4 i thm:weak-parametric-differentiation15b; jedno twierdzenie i jeden dowód.

- Hipotezy — PASS: parametr rzeczywisty, otwarty przedział i punkt wewnętrzny, całkowalność każdego przekroju i funkcji reprezentującej pochodną. Dla Dunforda zbiór wyjątkowy różniczkowalności zależy od testu, zbiór wyjątkowy dominacji może zależeć także od przyrostu; majoranta dla danego testu jest niezależna od przyrostu. Gelfand ma niezależne funkcje h,d_h i analogiczne hipotezy dla testów z Y.
- Przejście graniczne — PASS: ustalenie A, testu i dowolnego ciągu dopuszczalnych niezerowych przyrostów; usunięcie skończonego początku i przeliczalnej sumy zbiorów wyjątkowych pozwala zastosować skalarną zbieżność zmajoryzowaną, także nad C. Kryterium ciągowe daje pełną granicę dla rzeczywistych przyrostów. Nie potrzeba wspólnego zbioru zerowego dla wszystkich testów lub przyrostów.
- Typy i topologie — PASS: pochodna Dunforda D_A(d) w X'' względem sigma(X'',X'), Pettisa P_A(d) w X względem sigma(X,X') przez tożsamość D_A(q)=J_X(P_A(q)), Gelfanda G_A(d_h) w Y' względem sigma(Y',Y). Wszystkie całki istnieją w zadanych przestrzeniach. Brak wymogu różniczkowalności w otoczeniu u i majoranty samych pochodnych jest uzasadniony.

Potwierdzono jawny hyperref thm:parametric-integral15a w RTPC-21 (blob 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3), którego hipotezy ciągłości w rachunku Riemanna odpowiadają kontrastowi we wprowadzeniu. Ponownie potwierdzono trzy zależności pojęciowe: RTPC-24 def:dunford15b (46d373f8d6d110f224173456cf8a666173ca177d), RTPC-25 def:pettis15b (88cbd3ebd86ad248036ba46e53c5c93a6ec53868), RTPC-26 def:gelfand15b (e1ffa1d80de8b2ad35a55ed10821a7b672377bc7). Brak zmian źródła, bez pełnego resolvera i CI/PDF.

Stan: druga runda 25/36 jednostek, 19/27 dowodów, 5/5 przykładów. Sekcje 1–3 odebrane bez zmian w drugiej rundzie. Czyste globalne stabilizacje 0/2 do odbioru pełnego przebiegu, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** druga stabilizacja sekcji 4, partia 2 — różniczkowanie w normie pod znakiem całki, oszacowanie jednostajne względem zbioru mierzalnego dla całek Bochnera, Birkhoffa, Pettisa, Dunforda i Gelfanda. Jedno twierdzenie i jeden dowód. Bez ponawiania partii 1.
