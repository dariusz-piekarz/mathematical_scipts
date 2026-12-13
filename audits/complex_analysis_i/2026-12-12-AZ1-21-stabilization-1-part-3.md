# AZ1-21 — pierwsza stabilizacja, partia 3

Odczyt 499aaf1f12580999d5eebc86c59cbeb1dbc7585f, blob eb364e00378b724a096b8c7fa1d8222c8c03536a. Porównano ze źródłem 840ecf56cf3a47cffaa5fc5cceb0cc08a95682d6 (c3803d38dd8f4657fd5ebff3f067b90ef99c4c40): sekcje 1–2 i 5 identyczne, zmiany ograniczone do sekcji 3–4. Rewalidacja ręczna zmienionych jednostek i styków, bez powtarzania odczytu niezmienionych dowodów.

| Korekta z partii 2 | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| 01–03 | PASS | PASS | promienie spełniają hipotezy; majorant g_n dominuje dane brzegowe; średnia h_n ograniczona do otwartego dysku |
| 04–07 | PASS | PASS | nośnik w dziedzinie, odległość od pustego zbioru, dodatni parametr, stałe jądro i lokalna klasa L¹ |
| 08 | PASS | PASS | typ T, C-liniowość i zgodna definicja PDE-07 |
| 09 | PASS | PASS | mnożenie nierówności przez zero w rozszerzonej prostej; całka Fubiniego na produkcie pozostaje określona |
| 10 | PASS | PASS | 0<s<1, domknięty dysk w U, skończoność średniej z oszacowania średnią po dysku |
| 11–12 | PASS | PASS | gradient, Hessian i reszta na dopuszczalnym zakresie; jednostajny błąd Taylora |
| 13–14 | PASS | PASS | test dowolny, test nieujemny rho_r(w-a) ma nośnik zwarty w dysku i całkę 1; sprzeczność przy ujemnym laplasjanie |
| 15–16 | PASS | PASS | skończony reprezentant w całkach; nośnik laplasjanu testu zawarty w K |
| 17–19 | PASS | PASS | przypadek pusty, ustalony epsilon, iterowana regularyzacja określona na U_eta; oba jądra mają nośnik w K, zbieżność L¹ na K |

Rewalidacja wszystkich 19 grup korekt zakończona lokalnie. Sprawdzono rzeczywiste styki: średnie po dyskach, lokalna aproksymacja L¹, reprezentant dystrybucyjny, zastosowanie do składania w sekcji 5. Zgodność bieżących blobów zależności z raportem partii 2 potwierdzona przez odczyt.

## Sekcja 5 — pierwszy czysty odczyt

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| thm:subharmonic-removable-singularity, twierdzenie i dowód | PASS | PASS | logarytmiczna poprawka nieujemnego parametru 1/n, u ograniczona z góry, wartość -∞ w a, warunki lokalne i nieidentyczna równość -∞; rodzina v_n ma wspólne ograniczenie z góry, regularyzacja supremum daje limsup; przedłużenia równe poza singletonem, jednoznaczność z reprezentanta; konieczność z półciągłości i zwartości |
| lem:subharmonic-holomorphic-laplacian, sformułowanie i dowód przez odwołanie | PASS | PASS | otwarte dziedziny, holomorficzność i rzeczywista klasa C²; kanoniczny AZ1-19 ma identyczne hipotezy, obejmuje F'=0; etykieta zachowana |
| thm:subharmonic-holomorphic-composition, twierdzenie i dowód | PASS | PASS | zwarty obraz K, U_delta, F_n z właściwą przeciwdziedziną, nieujemność laplasjanu, monotoniczna granica punktowa również -∞; warunek nieidentycznej równości -∞ sprawdzony osobno dla składowych stałych i niestałych z twierdzenia o odwzorowaniu otwartym i lokalnej całkowalności |
| Tekst ciągły sekcji 5 | PASS | PASS | brak wymogu lokalnej odwracalności, punkty krytyczne; zgodność terminologii |

Zależności sekcji 5: AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf (pełny dowód laplasjanu złożenia odczytany, pozostałe cele zgodne z odczytem naprawczym); AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c (hipotezy odwzorowania otwartego). Pozostałe zależności zgodne z partią 2.

## Bilans

Pierwszy odczyt lokalny 22/22 jednostek dowodowych (w tym jeden krótki dowód przez odwołanie), 5/5 sekcji; rewalidacja 10+19 grup korekt z partii 1–2, sekcja 5 bez nowych korekt. Nie zmieniono źródła w tej partii. Kontrola statyczna: 31 unikatowych etykiet, 52/52 lokalnych wystąpień ref rozwiązanych wewnątrz szkicu, 33 kwalifikowanych wystąpień (20 różnych celów) zinwentaryzowanych; środowiska zbilansowane. Nie uruchomiono produkcyjnego resolvera ani CI/PDF. Pełny skan archiwów i formalne rejestry pozostają otwarte. Odbiór lokalny pierwszego odczytu nie jest formalnym DK-01/DG-01 ani niezależną recenzją ludzką. Następnie drugi odrębny odczyt 22 jednostek i tekstu ciągłego, zaczynając od sekcji 1–2; potem sceptyczny odbiór.
