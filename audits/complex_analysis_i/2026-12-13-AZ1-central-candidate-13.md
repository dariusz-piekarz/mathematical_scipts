# AZ I — centralna formalizacja, partia 13: AZ1-09–11

13.12.2026. Head wejściowy e152d8faa867c7fc918fd16b2dee10e1e7da397d. Bez powtarzania matematyki, bez zmian TeX. Przypięte źródła i dowody:

| Rozdział | Historyczny blob → aktualny | Odbiór teorii | Dowody | Jednostki formalne | Przykłady |
|---|---|---|---:|---:|---:|
| AZ1-09 | f19902d8567bb532817c8e7b965e4466107565d5 → a4d65eb2a4b36b2d7c34be313b291b8da818c559 | 22/22 grup 2+1 | 14 | 16 | 0/0 |
| AZ1-10 | b506b344ca33b8b432a6d1a23c233954abb1695f → 59178ec593ffaa75288aaa78402276d215a3bef4 → fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c | 15/15 grup 2+1 + 5/5 nowych grup ZTA 2+1 | 9 | 8 | 0/0 |
| AZ1-11 | 85a8aaca49d7abd4f19894a71e52cb9022438b06 → d65646d3192f9a5a5396e7f7d8767c84af357ffe | 23/23 grup 2+1 | 8 | 9 | 0/0 |

Raporty historyczne: 2026-12-09-AZ1-NN-stabilization-01/02.md i skeptical-01.md. AZ1-10 dodatkowo zta-targeted-review-01.md, zta-stabilization-02.md, zta-skeptical-01.md, na blobie 59178ec593ffaa75288aaa78402276d215a3bef4; siedem wcześniejszych dowodów zachowane. Historyczne bloby zależności tej partii potwierdzono na f9e2265391b16e3af4bfbe2804018eccbfba5dda (8/8 zgodnych z poprzednimi). Deltę S3 rozliczono w 2026-12-09-AZ1-S3-context-types-04.md (09: 23, 10: 17 zastąpień) oraz -05.md (11: 19 zastąpień); lokalne odczyty R3/S3 PASS, bez potrzeby powtarzania 2+1. W aktualnych źródłach brak środowisk przykładów i odrębnych rachunków o ich funkcji według historycznych pełnych odczytów i kontroli źródeł; próby kontrprzykładów występowały w raportach.

## Zależności

Wewnętrzne historyczne → aktualne bloby:
- AZ1-01 a896caa7abb4b44ff4c91e52df44242587f041d0 → 99a844b81bb8d224104e155350ca3988dcb67e85
- AZ1-02 2a1e7ab32ac47d7ae64154c3df928e2839df4717 → 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- AZ1-03 9e0273918d6c218e0bdf3e3dd0b4a5f321543bf5 → 6a7235de1819226b60878f91af8cbda40b2aefe2
- AZ1-05 33a89d47427f9b8eb25141b7b898d630dbdea65a → 6222a5802e34522ed653c221130382be4ec78243
- AZ1-06 68c16ad379255f512c872928efc2983a196a2b26 → eab47f367439aabfbadbf3b7351e2b7886b2ed31
- AZ1-08 ef92fab91e4c586a2c6f4d2b47a7015d13536905 → 364977f823fb630b0b4527625b960e003c1d8ba8
- AZ1-09 f19902d8567bb532817c8e7b965e4466107565d5 → a4d65eb2a4b36b2d7c34be313b291b8da818c559
- AZ1-10 59178ec593ffaa75288aaa78402276d215a3bef4 → fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c

Wykorzystano wcześniejsze rozliczenie delt w S3-context-types-01–05 oraz central-candidate-08/09. AZ1-01/02: zachowane pojęcie obszaru, metryka, różniczkowalność i odwrotność lokalna. AZ1-03: wykładnicza, gałąź logarytmu i jej pochodna; ZTA zachowane jako wynik właściciela, nie nadano DG-01 AZ1-03. AZ1-05/06/08: zachowana całka po drodze, wzór Cauchy'ego, oszacowania, wartość średnia i regularność; zmiany jawnych typów udokumentowane. AZ1-09/10: lokalny rozkład, identyczność, minimum i pozostałe kontrakty rozliczone w S3-context-types-04.

Zewnętrzne:
- GT-08 51b5cd2adf19a0345510bd14d5c0ac318cef3ae1 identyczny; GT-03 0a54f9566d13b77080081455128136ff00e2b864 identyczny.
- AM1-19 86d78d009448c7fd734a7bd1c85c22112aa5c95a → dde8ad26b80227af2527d142bc1c42bb00f629a4. exp-addition identyczne; complex-nth-roots jawny typ n,w,z,r,t i indeksy, te same rozwiązania. AZ1-09 w.734,830,877: m dodatni całkowity, v niezerowy.
- AM2-11 e44d2457e289f3ddaf34a90d937859e61bdc5c70 → f56c1a4531d06da2d374a634544f40f5dc2fb273. power-series, cauchy-hadamard, power-derivative, power-coefficients: jawne typy, dziedziny i indeksy, identyczny promień, wzory i warunki. AZ1-09 w.12–439: K=E=C, dodatni promień przed różniczkowaniem, zgodne środki i wspólne otoczenie; przypadki rozbieżności poza promieniem zachowane.
- AM1-18 d7729f36ef223841b960698843b81bd1262d8693 → fb727712c1894027040752ae8fe8dcfe1d577796. pointwise-uniform, local-compact-uniform (definicja i twierdzenie), weierstrass-test: jawne metryki, indeksy, ograniczenia i dziedziny, zachowane kwantyfikatory i majoranty; AZ1-11 w.51–73 i 274, otwarty U w C i niepusty zwarty K, sumowalne M.
- AM2-09 5c09e6586f1e1605ae13db8211df7a9ab4629a08 → c2099871bd8f0ac72d3424f16ecbdee5c241a360. normal-series: jawne ograniczone funkcje i supremum, zachowany przypadek pustego K (AZ1-11 w.280).
- AM1-33 34cf004e79f95367e2dede975ae88e464025457a → b01244d270c65f54c02f283d2daf6a24690eb8c2. parameter-continuity: jawna niepustość przedziału, typ i topologia; uniform-improper-cauchy: jawny kontekst i kwantyfikatory, zachowany warunek ogonów; AZ1-11 w.467–468 przywołanie kontekstu, w.683 zespolona specjalizacja uzasadniona bezpośrednio w dowodzie.
- AM2-32 07af47da4b4b335537959cc34751f5794e7e550d → c0920251dda43c7e5eab1a01a9dbfe200ed2c1b7. parameter-multivariate: jawne typy, mierzalność, dodatni promień kul i zakres wielowskaźników, zachowane warunki dominacji i różniczkowania. AZ1-11 w.468 odsyłacz tematyczny przed samodzielnym dowodem holomorficzności, bez przejmowania tezy wielowymiarowej.

## Odbiór techniczny

Zachowano CI 49098318086, terminologia/resolver 49098318087, PDF 364 strony, artefakt 16645256999 na zgodnych wejściach b0b99a64c40cd41cc90dc8f4ac26c44bd5c030c4. Nie uruchomiono ponownie. Po formalizacji 09–11: DG-01 26/28, E3/DK-01 27/28, R/CI/PDF 28/28. Otwarte AZ1-12 (pełny ślad zależności) i DG-01 AZ1-03 (ślad 11 dowodów); potem archiwa/importery, manifest, końcowe bramki PR #30. Bez zmian ITER6.
