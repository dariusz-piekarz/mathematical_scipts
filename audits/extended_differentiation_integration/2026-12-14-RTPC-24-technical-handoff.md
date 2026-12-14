# RTPC-24 — odbiór techniczny i przekazanie centralne (14.12.2026)

Przydział RTPC-DK01-24-2026-12-14; kontynuacja sceptycznego odbioru f22257697c905c3518e99d55bfde7b39a50b3929, commit dde35924555e930fc3ba0524a59c580b05d668d2. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, standardy, plan globalny, inwentaryzacja, rejestry, CI_ZADANIA_ODBIORU i CI_ZAKRESOWE_SCALANIE odczytane. Aktualny źródłowy blob 7201e4ca5cf8dcc6a5eb490ae9d1f1e7dca43a49, ostatni commit źródłowy 4ff04761b6f003315dd0a80abd9ab48c350ae02a, bez zmian. Zachowane odbiory merytoryczne: R3/S3 7/7 osobno, teoria 6/6 (2+1), dowody 4/4, przykład 1/1 (1+1). Bez ponawiania matematyki.

## Dowody wykonawcze na ostatnim commicie źródła

- 49246938225 Canonical content index and reference checks: success.
- 49246938245 Migrated integration theory regressions: success.
- 49246938377 Functional analysis — chapter 15B audit (migrated): success.
- 49246938142 (AF-15), 49246938428 (AF-14), 49246938291 (AF-15A): success.
- 49246938150 Mathematical notation and terminology gate, 49246938220 Polish mathematical terminology, 49246938493 grading, 49246938200 chart terminology, 49246938259 sequential compactness: success.
- 49246938202 Mathematical analysis I validation: success; 49246938184 AM II validation: in_progress w odczycie, bez nadawania PASS.
- 49246938384 Scoped CI structural change router 2/3: failure, job 151507119284, log ValueError: Unregistered CI book routing: ['complex_analysis_i']; job rtpc-fsg skipped. Centralna infrastruktura, znany defekt również z RTPC-21–23, nie nowy błąd matematyczny rozdziału. Nie zmieniano routera.
- Późniejsze commity raportowe f6e6aa6, ed21cf7, dde3592 nie mają przebiegów push; nie zastępują wejścia źródłowego.

## Wspólny odbiór produkcyjny RTPC/FSG

Workflow rtpc-fsg-validation.yml (blob 4000c49f88404785b21532535ec4bb008af4c9b9) obejmuje siedem książek, bez izolowanego RTPC-24; mechanizm cache AM2 zachowany. Poprzedni przebieg 49167526475 (żądanie RTPC-21) zakończył się failure w Check final seven PDFs. Nowszy 49237079943 (head b0f07c0bb0fb7f53690ea63e76b18a0ff8e9850f, RTPC-22) również zakończył się failure w tej samej bramce, job 151474641570. Log końcowy: trzy Overfull hbox — RTPC-21 linia 621, 110.854 pt; RTPC-22 linia 515, 2.46552 pt, oraz linie 592–598, 24.33257 pt. Lokalizację potwierdzają komunikaty otwarcia plików w logu końcowej kompilacji. RTPC-21 nadal blob 912d8a0c984a5cd26ad2ff247aed9d5e6096880c, wzór w liniach 617–621 nadal w jednym wierszu. RTPC-22 nadal abae741bd98819c52b65116c024aacadcc3ec179. Znane defekty techniczne przekazane centralnie; nie zmieniano wcześniej przekazanych źródeł. Żądanie odczytu listy przebiegów po workflow odrzucone przez konektor, ale odczyt konkretnego przebiegu, jobs i logów powiódł się.

Nie zlecano kolejnego pełnego CI na nieusuniętych defektach: zgodnie z AGENTS §2.1 wspólna bramka ma zostać wykonana raz po naprawieniu zgłoszonych przepełnień i uzgodnieniu routera, na przypiętym kandydacie obejmującym już RTPC-21–24 (oraz kolejne odebrane zakresy, o ile zgodne). Nie ponawiać zaliczonych regresji ani kompilacji niezmienionych wejść poza obowiązkowym rzeczywistym zakresem workflow. Żądanie dla nowego kandydata dopiero po uzgodnieniu centralnym. Nie uznano wcześniejszych PDF za aktualny dowód RTPC-24, nie wykonano oględzin PDF.

Stan: merytorycznie zakończony — oczekuje na centralny odbiór produkcyjny. Lokalne dostępne bramki wykonawcze PASS; wspólny CI/PDF pozostaje otwarty z udokumentowanym blokerem. Formalne E3/DG-01 i rejestry bez awansu; centralny właściciel: uzgodnienie technicznych korekt składu RTPC-21/22, routera AZ1, aktualnego CI/PDF i rejestrów na zgodnych wejściach. Zwolniono przydział RTPC-DK01-24-2026-12-14. Następnie RTPC-25 — całka Pettisa: rozliczenie historii, źródeł, przydziału i DK-01. Bez ponawiania matematyki RTPC-24.
