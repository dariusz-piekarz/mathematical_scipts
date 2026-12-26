# ALG — naprawa integracji i kontrola ALG-17–19 (07.12.2026)

- Monolit tomu I: commit e79a68fadf36c4beab22e59c0f4fe8a7bf745c2b; zastąpiono dwa kwalifikatory AA i ich opisy zgodnie z poprawkami ALG-05/08. Odczyt wszystkich 11 aktualnych rozdziałów potwierdził obecność pełnej treści każdego z nich w monolicie (11/11).
- Manifest: commit 856d6f75061f15ae41bb4d26e4b3f40fe4e01017; obliczono SHA-256 i długości bajtowe aktualnych źródeł ALG-05/08, najpierw sprawdzając zgodność obliczeń z poprzednimi wpisami manifestu. CI manifestów 47874007520 SUCCESS, notacja 47874007529 SUCCESS. Globalny ALG 47873940467 w toku w chwili odczytu, bez deklaracji końcowego PASS.

| ALG | Aktualny blob | Etykiety | Zwykłe ref | atlasref |
|---|---|---:|---:|---:|
|17|99497485480622f6a5ba2af3eb9146d916bb6eb6|121|117|29|
|18|974c9e0b9f9134f498789319f0b907cd36e4335d|66|33|28|
|19|1fd41293caa8024a513e6275efa6aa979bbc5403|111|46|16|

Brak duplikatów etykiet w poszczególnych rozdziałach; 196 zwykłych ref lokalnych i 73 atlasref z istniejącymi etykietami w rzeczywistych aktualnych źródłach. Bez zmian TeX 17–19. Nie wykonano nowego pełnego audytu matematycznego, resolvera ani wizualnego odbioru PDF.

## Diagnostyka AT-DG-AG
Test `test_overlap_metrics_track_unique_content_not_just_name_collisions` wymaga Jaccarda >0.4 dla dwóch par. Ponowne obliczenie według algorytmu skryptu (normalizacja białych znaków, unikalne linie >20 znaków) dało AT-09/DG-10: 1470/2615 = 0.562; AT-11/DG-17: 1039/4173 = 0.249; obie strony drugiej pary mają unikalne etykiety (8 oraz 15). To metryka podobieństwa tekstu, nie poprawności matematycznej. Nie zmieniano progu, nie usuwano treści; konieczne odrębne ustalenie, czy oczekiwanie historycznego podobieństwa jest aktualne po rozbudowie rozdziałów. Formalne E3/DG-01 bez zmian.
