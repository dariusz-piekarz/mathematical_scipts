# ALG-11–16 — kontrola odsyłaczy i CI (07.12.2026)

Po naprawach ALG-05/08 zapisano rewalidację techniczną w trzech rejestrach (92bfcb5, ec9a6b6, 98ae6a1), nie zmieniając historycznych blobów audytów i formalnych statusów.

| ALG | Aktualny blob | Etykiety | Zwykłe ref | atlasref |
|---|---|---:|---:|---:|
|11|93aa8bd601ce0de241ef7d63188e5ee7eb4566fc|24|30|12|
|12|af684ec0835a528e895e07805d4a25257a7bdb53|34|32|15|
|13|104fae206491b106ef95928a1fb2da6f3437c015|27|45|24|
|14|ab1ff035211aaa78c3aa1112b163e39969a8ebaa|69|131|65|
|15|5a42d552294d3f1057a226698d576a5c1132b152|67|64|6|
|16|be2c6dc74a77c5958f813b2b8f46c142f45676f7|73|43|18|

Brak duplikatów etykiet w poszczególnych rozdziałach; wszystkie 345 zwykłych ref lokalne, 140 atlasref mają rzeczywiste etykiety w bieżących źródłach ALG, AA, CAT, TOP. Nie wykonano resolvera aplikacji; nie jest to dowód semantycznej zgodności wszystkich zależności ani nowy audyt matematyczny. Bez zmian TeX 11–16.

## CI po korektach ALG-05/08
Sprawdzono rzeczywiste runy push commitów 0d82ff1 i 9d9bf02: ALG-05 47872454586 SUCCESS, ALG-08 47872465012 SUCCESS, ALG-12 47872465022, ALG-13 47872465141, ALG-14 47872464891, ALG-16 47872465042 SUCCESS, ALG-15 47872454849 SUCCESS na wcześniejszym z dwóch commitów, nowszy 47872465018 w toku w chwili odczytu. Nie pobrano ani nie obejrzano nowych PDF.

Bramki niezaliczone na 9d9bf02, z odczytem logów:
- 47872464964: Stale manifest: algebraic_geometry_manifest.json.
- 47872464873 oraz 47872465090: po dwa błędy synchronizacji źródeł z historycznym monolitem (AA-40/24 i AA-37/21), po korektach ALG-05/08.
- 47872464928: test provenance/source-independent shared proof labels, AssertionError: 0.249 not greater than 0.4. Odrębna kompilacja AG w tym workflow SUCCESS.

Następnie: zsynchronizować monolit i manifest zgodnie z generatorami, zdiagnozować przyczynę osobnego testu przekrojowego bez obniżania progu na ślepo; ponownie odebrać CI i PDF. Formalne E3/DG-01 bez zmian.
