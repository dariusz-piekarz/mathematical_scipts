# RTPC-28 — pierwsza stabilizacja sekcji 4, partia 1 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization1-section3-part3.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: wprowadzenie do sekcji 4 oraz thm:weak-parametric-differentiation15b, jedno twierdzenie i jeden dowód.

- Dunford — PASS: przekroje i funkcja d całkowalne skalarnie, parametr rzeczywisty, właściwa kolejność kwantyfikatorów dla testu, punktu i przyrostu. Dla dowolnego ciągu dopuszczalnych niezerowych przyrostów dążących do zera odrzucamy skończony początek, a następnie przeliczalną sumę zbiorów wyjątkowych dominacji i zbiór wyjątkowy różniczkowalności dla ustalonego testu. Skalarne twierdzenie o zbieżności zmajoryzowanej po A (także nad C) i kryterium ciągowe dają granicę dla wszystkich przyrostów. Wynik należy do X'', zbieżność w sigma(X'',X').
- Pettis — PASS: przy dodatkowej całkowalności Pettisa wszystkich przekrojów i d, identyczność D_A(q)=J_X(P_A(q)) zapewnia pochodną w X i zbieżność w sigma(X,X').
- Gelfand — PASS: niezależna funkcja h i d_h o wartościach w Y', osobna majoranta i promień dla ustalonego y. Ten sam argument ciągowy działa dla ewaluacji na Y, a granicą jest G_A(d_h) w sigma(Y',Y). Nie wymagamy wspólnego zbioru zerowego dla nieprzeliczalnej rodziny testów ani przyrostów.
- Zakres — PASS: różniczkowalność tylko w u wystarcza; dominacja dotyczy ilorazów różnicowych, nie pochodnych w otoczeniu. Nie wnioskujemy o różniczkowalności normowej ani o ciągłości pochodnej.

Jawny cel hyperref thm:parametric-integral15a potwierdzono w RTPC-21 (blob 0c7bc3f997284e84aafd2e0b6f2cfaecdb3454c3); porównanie z rachunkiem Riemanna odpowiada hipotezom ciągłości. Definicje całek z RTPC-24/25/26 zweryfikowane w poprzedniej sekcji pozostają obowiązujące. Bez pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 25/36 jednostek, 19/27 dowodów, 5/5 przykładów. Sekcje 1–3 odebrane. Partia 1 sekcji 4 PASS bez zmian. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 4, partia 2 — różniczkowanie w normie pod znakiem całki, w tym jednostajność względem zbioru mierzalnego. Jedno twierdzenie i jeden dowód. Bez ponawiania partii 1.
