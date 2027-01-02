# AP-01–21 — jednorazowe rozliczenie delt kontekstowych S3 i przekazanie centralne

15.12.2026. Przydział AP-owner: wyłącznie notacja, bez nowej teorii i bez zmian AP-22. Źródła: def31da25718f5994d24db89deb1d7d66e5f8878, d10b54f2c456909f0be618b384c909331375d629; PR #73 na 6502f4dd4b28dbdc4780584378701a89260dd1cb; ITER6 fd67dd7863b0116d3d07f9f0b93264095e82b933; standard kontekstowy PR #80 (941601d53860af4b4a94b15a570eb46e93af8778). Odczyt raportów wszystkich sześciu partii, aktualnych standardów i planu. Wcześniejszy jednorazowy odbiór AP-21 zachowany; dla AP-01–20 sprawdzono tylko różnice w źródłach, nie całe twierdzenia, dowody czy rachunki powtórnie.

## Wynik
19 zmienionych rozdziałów (AP-03/04 bez zmian, AP-22 poza zakresem), 13 istniejących szkiców. Porównano wszystkie 32 pliki: multizbiór pełnych etykiet i odsyłaczy oraz uporządkowana sekwencja środowisk zachowane. Wszystkie 13 delt szkiców identyczne z deltami aktywnych źródeł, zastane różnice szkiców zachowane. 19/19 nowych SHA256, rozmiarów i Git blobów zgodnych z manifestami. Pojedynczy odczyt zmienionych miejsc potwierdza zakres notacyjny: typy, indeksy, klasy, przedstawiciele i kontekst wybranych konstrukcji. AP-19: zbiór ideałów odpowiadających nośnikowi lokalnemu jest jawnie określony bezpośrednio w akapicie poprzedzającym zmianę; nie utożsamia się ze wszystkimi ideałami zawartymi w p. AP-18: indeks i w d_{i-1}d_i jest ustalony dla 2<=i<=r, skrajne stopnie rozliczone poprzednio. AP-21: zachowano udokumentowany odbiór bez powtórzenia.

## Uzgodnienie wejść
AP-01–12: wszystkie 14 poprawianych plików zgodne z ITER6 na starych blobach; z PR #73 zgodność 13/14. Różnica AP-09: PR #73 przeniósł odsyłacz do wysokości Krulla z ALG-17 na AP-16. Złożono dokładnie tę rozłączną zmianę z trzema korektami notacji, zachowując nowy odsyłacz. Blob AP-09 w PR #73: 1e772149278f860ec871f929ed1ea161499ab87a; po połączeniu 18623ae9c2e23f479dab4997c5ffcbb209edb5f3. Odwrócenie zmiany odsyłacza odtwarza wersję audytową; zastosowanie jej do wersji starej odtwarza PR #73. AP-13–21: gałąź audytowa jest potomkiem dokładnego PR #73, wszystkie 18 poprawianych wejść zgodne. Manifest scalono według wpisów rozdziałów; wpis AP-22 identyczny z PR #73, treści AP-22 nie zmieniano.

