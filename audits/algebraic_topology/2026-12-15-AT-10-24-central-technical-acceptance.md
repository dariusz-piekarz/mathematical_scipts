# AT-10/24 — centralny odbiór techniczny (15.12.2026)

PR #72, kandydat b67400a7397cf44bf4e9761d957d671272e829ca, drzewo merge 5f361de93e8f836c06f5802879b6a901ed38a0c3. CI/PDF na izolowanej gałęzi w 327cc237995cb6fda61b293690d93db97cf39060; różnica ograniczona do markera CI i dedykowanego workflow, bez zmiany wejść merytorycznych.

- CI/PDF [49569288735](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49569288735) PASS: 221/221 regresji AT, 9/9 testów audytora zależności, struktura i etykiety, trzy przebiegi pełnego AT. Brak nierozwiązanych odsyłaczy i overfull hbox według bramki.
- [49568402593](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49568402593) PASS: zakresowy resolver, terminologia, routing; bez ponawiania pełnego resolvera. Gradacja i zwartość ciągowa PASS.
- [PDF 16895022767](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49569288735/artifacts/16895022767): 884 strony. Oględziny w montażu: AT-10 fizyczne 212–230 (19/19), AT-24 fizyczne 594–623 (30/30), szczegółowe oględziny 605–608, nowe jednostki na 605–606, poprawiony zapis Čecha na 220. Brak widocznych dużych usterek układu. Nie jest to ręczny test interakcji w aplikacji.
- AT-10 004cafe54acbb1e3545535f8cd9b843ed12ea79a: dokładnie dwie zmiany typograficzne. AT-24 2dcf32c8c5cf2cb7550e73a66e3d37c92cdd6171: trzy nowe jednostki, 122 wiersze, dwie korekty leksykalne w historycznym dowodzie; po odjęciu bloku i odwróceniu tych korekt źródło identyczne z historycznym. Materiał R3/S3, teoria 2+1, przykład 1+1, merytoryczne E3 i DG-01 przyjęte z wcześniejszych raportów, nie ponawiano matematyki.
- 18/18 unikatowych bezpośrednich pinów zgodnych. Delta AT-11→10, AT-23/25/26/28→24: 5/5, 34/34 jawnych odsyłaczy, wszystkie historyczne etykiety zachowane. Aktualizacja 32 aktywnych pól pinów w czterech rejestrach; historyczne oględziny konsumentów zachowane, nie przypisano im nowych oględzin. Globalny graf niejawny odrębnie.

E3, verified, CI/PDF: formalizacja na wskazanych blobach. Integracja PR #72 oczekuje. Globalne S, archiwa i ręczna kontrola aplikacji pozostają otwarte. Nie ponawiano 287 historycznych relacji ani niezmienionych kompilacji.
