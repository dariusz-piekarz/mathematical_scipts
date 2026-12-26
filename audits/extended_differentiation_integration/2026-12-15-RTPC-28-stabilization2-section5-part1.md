# RTPC-28 — druga stabilizacja sekcji 5, partia 1 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization2-section4-part4.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: def:bochner-sobolev15b i thm:bochner-sobolev15b, dwie jednostki i jeden dowód.

- Definicja — PASS: zupełna miara Lebesgue'a, klasy Bochnera dla wszystkich 1≤p≤∞, zanurzenie w L1 na skończonym przedziale, istnienie całek po pomnożeniu przez ograniczone funkcje testowe. Niezależność od przedstawicieli, poprawność testów rzeczywistych także nad C i odróżnienie pochodnej dystrybucyjnej od punktowej słabej.
- Reprezentacja implikuje pochodną dystrybucyjną — PASS: przedłużenie g zerem na końcach, bezwzględnie ciągła pierwotna Bochnera z pochodną normową prawie wszędzie, skalarne całkowanie przez części dla każdego funkcjonału, przeniesienie przez całkę i rozdzielanie punktów; stała znika w całce z pochodną testu.
- Implikacja odwrotna — PASS: w=f-G jest w L1, zerowanie całek z pochodnymi testów. Normalizacja psi_0 i funkcja pierwotna testu o całce zero mają poprawne własności nośnika. Wektor c jest całką Bochnera. Dla dowolnego testu liniowego funkcja skalarna x'(w-c) zeruje wszystkie całki z rzeczywistymi funkcjami testowymi; argument z gładkim jądrem o całce 1 i punktami Lebesgue'a jest poprawny, także w przypadku zespolonym. Istotna ośrodkowość zakresu w-c pozwala dobrać przeliczalną rodzinę normującą z X' (normy 1 w przypadku niezerowej podprzestrzeni). Przeliczalna suma zbiorów wyjątkowych daje równość wektorową prawie wszędzie, również przy Z={0}.
- Jednoznaczność — PASS: ciągłe reprezentanty zgodne prawie wszędzie są zgodne na całym domkniętym przedziale, także na końcach; pochodne normowe reprezentacji identyfikują jednoznacznie klasę g. Brak konieczności RNP wynika z różniczkowania całki Bochnera, a nie z ogólnego twierdzenia o krzywych bezwzględnie ciągłych.

Potwierdzono trzy jawne cele odsyłaczy: def:bochner-lp15b i thm:pettis-meas15b w RTPC-22 (blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff; sprawdzono konstrukcję funkcjonałów normujących w dowodzie) oraz lokalne thm:bochner-lebesgue-differentiation15b. Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan: druga runda 30/36 jednostek, 23/27 dowodów, 5/5 przykładów. Dotychczas bez korekt w drugiej rundzie. Czyste globalne stabilizacje 0/2 do odbioru pełnego przebiegu, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** druga stabilizacja sekcji 5, partia 2 — oszacowania przyrostu reprezentanta Sobolewa, zupełność W^{1,p} i operatory śladu. Dwie jednostki i dwa dowody. Bez ponawiania sekcji 1–4 ani partii 1.
