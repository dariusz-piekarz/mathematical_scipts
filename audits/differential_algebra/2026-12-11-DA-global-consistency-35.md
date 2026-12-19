# DA — końcowe rozliczenie zakresu aplikacyjnego, partia 35 (11.12.2026)

DA-owner. Run 48785431409, przypięta rewizja 23e5bcc1ef7d6b41113baecba40abe93df8e86bd. Odczyt logów wszystkich czterech jobs, bez nadawania globalnego PASS.

- request-identity PASS (149986208178).
- Linux (149986334125): 1499 testów, 1468 PASS, 17 FAIL, 14 SKIP, 0 nieuzgodnionych pominięć.
- Windows (149986334130): 1499 testów, 1351 PASS, 17 FAIL, 131 SKIP, 0 nieuzgodnionych pominięć.
- Identyczny zestaw 17 nieudanych asercji na obu platformach: 16 AT/AT-DG i 1 ALG-09 (test_generator.GeneratorTests.test_selection_closure). Nie stwierdzono nieudanej asercji DA w tych przebiegach. Preambuła kanoniczna PASS na obu platformach. Testy grafu i historycznych etykiet Galois/DA PASS.
- Produkcyjny indeks i graf PASS; 735 dokumentów, 18464 etykiet, 23924 rozwiązanych wystąpień (128 alias_resolved, 1778 external_resolved, 4 included_resolved, 22014 resolved), 0 nierozwiązanych i niejednoznacznych. Artefakt 16524230260. Nie przeliczano SCC tej rewizji, odrębna analiza partii 32 pozostaje przypięta do wcześniejszej migawki.
- Terminologia chart PASS: 43 dopuszczalne wystąpienia związane z kartami do gry, 0 nieoczekiwanych. To nie jest globalna bramka wszystkich standardów matematycznych.
- reader-ui (149986334147): pdfLaTeX i indeks PASS; rzeczywisty test Chromium potwierdził DA-03/04 (log 12:52:59.8617569Z: historical equation aliases hidden in reader; original source retained). Dalsze testy AM2-28/29 PASS; końcowy FAIL przy browser_reader_preview.py:901, host.count()==1 dla alg_17_jordan.html w LA-20. Ostatnie kroki czytnika SKIP. W Linux dalsze smoke tests/Explorer i końcowy triage SKIP z powodu 17 regresji.

Wszystkie trzy naprawy partii 33 potwierdzone. Na dodatkowo odczytanej rewizji 3ff190b560875b3c05e1e36ad9b5f15f66bdb314 źródła DA 19/19 i podrejestr DA w audit_registry.json identyczne z migawką CI. Nie naprawiano regresji AT/ALG/LA ani nie zmieniano kryteriów ich testów.

Rozróżnienie odbiorów: komplet lokalnego DA (M/E/CI/PDF, archiwa i spójność w udokumentowanym zakresie, rejestry, resolver, skierowane testy aplikacyjne DA) jest rozliczony. Pełny odbiór aplikacji Atlas pozostaje FAIL/OPEN — trzy joby nie przeszły, część testów nie wykonana. Nie przypisuje się globalnego certyfikatu DA na podstawie samego braku nieudanych testów DA. Przekazanie regresji właścicielom AT/ALG/LA do osobnego rozliczenia; AP może być kolejnym zadaniem po przyjęciu tak rozdzielonego odbioru. Bez zmian źródeł i rejestrów.
