# AA-05 — integracja odebranego uzupełnienia (2026-12-06)

Stary blob rozdziału: 97a212c6946ca6a093e57759e246d7eef985925c; zaakceptowany szkic: 4426d6c1d0637b73e908ca18f15f986f5af6e32c; nowy blob rozdziału: c9633b67f7be95c2a9cdfb13a3acada0e19fc5db.

Odbiór merytoryczny: dwa pełne odczyty stabilizacyjne i sceptyczny odbiór E3/DG-01 w `drafts/pl/abstract_algebra/PLAN_UZUPELNIEN_AA.md`. Przeniesiono dwie części bez zmian treści: Zassenhaus–Schreier przed komutatorami, prostota grup alternujących po istniejącym argumencie o nierozwiązalności. Po usunięciu obu dodanych części uzyskano bajtowo identyczny poprzedni tekst. Zachowano wszystkie etykiety, dowód prostoty A5 i wcześniejsze dowody. Przed integracją przeszukano 26 aktywnych rozdziałów AA (migawka 79eead59a68e36a69c9c972b45ea307aef82fc50) według nazw nowych wyników i ośmiu etykiet: brak trafień. Wcześniejsza celowana kontrola AT/KAT/TG nie wykazała drugiego pełnego opracowania; pełne archiwum biblioteki pozostaje poza zasięgiem tej kontroli.

Manifest: poprzedni SHA-256 i długość zgodne z pobranym źródłem; nowy SHA-256 a60296d3e6fe01a35df7654f0e3d67e42f9a25d2bd904cc685a0dc31d780b089, 44327 bajtów. W rozdziale 35 wystąpień etykiet, wszystkie unikalne. Dodano 5 dowodów, 2 przykłady, 8 etykiet; bez zmian liczby rozdziałów. Szkic pozostaje poza książką jako źródło dowodów audytowych do czasu odbioru technicznego.

Formalne E3 i DG-01 nowej wersji: oczekują na CI i kontrolę PDF. Historyczne dowody odbioru poprzedniego bloba zachowano. Odczyty zależności w pozostałych rozdziałach należy uzgodnić na nowym blobie, bez ponawiania pełnych audytów niezmienionych dowodów. Globalny audyt całego AA po zakończeniu całej rozbudowy.

## Pierwszy CI po integracji

Run 47633988233: 3724 testy, 1 niepowodzenie; test AA-05 oczekiwał 27 zamiast 35 etykiet. Run 47633988244: 5396 testów, 4 niepowodzenia — ten sam test AA-05 oraz trzy wystąpienia historycznej regresji AF-24/DT (oczekiwany skrót nierówności Cauchy'ego–Schwarza). Bramki notacyjna 47633988231 i terminologiczna 47633988229 PASS. Kompilacja końcowa niepotwierdzona.

Zaktualizowano ścisłe oczekiwane liczby etykiet (35) i dowodów (19), dodano wymóg obecności ośmiu nowych etykiet; zachowano wszystkie poprzednie testy. Dołączono regresje redukcji nośnika w A5–A8 oraz lematu Zassenhausa na wszystkich parach podgrup normalnych w S3, A4 i D8, zgodnie z wcześniejszymi kontrolami szkicu. Nowy CI oczekuje. Nie zmieniano źródeł DT/AF ani ich testów: pozostają poza przydziałem tej sesji. TeX AA-05 bez zmian, stabilizacja pozostaje 2+1.

## Odbiór techniczny (2026-12-06)

- Run 47634548908, commit 2577fba131a83bd429711d087da20e6d741d2ae3: 3726 testów, OK; manifest, kompilacja wszystkich pięciu książek algebry i upload artefaktu PASS. Bramka notacyjna 47634548897 PASS.
- Artefakt 15981198298 pobrano i rozpakowano; validated-revision.txt wskazuje dokładnie 2577fba131a83bd429711d087da20e6d741d2ae3. abstract_algebra.pdf ma 218 stron. Render i odczyt stron fizycznych 43–53 (cały AA-05): poprawny skład wzorów, nagłówki, rysunek, ciągłość dowodów, brak nakładania i nierozwiązanych znaczników ??. W logu AA brak Overfull i ostrzeżeń LaTeX o niezdefiniowanych odsyłaczach. Nowe jednostki na stronach 46–47 i 50–51.
- Ogólny run 47634548939: 5398 testów, trzy niepowodzenia, wszystkie historyczna regresja AF-24/DT (sam test i dwie odziedziczone wersje). Nie jest to globalny PASS. Dedykowany CI i PDF AA spełniają bramkę rozdziału; DT/AF-24 pozostawiono innemu zakresowi pracy.
- Porównano wszystkie 26 aktualnych źródeł AA z migawką zweryfikowaną przez CI: identyczne bloby. Zweryfikowano 12 rozdziałów z zarejestrowaną zależnością od AA-05 (AA-06–17). Usunięcie obu dodanych części przywraca bajtowo identyczny stary tekst. Cztery wystąpienia odsyłaczy AA-06 do AA-05 (aa:prz:d8-nilpotent, aa:lem:upper-lower dwukrotnie, aa:tw:pgroup-nilpotent) zachowują cele i treść. Pozostałe 11 rozdziałów nie zawierają bezpośrednich ref/eqref lub atlasref AA-05 do starych etykiet. Uzgodniono bloby zależności w obu rejestrach, zachowując ślad poprzedniego bloba i dowody audytowe. Nie ponawiano odczytów niezmienionych rozdziałów.

Formalny E3 i DG-01 AA-05: PASS na blobie c9633b67f7be95c2a9cdfb13a3acada0e19fc5db. Następny blok: AA-07 — iloczyny wolne. Globalny audyt całego AA po domknięciu rozbudowy; pełna kontrola archiwalnych duplikatów nadal otwarta.
