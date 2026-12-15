# AT-32–36 — rozliczenie techniczne i formalizacja AT-32 (15.12.2026)

Przypięta baza c8fc0338e983abaedd02c1d6d8f97403383feea2; kandydat historycznego CI a74c61b4d50545bc5ffe83df03673ee28b2feb79. Odczyt list katalogów chapters/pl/{algebraic_topology,abstract_algebra,category_theory,representation_theory} na przypiętym refie. Porównanie całych list 37 źródeł AT z kandydatem CI: 37/37 identyczne. Porównanie commitów: 148 zmienionych ścieżek, brak zmian w sprawdzonych rodzinach źródeł AT/AA/KAT/RP, shared/, latex/, książce AT, testach test_topology i audytorze AT. Nie deklarujemy odbioru nowego globalnego routingu. Istniejący CI 49400451999: oba jobs resolve i global / validate-complete-book success; raport 2026-12-14-AT-21-31-central-final-technical-reconciliation.md dokumentuje 221/221 regresji, 9/9 testów audytora, trzy kompilacje, artefakt 16812924156 (883 strony). Bez ponownego CI, resolvera ani kompilacji.

| Rozdział | Aktualny blob | Zgodne relacje | Rozbieżne relacje | Historyczny odbiór |
|---|---|---:|---:|---|
| AT-32 | 3abd14bb2ab8009f2f3222a08aff4a64c9e99c44 | 8 | 0 | E3/DG-01 zachowany |
| AT-33 | 9bd15bcfb938e0bcf82970ec9e173ac5a2b79a6d | 1 | 9 | E3/DG-01 zachowany |
| AT-34 | c40d47af6909530992eb90251f72a8f6949217b8 | 6 | 7 | E3/DG-01 zachowany |
| AT-35 | c94d9d81688920c0568b2a5acc488a4bf531c6a1 | 6 | 8 | E3/DG-01 zachowany |
| AT-36 | c15affe2e61def678bb5c844dd82b145e843ea3b | 1 | 2 | E3/DG-01 zachowany |

AT-32: PR #60 scalony 8dc354c03e6845bfb850b0dbf5a5f8b2d82603bf. Raport 2026-12-14-AT-32-central-final-technical-acceptance.md: DK-01 29/29 teorii, 13/13 dowodów, 7/7 przykładów, R3/S3 36/36, lokalny CI 49342322890 PASS, PDF 16785112042 800 stron, 19/19 stron AT-32 obejrzanych. 8/8 zależności zgodne. Formalizacja integracji AT-32 w czterech rejestrach; bez nowych oględzin.

AT-33: historyczny raport 2026-12-09-AT-33-final-technical-acceptance.md (77/77 R3/S3, 16 dowodów, 5 przykładów); zmiany D09 rozliczone w etapach 52–53, doprecyzowanie strzałek koproduktu w etapie 56; zachowano historyczne E3/DG-01, bez automatycznego przenoszenia na zmienione zależności. AT-34: własne źródło identyczne z lokalnym odbiorem, 22 dowody, historyczne rozliczenie zależności etap 55–56; dalsze zmiany właścicieli pozostają do sprawdzenia. AT-35: bezpośrednie porównanie pełnego historycznego i aktualnego tekstu wykazało zmianę jednego wiersza 2305 z „Całkowicie gradowaną zredukowaną homologię” na „Zredukowaną homologię z gradacją całkowitoliczbową”; brak zmiany matematyki, zgodne z raportem centralnym AT-32. AT-36: pełne porównanie tekstów wykazało jedną zmianę w w.1113 „W karcie” na „W mapie”; bez zmiany matematyki. Zachowano historyczny odbiór 27 dowodów i 8 przykładów. Dla AT-33–36 nie nadano nowego DG-01/E3 ani pełnego DK-01; historyczne dowody i formalne mapy zachowane.

## 26 relacji do rozliczenia semantycznego (nie są to stwierdzone defekty)

### AT-33
- chapters/pl/algebraic_topology/12-ciagi-spektralne-od-filtracji-do-fibracji-serre-a.tex: bf69056a20e6afded94ddc6dc2545e80b6ad2ebd → 95730bb12bdb14b252d32964bdc4dbc3aa5f0923
- chapters/pl/algebraic_topology/14-wieze-postnikowa-iloczyny-whiteheada-i-operacje-steenroda.tex: ff5486e8d6c6a632d59cb88de4d77d23498ba450 → 29dafc67bd825c449fc2b59ee54174ce25254379
- chapters/pl/algebraic_topology/15-operacje-kohomologiczne-naturalnosc-iloczyny-i-relacje.tex: 6bf6a0c18aadbd4f8fa48546cd8757cd5b086b93 → d2bca73c5cf9b4baad4a88e0bb2e97e7edffb312
- chapters/pl/algebraic_topology/16-zawieszenie-twierdzenie-freudenthala-i-homotopia-stabilna.tex: d49c5eaebe647487cccafeac2e1d8c40863e930e → 36c80e8f69493da51726347898e37675402c253b
- chapters/pl/algebraic_topology/17-widma-i-uogolnione-teorie-kohomologii.tex: d473cdd6899b867b9b1708bb5544e8769bea19e6 → d64114a19ede6efa598f205741606b69234c1864
- chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex: 630d1ebf12aab97f44bf6f1e78ab8e95cce8d9e8 → 035e1078b7bd795dbb4dbaa97c7795a6d2f7cf0d
- chapters/pl/algebraic_topology/07-fibracje-i-dlugi-ciag-homotopii.tex: a186c4026ff3b0f15a9a78bd763bab9709914a7c → 219564f485aa8370427054f4be40b0207358a199
- chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex: 23e7c354d5ee3a84106b1afa6a695e70beb0f77d → 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b
- chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex: 90ae6ca6c35a867f17032313912781d110aaef09 → b804bb787655339604ffc691a851e3fb10d7ae54

