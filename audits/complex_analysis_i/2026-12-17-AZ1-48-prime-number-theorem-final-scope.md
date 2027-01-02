# AZ1-48 — formalny odbiór rozszerzenia o twierdzenie o liczbach pierwszych

17.12.2026. Commit wejść `e73ad656213c24e49bad944a4d3c5e0fb0c84d0f`, aktywny blob `1f114e7d41a2110b93c340ff5b17e753be8f4d3f`. Baza zapisu `aa587db376f62420081fadb117aa52e3b886fdcc`: przyrost jeden commit HA-02 (nie jest właścicielem żadnej rzeczywistej zależności AZ1-48), bez zmian AZ I, jego manifestu ani wejść kompilacji. Bezpośrednio porównano 17/17 blobów jawnych i dodatkowych właścicieli (suma zależności poprzedniego R/S i nowego S3/R3). Zachowano historię i zmiany pozostałych właścicieli.

## Matematyka

Zachowane trzy odczyty delty (raporty preparation, repair, e3-dg01, s3-r3 i activation z 17.12.2026), 5/5 nowych jednostek i 5/5 dowodów, R3 i S3 osobno 5/5, E3 0/0 samodzielnych przykładów. Łącznie 15 jednostek, 14 dowodów, siedem sekcji. Poprzedni formalny odbiór 10 jednostek/9 dowodów zachowany. Dwie czysto składowe zmiany rozliczono w technical-repair; bez powtórnego czytania matematyki. Nie wprowadzano nowych jednostek po odbiorze.

## Technika

- 50176680992 PASS (job 154738804070), 43 rozdziały, shared-listings i scope PASS; 50176680922 manifest/migracje PASS, AUX/TOC stabilne. Bez kompilacji niezwiązanych skryptów.
- 582 strony fizyczne A4; AZ1-48: druk 545–556 (fizyczne 554–565), oględziny 12/12 i granicy 566, poprawiony wystający wzór i zakładka PDF. Artefakt 17173457097, SHA256 8875619aba873d813652eab5f8000ed5cf845788d0aa25716df2a065686ea620; brak overfull, ostrzeżeń hyperref i niezdefiniowanych odsyłaczy w końcowym logu. ZIP SHA256 1c8c8cac777800002afb5be77bff4c7d26ae2a40ff20decae6853e6841c2e358; sprawdzony z pobranym archiwum. Sumy AUX/TOC po przebiegach 2 i 3 są identyczne. Oględziny renderowanych stron potwierdzają usunięcie usterki oraz brak obcięcia i nachodzących bloków.
- 50176681022 (job 154738522785): 810 dokumentów, 19833 etykiet, 4153 external_resolved; 0 nierozwiązanych, 0 niejednoznacznych, 0 kolizji wewnątrz skryptu. Zakres AZ I PASS; globalny workflow FAIL wyłącznie przez 4 wystąpienia terminologiczne w archiwalnym DG. Globalna terminologia 50176680907 FAIL, niezależna od odbioru AZ I; nie zaliczamy jej. Bez ponawiania resolvera ani PDF.

## Formalizacja

W czterech istniejących rejestrach: E3 i DG-01 formalnie przyjęte dla aktualnego bloba, R/CI/PDF PASS zakresowo, historia poprzednich odbiorów zachowana. S pozostaje do końcowego globalnego S po aktywacji 50 rozdziałów. J/O bez awansu; pole audit_status inwentaryzacji ma charakter historycznego snapshotu, a aktualne reguły są w rejestrze kanonicznym. Nie zmieniano żadnego aktywnego źródła ani jego manifestu po odbiorze.

**AZ1-40 — Następnie:** teoria Nevanlinny; przygotowanie, następnie tylko trzy uzgodnione audyty i odbiór techniczny.

Uzgodnienie tuż przed zapisem: `aa587db376f62420081fadb117aa52e3b886fdcc` → `c77b1c429b1b64b81fd6d5a71cc6c7b658e8ff1e`, jeden commit wyłącznie w planie DG i nieaktywnym materiale TD4; bez zmian AZ I, rejestrów i rzeczywistych właścicieli zależności. Zachowano wszystkie zmiany; rodzic zapisu `c77b1c429b1b64b81fd6d5a71cc6c7b658e8ff1e`.
