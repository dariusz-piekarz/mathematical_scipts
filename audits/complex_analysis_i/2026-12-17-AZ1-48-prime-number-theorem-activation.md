# AZ1-48 — aktywacja rozszerzenia o twierdzenie o liczbach pierwszych

17.12.2026. Baza ITER6 `da59788c0a396e6724d1c8493b28144a46b2d64b`. Poprzedni aktywny blob `4243185a48ab1836fd493dd08ea35715b680f5a4` zachowany w historii; końcowy odebrany szkic `768f65a6887f463f7c942188e45096e1386a7007`; nowy aktywny blob `b1c10b599d40db28751f808a30fd3e45c1c8b9e5`.

## Zakres
- Włączono cały tekst trzech odebranych sekcji, bez komentarza roboczego; zmieniono tylko cel rozdziału i wycofano dawne ograniczenie końcowe (arytmetyka poza zakresem). Nie zmieniono treści poprzednich czterech sekcji ani dziewięciu dowodów. Szkic po aktywacji pozostaje dostępny w historii Git, nie jako drugi aktywny materiał.
- 15 jednostek formalnych, 14 dowodów, 7 sekcji, brak samodzielnych przykładów. Delta 5/5 jednostek i dowodów, R3 i S3 osobno 5/5. Raporty: `audits/complex_analysis_i/2026-12-17-AZ1-48-prime-number-theorem-e3-dg01.md`, `audits/complex_analysis_i/2026-12-17-AZ1-48-prime-number-theorem-s3-r3.md`, `audits/complex_analysis_i/2026-12-17-AZ1-48-prime-number-theorem-repair.md`. Poprzedni odbiór: `audits/complex_analysis_i/2026-12-16-AZ1-43-final-scope.md`. 8/8 nowych właścicieli zależności oraz 13/13 właścicieli wcześniejszego S zgodnych na bazie.
- Numery i cele starych etykiet niezmienione; 16 etykiet (w tym rozdział), 26 kwalifikowanych, 20 lokalnych odsyłaczy rozwiązuje się dokładnie do właścicieli w teście. Dodano do testu istniejących właścicieli AM1-32 i AM2-11, bez zmian resolvera i katalogu. Zaktualizowano manifest (40448 B, SHA256 7d5124d4469331db2919b1555f44fa17a5d98720d4b0b6c035804c76309f86ca).
- Lokalna statyka na częściowym checkout AZ I i wymaganych właścicielach: test final_scope 3/3 PASS, generator manifestu --book AZ1 --check PASS na lokalnym przypiętym commicie, self-test standardów PASS, skan lokalnego zakresu 0 nierozstrzygniętych/7 kandydatów. Nie zastępuje produkcyjnego CI, pełnego resolvera ani kontroli PDF.
- Cztery rejestry: poprzednie świadectwa zachowane (historyczne), aktualne E3/DG-01 i R/CI/PDF otwarte technicznie. S do wykonania po zakończeniu wszystkich 50 rozdziałów. Bez zmian galerii aplikacji, innych rozdziałów, preambuł i workflow.

**AZ1-48 — Następnie:** odebrać faktyczny przebieg CI/PDF i resolver; po odbiorze formalizacja delty. Nie ponawiać odebranej matematyki. Następny rozdział AZ1-40.
