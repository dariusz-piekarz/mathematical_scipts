# ALG-05–10 — kontrola odsyłaczy i naprawa migracji AA (07.12.2026)

Wszystkie sześć początkowych blobów odpowiada raportowi uzgodnienia 00–10. Zachowano historyczne pokrycie 87 dowodów i 78 przykładów (liczby jawnych środowisk w źródłach rozdziałów, bez rozwijania input). Nie wykonano nowego audytu rachunkowego.

| ALG | Etykiety | Zwykłe odsyłacze | atlasref | proof | przyklad |
|---|---:|---:|---:|---:|---:|
|05|43|10|3|18|17|
|06|35|5|3|13|12|
|07|48|14|3|14|15|
|08|40|8|3|12|11|
|09|30|9|5|14|12|
|10|27|16|7|16|11|

Brak duplikatów etykiet w poszczególnych źródłach i środowisk lstlisting/minted. Wszystkie 62 zwykłe odsyłacze istnieją w źródłach tomu I albo modułach shared/pl: tw:ga10-weak w slabe_twierdzenie_lefschetza.tex; thm:xvii-blowup w rozdmuchanie_punktu_kohomologia.tex. Sprawdzono rzeczywiste etykiety wszystkich 24 kwalifikowanych odsyłaczy w AA, TOP, KAT; dwa błędne kwalifikatory AA naprawiono, pozostałe cele poprawne.

- ALG-05: AA-40 -> AA-24 (aa:prz:integral-cusp-normalization); 31c01e9178116a826a6de1d2e0eb320848a69197 -> 108d7c38ebff3e4a84143a40b49b400b7fd32e33; commit 0d82ff1daa7a51dff4c3ef361a57b7dcd877c32e.
- ALG-08: AA-37 -> AA-21 (aa:tw:transcendence-degree); 0295e02a85901ab794920528a314e859e4fa3216 -> ab5b4c396135769f512818d02391c2d7a56710dd; commit 9d9bf02695906700e8c2dde38dbd90dd066e020e.

Zmiany ograniczone do kwalifikatora i odpowiadającego mu opisu odsyłacza. Nie zmieniono matematyki, etykiet ani przykładów. Zachować wcześniejsze pokrycie w udokumentowanym zakresie; CI/PDF i wykonanie resolvera po poprawkach nadal otwarte. Kontrola statyczna nie zastępuje testu aplikacji ani potwierdzenia pełnego składu PDF. Formalne E3/DG-01 pozostają otwarte dla wszystkich sześciu rozdziałów.
