# RTPC-28 — druga runda stabilizacji, sekcja 2, partia 1 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization2-section1.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: wprowadzenie do sekcji 2, pięć jednostek i cztery dowody. Niezależny odczyt aktualnego tekstu bez zmian.

- def:ac-curve15b — PASS: kwantyfikatory, rozłączność wnętrz, ciągłość wynikająca z jednego przedziału, przypadek L=0 w implikacji Lipschitz => bezwzględna ciągłość.
- thm:bochner-lebesgue-differentiation15b — PASS: aproksymacja prostymi z sumowalnymi błędami L1, wspólny zbiór wyjątkowy dla przeliczalnej rodziny funkcji skalarnych, przedłużenie zerem, jednostronne przedziały kontrolowane przez średnie symetryczne, granica górna oszacowana przez 2||f(t)-f_n(t)||. Oba znaki przyrostu poprawne. Bezwzględna ciągłość z oszacowania sumy przyrostów przez całkę normy.
- thm:ac-curve-representation15b — PASS: skończoność, addytywność i bezwzględna ciągłość wariacji bez RNP. Dominująca miara nu z gęstością V', algebra przedziałów półotwartych z singletonem a, niezależność definicji, aproksymacja zbiorów borelowskich i Lebesgue'a w mierze nu, rozłącznianie przybliżeń i addytywność przeliczalna przez kontrolę ogona. Zastosowanie RNP dopiero po konstrukcji miary o skończonej wariacji. W kierunku bez RNP silna mierzalność reprezentanta pochodnej przez zbiór Cauchy'ego, dominacja przez V', skalarne twierdzenie Newtona–Leibniza i rozdzielanie punktów dają reprezentację dla każdego t.
- rtpc:cor:ac-curve-exact-variation — PASS: górne oszacowanie przez normę całki, dolne z pochodnej funkcji wariacji i skalarnego Newtona–Leibniza; przypadek u=v, brak zależności od RNP.
- rtpc:lem:FTC-Lipschitz-Banach — PASS: ilorazy z dodatnimi przyrostami i zerowym przedłużeniem, jednostajna aproksymacja prostymi na dwóch częściach przedziału, mierzalny zbiór zbieżności, ograniczenie normy przez L, identyfikacja z pochodną prawie wszędzie. Reprezentacja po wszystkich podprzedziałach przez skalaryzację także nad C.

Siedem różnych celów odsyłaczy potwierdzono: dwa lokalne (thm:bochner-lebesgue-differentiation15b, thm:ac-curve-representation15b), trzy RTPC-22 (rtpc:lem:strong-measurable-limit, rtpc:def:bochner-arbitrary-measure, rtpc:thm:bochner-arbitrary-measure; blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff), RTPC-03 rtpc:thm:ac-lebesgue (8e17a40b15e2d5a461a8f089388c51553dfbc8e2) i GMT-02::thm:lebesgue-diff-25 (3cc5e673bc5ea8f56ccdfecd205765d024695342). Bez pełnego resolvera i CI/PDF.

Stan: druga runda 12/36 jednostek, 10/27 dowodów, 1/5 przykładów, bez zmian źródła. Pierwsza runda zakończona z korektami. Czyste globalne stabilizacje 0/2 do odbioru całego przebiegu; DG-01 in_progress, E0.

**RTPC-28 — Następnie:** druga stabilizacja sekcji 2, partia 2 — dzielenie miary bezatomowej i główny dowód charakteryzacji RNP przez różniczkowalność krzywych Lipschitza. Dwie jednostki i dwa dowody. Bez ponawiania sekcji 1 i partii 1.