### AT-34
- chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex: 23e7c354d5ee3a84106b1afa6a695e70beb0f77d → 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b
- chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex: c121a2d27a0a95276f4cfdc0dbe512fd38261c2f → 2f9c415001ae94d1a5b61d542f3aa7733f178f40
- chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex: 42ddcff91f02a599ad1d6c18f847254cea8a827f → 48b0cbe63af983517b750df1fcc5d74f3963be95
- chapters/pl/algebraic_topology/06-wyzsze-grupy-homotopii-i-zwiazek-z-homologia.tex: e4e8fee73a5edffeaa50fbe308e8e6fb59e60416 → 39c91f05c6c841b0e85e7709ea35c574ad8b629c
- chapters/pl/algebraic_topology/07-fibracje-i-dlugi-ciag-homotopii.tex: a186c4026ff3b0f15a9a78bd763bab9709914a7c → 219564f485aa8370427054f4be40b0207358a199
- chapters/pl/algebraic_topology/12-ciagi-spektralne-od-filtracji-do-fibracji-serre-a.tex: bf69056a20e6afded94ddc6dc2545e80b6ad2ebd → 95730bb12bdb14b252d32964bdc4dbc3aa5f0923
- chapters/pl/algebraic_topology/13-przestrzenie-klasyfikujace-i-teoria-przeszkod.tex: aab968a4e677ea29594378a4d57261ac50772fcf → baa937f791cd4c54ee310d1b652bb2758e280c6f

### AT-35
- chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex: c121a2d27a0a95276f4cfdc0dbe512fd38261c2f → 2f9c415001ae94d1a5b61d542f3aa7733f178f40
- chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex: 42ddcff91f02a599ad1d6c18f847254cea8a827f → 48b0cbe63af983517b750df1fcc5d74f3963be95
- chapters/pl/algebraic_topology/06-wyzsze-grupy-homotopii-i-zwiazek-z-homologia.tex: e4e8fee73a5edffeaa50fbe308e8e6fb59e60416 → 39c91f05c6c841b0e85e7709ea35c574ad8b629c
- chapters/pl/algebraic_topology/07-fibracje-i-dlugi-ciag-homotopii.tex: a186c4026ff3b0f15a9a78bd763bab9709914a7c → 219564f485aa8370427054f4be40b0207358a199
- chapters/pl/algebraic_topology/12-ciagi-spektralne-od-filtracji-do-fibracji-serre-a.tex: bf69056a20e6afded94ddc6dc2545e80b6ad2ebd → 95730bb12bdb14b252d32964bdc4dbc3aa5f0923
- chapters/pl/algebraic_topology/13-przestrzenie-klasyfikujace-i-teoria-przeszkod.tex: aab968a4e677ea29594378a4d57261ac50772fcf → baa937f791cd4c54ee310d1b652bb2758e280c6f
- chapters/pl/algebraic_topology/16-zawieszenie-twierdzenie-freudenthala-i-homotopia-stabilna.tex: d49c5eaebe647487cccafeac2e1d8c40863e930e → 36c80e8f69493da51726347898e37675402c253b
- chapters/pl/algebraic_topology/17-widma-i-uogolnione-teorie-kohomologii.tex: d473cdd6899b867b9b1708bb5544e8769bea19e6 → d64114a19ede6efa598f205741606b69234c1864

### AT-36
- chapters/pl/algebraic_topology/17-widma-i-uogolnione-teorie-kohomologii.tex: d473cdd6899b867b9b1708bb5544e8769bea19e6 → d64114a19ede6efa598f205741606b69234c1864
- chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex: 630d1ebf12aab97f44bf6f1e78ab8e95cce8d9e8 → 035e1078b7bd795dbb4dbaa97c7795a6d2f7cf0d

Mapa jest sumą wcześniej zapisanych map formalnych i kandydackich (nowsze wartości kandydackie mają pierwszeństwo wyłącznie w porównaniu). 22/48 relacji identyczne, 26 zmienionych; nie deklarujemy pełnego grafu niejawnego. Cztery rejestry: pięć wpisów na rejestr; AT-32 integracja formalnie uzgodniona, AT-33–36 CI na przypiętym zgodnym kandydacie PASS, aktualne mapy zapisane jako kandydackie, PDF pozostaje in_progress do oględzin odpowiednich stron istniejącego artefaktu. Historyczne E3/DG-01, R3/S3, lokalne PDF, migawkowe bloby oraz S/R/J/O zachowane. Nie nadano globalnego PASS.

Rodzic zapisu aaf6e758bd9a8f6089a58b150f8b1a06477db719; delta względem przypiętej bazy obejmuje dwa raporty RTPC, raport AZ1, plan AZ1 oraz rejestr audytów. Pięć wpisów AT-32–36 identycznych przed zapisem; przeniesiono wyłącznie te wpisy do aktualnego rejestru, zachowując równoległe zmiany.