| Ścieżka | Blob wejścia audytu | Blob kandydata |
|---|---|---|
| chapters/pl/commutative_algebra/01-idealy-pierwiastniki-i-spektrum.tex | e3d64f8e2fcc48ece1747bbde75e5d6351a7048c | eda3c7fa9f4998964b29cbdf2f5b325afe211e46 |
| chapters/pl/commutative_algebra/02-lokalizacja-pierscieni-i-modulow.tex | 8e3db6109456cea2e30f50360be24672cff09d8e | 95f9aeb9c80cd2193e083809627654e67f96aba1 |
| chapters/pl/commutative_algebra/05-moduly-skonczenie-prezentowane-i-idealy-fittinga.tex | 51bad8d07f7e4f166b579dc60ff226485972984e | 4ada52d6a7cd27ed09d615d0f0073883d1349a05 |
| chapters/pl/commutative_algebra/06-plaskosc-modulow-i-wierna-plaskosc.tex | c3a50bae96c11f80748e707f8355b1b5c55ea2ce | 1bb628cd9f762263d4627a92ba9c31cc0b2d612e |
| chapters/pl/commutative_algebra/07-calkowitosc-i-rozszerzenia-idealow-pierwszych.tex | 7d775e4f02c377f8eacc9d767e845fc2f2361307 | 113a4271d802dade66f0aeaccb9deefb11b33967 |
| chapters/pl/commutative_algebra/08-normalizacja-noether-lemat-zariskiego-i-nullstellensatz.tex | 82e4829ad9fc2c035cd331fc2a8be1ce13a16983 | 013a532000aebd5c9dbf971ad28034f143c8c50c |
| chapters/pl/commutative_algebra/09-wymiar-krulla-wysokosc-idealow-i-wymiar-lokalny.tex | a847a44ab9910c24b241e67ec9a9db5634cd5c11 | 18623ae9c2e23f479dab4997c5ffcbb209edb5f3 |
| chapters/pl/commutative_algebra/10-rozklad-pierwotny-idealy-stowarzyszone-i-nosnik.tex | 17fcd41efc20f5a780647e71a12645988d8180f6 | 2b8395ecc81d7765c83191792d35e7ca4f93d988 |
| chapters/pl/commutative_algebra/11-bazy-groebnera-i-twierdzenie-buchbergera.tex | ea461bc46df2ee3918db1955a1c3111c77b18405 | 9cd15fad8621aaf59cb0c2d80b326656f24cd56c |
| chapters/pl/commutative_algebra/12-eliminacja-nasycenie-i-syzygie.tex | 69bd7e6e8c49d3ebfa6166620f2310fed44ac02f | d93ba061737809dd2594dd00896014741f5e370c |
| drafts/pl/commutative_algebra/01-idealy-pierwiastniki-i-spektrum.tex | e3d64f8e2fcc48ece1747bbde75e5d6351a7048c | eda3c7fa9f4998964b29cbdf2f5b325afe211e46 |
| drafts/pl/commutative_algebra/02-lokalizacja-pierscieni-i-modulow.tex | 8e3db6109456cea2e30f50360be24672cff09d8e | 95f9aeb9c80cd2193e083809627654e67f96aba1 |
| drafts/pl/commutative_algebra/07-calkowitosc-i-rozszerzenia-idealow-pierwszych.tex | 65a88b9cf166cad7f943664ca1cd16389f6f3db9 | 18cfe6fa02d6f62c66c87350f14db24b71c3424d |
| drafts/pl/commutative_algebra/08-normalizacja-noether-lemat-zariskiego-i-nullstellensatz.tex | 72b2782236bc620e48d81953c375d6c77cf135b7 | 5877c60e416da2e73cfb3b98b05e8662abf2ba00 |
| chapters/pl/commutative_algebra/13-algebry-z-gradacja-szereg-i-wielomian-hilberta.tex | 6f94b4be566c2eaeb61267d2771c7e36b4518936 | 61134ad167f71fcc68b1a76889e7e2e89a0f1b88 |
| chapters/pl/commutative_algebra/14-filtracje-algebra-reesa-i-przeciecie-krulla.tex | 8cd0d8359d7af5abfa8d8a4205bf11b3764311ad | fcf3dd5670b006d5b9e457224c1968c55e608cf8 |
| chapters/pl/commutative_algebra/15-pierscienie-z-wartosciowaniem-dyskretnym-dedekinda-i-normalnosc.tex | 6aa78bbf8663d3b1d268a2cdd07e81ff22e24cbd | 65780c8a2a6f96cadf135d8642acf260cbef691b |
| chapters/pl/commutative_algebra/16-wielomian-hilberta-samuela-i-twierdzenie-o-wysokosci.tex | eab702623bbbccf8cfc44bb1176edddf3ad44682 | 8e4415ce54c53b44beea876266434bd6b417ef0a |
| chapters/pl/commutative_algebra/17-normalne-dziedziny-lokalizacje-wysokosci-jeden-i-moduly-ulamkowe.tex | c60d76b445b6ad3a4b8a89c4a4307237311e01c7 | 7d2a8e469368cb7d1e6e42f656c38c7396d4fda6 |
| chapters/pl/commutative_algebra/18-regularne-pierscienie-lokalne-i-kompleks-koszula.tex | 735c46f0a0d30337e7c52c828a2038d6b824b0b3 | 327b83f6d4711fe22c28618632b2149fc9e58235 |
| chapters/pl/commutative_algebra/19-glebokosc-i-moduly-cohena-macaulaya.tex | 375b10e105562a02b8cd399865608b28253b379b | 83201d1d5e0c511cfcd6282ab7c45521400ea260 |
| chapters/pl/commutative_algebra/20-przeciecia-zupelne-i-kryteria-serrea.tex | 1b075613cf49d00bfc651f7e3590c2affc2f6d46 | e504b4dd1dbbd3d2ad1cc8f8e2c1a12003f4c8df |
| chapters/pl/commutative_algebra/21-moduly-kanoniczne-i-pierscienie-gorensteina.tex | a2e859fd8491d0930bce16740064dd8f4d81270d | d8cbfddfc203622d7213b0972480b77269922181 |
| drafts/pl/commutative_algebra/13-algebry-z-gradacja-szereg-i-wielomian-hilberta.tex | 6f94b4be566c2eaeb61267d2771c7e36b4518936 | 61134ad167f71fcc68b1a76889e7e2e89a0f1b88 |
| drafts/pl/commutative_algebra/14-filtracje-algebra-reesa-i-przeciecie-krulla.tex | 8cd0d8359d7af5abfa8d8a4205bf11b3764311ad | fcf3dd5670b006d5b9e457224c1968c55e608cf8 |
| drafts/pl/commutative_algebra/15-pierscienie-z-wartosciowaniem-dyskretnym-dedekinda-i-normalnosc.tex | 860e20a49a78fc3a12d56e093c0efd862135e22d | 1fe60e5c05ed27a58f64b2cd4277ad783df063ef |
| drafts/pl/commutative_algebra/16-wielomian-hilberta-samuela-i-twierdzenie-o-wysokosci.tex | eab702623bbbccf8cfc44bb1176edddf3ad44682 | 8e4415ce54c53b44beea876266434bd6b417ef0a |
| drafts/pl/commutative_algebra/17-normalne-dziedziny-lokalizacje-wysokosci-jeden-i-moduly-ulamkowe.tex | c60d76b445b6ad3a4b8a89c4a4307237311e01c7 | 7d2a8e469368cb7d1e6e42f656c38c7396d4fda6 |
| drafts/pl/commutative_algebra/18-regularne-pierscienie-lokalne-i-kompleks-koszula.tex | 735c46f0a0d30337e7c52c828a2038d6b824b0b3 | 327b83f6d4711fe22c28618632b2149fc9e58235 |
| drafts/pl/commutative_algebra/19-glebokosc-i-moduly-cohena-macaulaya.tex | 375b10e105562a02b8cd399865608b28253b379b | 83201d1d5e0c511cfcd6282ab7c45521400ea260 |
| drafts/pl/commutative_algebra/20-przeciecia-zupelne-i-kryteria-serrea.tex | 1b075613cf49d00bfc651f7e3590c2affc2f6d46 | e504b4dd1dbbd3d2ad1cc8f8e2c1a12003f4c8df |
| drafts/pl/commutative_algebra/21-moduly-kanoniczne-i-pierscienie-gorensteina.tex | a2e859fd8491d0930bce16740064dd8f4d81270d | d8cbfddfc203622d7213b0972480b77269922181 |

