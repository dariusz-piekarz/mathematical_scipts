# RTPC-28 — pierwsza stabilizacja sekcji 2, partia 1 (15.12.2026)

Przydział RTPC-DK01-28-2026-12-15. Kontynuacja 2026-12-15-RTPC-28-stabilization1-section1.md. Blob wejściowy i końcowy 2bd8d2aec084298b8f70eee1e576cf68cda751b0 (bez zmian w źródle). Zakres od początku sekcji 2 do końca rtpc:lem:FTC-Lipschitz-Banach; pięć jednostek i cztery dowody.

- def:ac-curve15b — PASS: kwantyfikatory, rozłączne wnętrza, ciągłość i przypadek Lipschitza również ze stałą zero.
- thm:bochner-lebesgue-differentiation15b — PASS: aproksymacja prosta z sumowalnymi błędami L1, wspólny zbiór punktów Lebesgue'a, jednostronne przedziały i oba znaki przyrostu; normowa pochodna i bezwzględna ciągłość bez RNP.
- thm:ac-curve-representation15b — PASS: skończoność, addytywność i bezwzględna ciągłość wariacji, rozszerzenie miary z algebry w metryce różnicy symetrycznej, niezależność aproksymacji, addytywność i dominacja. Reprezentacja przy RNP oraz niezależna implikacja z pochodnej normowej prawie wszędzie (mierzalny zbiór zbieżności ilorazów, majoranta przez pochodną wariacji, skalaryzacja).
- rtpc:cor:ac-curve-exact-variation — PASS: obie nierówności, przypadek u=v, brak zbędnego założenia RNP.
- rtpc:lem:FTC-Lipschitz-Banach — PASS: mierzalne przybliżenia ilorazów, granica punktowa na mierzalnym zbiorze Cauchy'ego, ograniczenie normy także dla L=0, całkowalność i reprezentacja przez skalarne Newtona–Leibniza.

Cele sześciu różnych odsyłaczy ref oraz jednego atlasref zweryfikowano: dwa lokalne (thm:bochner-lebesgue-differentiation15b, thm:ac-curve-representation15b), trzy w RTPC-22 (rtpc:lem:strong-measurable-limit, rtpc:def:bochner-arbitrary-measure, rtpc:thm:bochner-arbitrary-measure; blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff), jeden w RTPC-03 (rtpc:thm:ac-lebesgue; blob 8e17a40b15e2d5a461a8f089388c51553dfbc8e2) i jeden w GMT-02 (thm:lebesgue-diff-25; blob 3cc5e673bc5ea8f56ccdfecd205765d024695342). Sprawdzono lokalnie zgodność hipotez. Bez pełnego resolvera i CI/PDF; sekcji 1 nie ponawiano.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 12/36 jednostek, 10/27 dowodów, 1/5 przykładów. Partia 1 sekcji 2 PASS bez zmian. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 2, partia 2 — lemat o dzieleniu miary bezatomowej i podstawowy dowód charakteryzacji RNP przez krzywe Lipschitza. Bez ponawiania partii 1.
