# AL-01–04 — odbiór techniczny i formalny, 06.12.2026

Odbiór merytoryczny 2+1 zakończony według [raportu zamknięcia](2026-12-06-AL-01-04-mathematical-closure.md). Nie powtarzano odczytów matematycznych. Zapis dowodów stabilizacji dotyczy lokalnie ponownie audytowanych jednostek po ostatniej naprawie oraz zachowanego pokrycia niezmienionego zakresu (AGENTS.md §5.1). Wydzielenie raportu AL-04-local-stabilization-02.md nie oznacza dodatkowego odczytu.

| Rozdział | Blob | Dowody | Bloki przykładów | Fizyczne strony PDF sprawdzone |
|---|---|---:|---:|---|
| AL-01 | 8a6f013ac7452532378293eb6fc01029806e424b | 24 | 21 | 5–20 |
| AL-02 | 1c73ece0e8677c04b029b49effb15c2ee9608454 | 16 | 8 | 21–31 |
| AL-03 | 640ffe69fe40434bd0fac40e3cd0bf5200ca20ac | 17 | 8 | 32–41 |
| AL-04 | c075855bcf6add675869b2af83c5b8c16e26f6ca | 15 | 10 | 42–53 |

Łącznie 72 dowody i 47 bloków przykładów, również odczyty rachunków w tekście, uwag i rysunków udokumentowane w raportach merytorycznych. Wszystkie cztery bloby i zależności zgodne z odbiorem. Zależności: AL-01 → AA-16, LST-26; AL-02 → AL-01, AA-16, LST-26–28; AL-03 → AL-01–02, AA-16; AL-04 → AL-01, AL-03. Bloby zewnętrzne: AA-16 c0ccd6903a604d28fa98c2e536dae5643c2561ef; LST-26 a67f45006dcf0a40cdb5d8b7b6f7b7d2947fa4d2; LST-27 6e84cc1c9e350373c0b075616688e892433ae3d4; LST-28 5df4256e45e73006a5e9f47b78e6a26138d1ad79. Istotne zależności przechodnie również niezmienione.

## Dowody techniczne
- Run 47674683452, job 146161614216, commit be3b61a7079c23ae6f2529a38b19af2f47a128c7: SUCCESS. Testy AL/TS, kompilacja do stabilizacji aux, kontrola artefaktu i odsyłaczy, oba manifesty i eksport PDF: PASS. Run 47674625719 na 0b79354d2664c53ac54e212412c3b4161a9e837f również SUCCESS.
- Artefakt 15998796351 linear-algebra-and-control-theory: pobrany w poprzedniej iteracji. Pełny linear_algebra.pdf, 255 stron, 2074080 bajtów. W poprzedniej iteracji wyrenderowano i obejrzano fizyczne strony 5–53, w tym rysunki: PASS. W bieżącej iteracji ponownie potwierdzono metadane PDF. Nie ponawiano renderowania niezmienionego pliku.
- Global code listings style run 47540774867, commit 25686f7932fdca9faeab139ad029e8b1c824cd68: SUCCESS, w tym sync_code_listings.py --check. W poprzedniej iteracji porównano bloby wszystkich 61 books/pl/*.tex i 34 application/config/preambles/*.tex, kanonicznego stylu i skryptu: identyczne. Nie uruchamiano ponownie.
- Bramka standardów dla ostatniego commitu zmieniającego źródła AL (26cbb12d1f88e6dca31d9da96ce0b6657c95054f) PASS (47673293482), terminologia PASS (47673293460). Późniejszy globalny gate 47674683479 FAIL: REVIEW AT-20, linia 529, embedding-context; zakres poza AL. Historyczne aplikacyjne 47673293483 FAIL, w tym regresje AT i kontrole czytnika/indeksu; nie uznano globalnego CI za zielone. Nie modyfikowano AT ani aplikacji, nie osłabiano bramek. Odbiór właściwego workflow AL/TS jest zielony. Globalne problemy pozostają jawne.
- Porównanie be3b61a... z bieżącą gałęzią przed zapisem: 12 commitów wyłącznie w raportach, rejestrach i planie, bez zmian wejść kompilacji.

## Decyzja
Formalny E3 i DG-01 dla AL-01–04 na ww. blobach, na podstawie udokumentowanego odbioru merytorycznego i właściwego CI/PDF. Nie jest to globalny odbiór spójności całej Biblioteki. Nie rozstrzygano opcjonalnej migracji lematu kardynalnego AL-02; nie dodano przykładów ani nowych treści. Następna partia AL-05–08 zgodnie z kolejnością katalogową, bez zmieniania zakresu innych sesji.