## Zatwierdzenia migracji — otwarta bramka centralna
W `catalog/reference_migration_approvals.json` na ITER6 i PR #73 identyczne 34 rekordy; 24 mają zmieniony blob celu (AP-01: 3, AP-02: 6, AP-08: 2, AP-09: 7, AP-17: 1, AP-18: 5). Wszystkie 24 etykiety fizycznie obecne dokładnie raz przed i po zmianie. Porównano jednostkę zawierającą etykietę i bezpośredni dowód: 20/24 bloków identycznych bajtowo, 4/24 zmienione wyłącznie w odebranej delcie notacyjnej. Lista: audits/commutative_algebra/2026-12-15-AP-contextual-migration-approval-reconciliation-proposal.json. To propozycja uzgodnienia, nie zatwierdzenie: reguła rejestru wymaga niezależnego odbioru na gałęzi bazowej, zgodnych blobów, fizycznych etykiet, tożsamości importerów oraz liczby wystąpień. Nie nadano nowych zgód i nie zmieniono zawartości rejestru. Importerzy wymagają centralnego rozliczenia na końcowym kandydacie; nie wolno przepisać hashy historycznych zatwierdzeń w ciemno.

## Przekazanie
Pakiet merytoryczny korekt notacyjnych domknięty. Centralny zakres: uzgodnić PR #73 z aktualnym ITER6 (przy odczycie 283 ahead/33 behind), globalny standard PR #80 osobno, 24 rozliczenia migracji, cztery rejestry zgodnie z rzeczywistymi wejściami i dowodami, wspólny wymagany odbiór CI/PDF/resolver o minimalnym zakresie. Przyjęty kandydat na osobnej gałęzi nie jest scaleniem produkcyjnym; PR #73, ITER6 i #80 nie zostaną zmienione bez potwierdzenia wymaganych bramek. Bez nadania nowych E3/DG-01, bez resetu merytorycznego, bez nowych przebiegów CI/PDF ani resolvera w tej iteracji. Zachować historię lokalnych odbiorów. Nie przypisywać dawnych przebiegów nowym blobom.
