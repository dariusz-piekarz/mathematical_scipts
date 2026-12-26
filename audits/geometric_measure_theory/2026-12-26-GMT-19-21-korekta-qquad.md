# GMT-19 i GMT-21 — korekta odstępów matematycznych

W końcowej kontroli produkcyjnego PDF GMT-21 odnotowano literalne
`qquad` w rozkładzie miary osobliwej. Kwerenda wszystkich źródeł GMT
wykazała drugi taki przypadek w GMT-19, we wzorze dla brzegu zredukowanego
dopełnienia. W obu przypadkach jedyną zmianą w treści jest dodanie
brakującego ukośnika: `,qquad` → `,\qquad`. Matematyczne twierdzenia,
dowody, przykłady, etykiety, odsyłacze i założenia pozostają identyczne.
Nie powtarzano niezwiązanych audytów matematycznych ani DG-01.

## Produkcja GMT-21 przed korektą

Head `cebd288a60c250b9f648e6c8b3836ac56288112d`, blob
`e76f2216603fd9b9f16fa6308ad328a6a072de54`.
ME/GMT global 51989781899 SUCCESS, canonical 51989781527 SUCCESS,
notation 51989781494 SUCCESS, scope contract 51989781274 SUCCESS,
router 2/3 51989781923 i 3/3 51989781927 SUCCESS, pełny PDF GMT07
51989781675 SUCCESS. Bezpośrednie GMT12–22 51989781699 cancelled
(nie liczone jako PASS), router 1/3 był jeszcze w kolejce podczas sprawdzenia.

Artefakt 17928238255, exact head; ZIP SHA-256
`44b5e14427855893a59f99299cb378b6d02e9d2fc5156439e8c2b69ace4e0a21`
zweryfikowany; PDF SHA-256
`15e8fb6f2e53dd3e8518f6a2cbb5a267aeeaee22047c23d28e8de171e4ae9ba3`,
204 strony, 139 zakładek, 883 odsyłacze (873 wewnętrzne, 0
niedziałających, 262 w indeksie); bez pustych stron lub tekstu poza stroną,
bez przepełnień i nierozwiązanych etykiet w logu. Wyrenderowano i przejrzano
wszystkie strony fizyczne GMT21 (185–190). Dostrzeżona literówka
wymaga ponownego odbioru technicznego nowego bloba, nie jest ukrywana pod
zielonym wynikiem CI.

## Rewalidacja

Nowy test źródeł wszystkich rozdziałów GMT chroni przed niezapisanymi
ukośnikami w poleceniach `quad`, `qquad`, `qand` oraz przed
przyklejeniem liter bezpośrednio do komend `\quad` i `\qquad`.
Zmienione wejścia: GMT19 i GMT21; testy ME/GMT 360/360, Reader 102/102,
scope 99/99, notacja 338/338. Lokalny skład po poprawkach nie zawiera
literalnego `qquad`. Produkcja zmienionych blobów oczekuje.
W lokalnym składzie 210 stron, bez błędów preflight i przepełnień;
sprawdzono wizualnie oba zmienione wzory (strony fizyczne 168 i 189).
