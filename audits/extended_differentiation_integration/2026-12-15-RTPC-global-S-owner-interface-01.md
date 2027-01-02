# RTPC-01–29 — globalny S, etap 1: właściciele i interfejsy

Migawka odczytu f89533ad77febcb5355b2c5b8b9e1eacf7048fa8. Nie awansuje statusów S. Bez ponawiania matematyki, E3/DG-01, PDF lub resolvera.

## Dane wejściowe
Raport 2026-12-15-RTPC-29-formal-acceptance.md: 29/29 rozdziałów, 100 wewnętrznych, 135 wychodzących i 42 przychodzące relacje, zero nierozwiązanych. Graf jawny nie jest pełnym grafem dowodowym. Odbiór RTPC-29: 13/13 R3 i S3, 13/13 teorii 2+1, 9/9 dowodów, PDF 395 stron, 9/9 nowych stron odebranych.

## Uzgodnienie zakresów z AM2
Raport AM2 2026-12-13-AM2-global-consistency-final-review.md potwierdza rozdzielenie: AM2 podstawowy rachunek, RTPC-17/18/19 ogólne rozwinięcie; AM2-07 dowodzi szeregu Neumanna niezależnie, RTPC-18 stosuje go do odwrotności. Pełne dowody twierdzeń o funkcji odwrotnej i uwikłanej pozostają w RTPC-18; nie zastępować ich odsyłaczami zwrotnymi AM2. Wersje dydaktyczne zachować do rozliczenia jednostkowego. AM2-28–37: rachunek euklidesowy, ME ogólna teoria miary, GMT teoria geometryczna, RTPC-03 bezwzględna ciągłość. To uzgodnienie zakresu, nie decyzja o usunięciu żadnego bloku.

Odczyt aktualnych źródeł AM2-15 (50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac), AM2-16 (8616b2a5f08b3069255c4002af7d06c8ef7041bf), RTPC-17 (cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1), RTPC-19 (9c878afbe70cc4627ebc060a180fc1e88970bf43) potwierdza zachowanie fizycznych wspólnych etykiet. W szczególności ma2:def:frechet, ma2:thm:frechet-chain, ma2:lem:vector-increment, ma2:thm:mean-value-inequality. Kwalifikowany cel rozstrzyga tożsamość; nie usuwać etykiet. Historyczny inwentarz 18 par z formalnego odbioru RTPC-29 (6 identycznych, 3 tezy identyczne z innym dowodem, 9 różnic sformułowania) pozostaje podstawą kolejnego etapu, bez deklaracji pełnego rozliczenia 18/18. Rejestr reference_migration_approvals.json nie zawiera w odczytanym tekście rekordów RTPC; brak wpisu nie jest sam w sobie błędem przy zachowanych fizycznych etykietach.

## Niejawne zależności — cztery miejsca potwierdzone
FA-06 blob 4979dd42f42c84bc97491a79baff40933fc080a5, cor:norming (w. 333–351) i cor:dual-separates (w. 392–403) zapewniają wymagane interfejsy.
* RTPC-29, w. 390–398, thm:vector-stieltjes-measure: FA-06::cor:dual-separates. Przestrzeń Banacha jest Hausdorffa i lokalnie wypukła; równość wartości wszystkich ciągłych funkcjonałów na różnicy miar implikuje równość miar. Zależność dowodowa, zgodna; nazwana w tekście, bez kwalifikowanego odsyłacza w tym miejscu.
* RTPC-17, w. 340, lem:ftc-banach14: FA-06::cor:norming dla rzeczywistej przestrzeni unormowanej, supremum po kuli dualnej; zgodna.
* RTPC-17, w. 661 i 848: FA-06::cor:dual-separates; zgodność interfejsu rozdzielania punktów. Dokładne zakresy lokalne i pełna klasyfikacja grafu w następnym etapie.
* RTPC-19, w. 277–278, ma2:lem:vector-increment: już jawny atlasref do FA-06::cor:norming, nie liczyć jako nowej niejawnej relacji.

## Otwarte
Pełne jednostkowe rozliczenie 18 par AM2/RTPC i pozostałych AM2-18/20 wobec RTPC-18; skan niejawnych zależności wszystkich 29 rozdziałów; kwerenda treści archiwalnych (odczyt drzewa nie stanowi kwerendy treści). Uzupełnienie zakresu dopiero po rozliczeniu braków. Brak zmian źródeł, aliasów i rejestrów; globalnego S nie oznaczono PASS.
