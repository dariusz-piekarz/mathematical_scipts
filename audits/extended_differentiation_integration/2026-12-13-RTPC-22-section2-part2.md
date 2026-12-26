# RTPC-22 — sekcja 2, partia 2 (13.12.2026)

Kontynuacja przydziału RTPC-DK01-22-2026-12-13 po b5fbf963a9cb8290ce284ce9c56e11f159ba7caa. AGENTS i standardy odczytane. Blob wejściowy 60e26d77bda210bf814e721caf2b9099a7c2231f zgodny. Porównanie pięciu jednostek z AF-15B 3ce034449f7298dd37e0e328a8e2b7a5749bf3d3 oraz migawką migracji ff37a5af61387f14f348b5300dbb49a2a80a991b: przykład ma ten sam rachunek i argument, różni się zapisem prefiksu całki i zmiennej; definicja Lp i wniosek L1 identyczne po normalizacji białych znaków. DCT zachowuje tezę i argument majoranty, silną mierzalność przejęto z osobnego lematu; dowód zupełności Lp z migawki migracji zgodny, historycznie ma mniej szczegółów i odsyła do argumentu diagonalnego. Zachowano wszystkie metody i rachunek przykładu, nie powtarzano jego obliczeń.

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| ex:bochner-continuous-functions15b | PASS | naprawione | Zupełna miara Lebesgue'a, X Banacha, dobrze określona funkcja, jawna aproksymacja prosta z prawym końcem, oszacowanie 1/n, ciągły funkcjonał wartościujący; zachowany rachunek i dopisane uzasadnienie granic, zerowej miary wspólnego punktu i końców. |
| thm:bochner-dct15b | PASS | naprawione | Majoranta jako mierzalny reprezentant, wspólny zbiór zerowy, mierzalność norm błędów, kryterium Bochnera, jawne hipotezy skalarnego DCT. |
| def:bochner-lp15b | PASS | naprawione | Zakres p i założenia, klasy równoważności, jawny kres istotny także przy zerowej mierze, niezależność normy od reprezentanta. |
| thm:bochner-lp-complete15b | PASS | naprawione | Jawne aksjomaty normy i działania na klasach, wybór reprezentantów i rosnących indeksów, mierzalność u, MCT i Minkowski, osobny przypadek p=infty, wspólne zbiory wyjątkowe, ogony, zupełność X, przejście do całego ciągu. |
| cor:bochner-l1-complete15b | PASS | naprawione | Identyfikacja z p=1, doprecyzowanie dowolnego ciągu Cauchy'ego i granicy przy oszacowaniu podciągu. |

Zależności: ME-04 5909ede35bd1d0a5aede12c5c994003fd69d88a2 (thm:lebesgue-exists), ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b (thm:dct, thm:mct, thm:riemann-to-lebesgue), ME-14 c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5 (def:lp-14, def:linf-14, thm:minkowski-14, cor:lp-normed-14, lem:esssup-14), FA-12 1054d3936c5cb3977bf7075087c242ea97add9e7 (prop:ck-banach12). Cele istnieją w źródłach; nie jest to produkcyjny resolver.

Commit 4b8c88f809639383a2ae71a166ab5d77e116f78a, blob c3a269334c48ccd002c1da014adb040ecce2bc26. 21 reguł zamian, 25/25 etykiet w tej samej kolejności, bilans środowisk PASS. Ponowny odczyt potwierdza identyczność prefiksu przed przykładem i sufiksu od podsekcji Fubiniego. Łącznie 17/23 jednostek i 8/12 dowodów naprawczo rozliczonych, 1/2 przykładów w audycie naprawczym. Nie nadano czystej stabilizacji, formalnego E3/DG-01 ani CI/PDF. Wspólne rejestry bez zmian, RTPC-21 nie otwierano.

Następnie sekcja 2, partia 3: Fubini, zgodność Riemann–Bochner i kontrprzykład nieośrodkowy (3 jednostki, 2 dowody, 1 przykład). Szczególnie rozliczyć reprezentantów produktu, uzupełnienie miar, wspólny zbiór wyjątkowy i zbieżność przekrojów. Następnie sekcja 3: miara dowolna.
