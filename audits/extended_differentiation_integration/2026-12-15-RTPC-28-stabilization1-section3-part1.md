# RTPC-28 — pierwsza stabilizacja sekcji 3, partia 1 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization1-section2-part5.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: wprowadzenie do sekcji 3, thm:weak-primitive-derivative15b oraz ex:weak-primitive-no-common-null15b. Dwie jednostki, jeden dowód, jeden przykład.

- thm:weak-primitive-derivative15b — PASS. Typy przestrzeni X'', Y', X i zanurzenia J_X, skalaryzacje Dunforda i Gelfanda, skalarne twierdzenie Newtona–Leibniza także nad C, osobne zbiory wyjątkowe dla ustalonych testów. W przypadku Pettisa rozliczono F=J_X∘P, addytywność miary wektorowej, oszacowanie przyrostu przez półwariację po różnicy symetrycznej oraz jej jednostajną bezwzględną ciągłość. Ciągłość normowa P również na końcach.
- ex:weak-primitive-no-common-null15b — PASS. Dla e_t w nieośrodkowej przestrzeni Hilberta każda skalaryzacja jest zerowa poza przeliczalnym zbiorem, a całka Pettisa jest identycznie zerowa. Ewaluacja współrzędnej t wyklucza wspólny zbiór pełnej miary. Wersje Dunforda i Gelfanda mają poprawne przeciwdziedziny i pochodne słabe z gwiazdką równe zero; J_X(e_t) nie jest zerem. Nie utożsamiono oddzielnych równości skalarnych prawie wszędzie z punktową pochodną słabą.

Osiem celów odsyłaczy potwierdzono: RTPC-17 def:weak-curve-derivative14 (cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1), RTPC-24 def:dunford15b (46d373f8d6d110f224173456cf8a666173ca177d), RTPC-25 def:pettis15b i ex:pettis-not-bochner15b (88cbd3ebd86ad248036ba46e53c5c93a6ec53868), RTPC-26 def:gelfand15b (e1ffa1d80de8b2ad35a55ed10821a7b672377bc7), RTPC-03 rtpc:thm:ac-lebesgue (8e17a40b15e2d5a461a8f089388c51553dfbc8e2), RTPC-27 thm:pettis-vector-measure15b i thm:pettis-semivariation15b (9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77). Hipotezy zgodne. Bez pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 22/36 jednostek, 16/27 dowodów, 5/5 przykładów. Sekcje 1–2 odebrane. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 3, partia 2 — wspólny zbiór wyjątkowy przy ośrodkowości oraz pochodne słabe i słabe z gwiazdką przy całkowalnej majorancie normy. Jedno stwierdzenie i jeden dowód. Bez ponawiania partii 1.
