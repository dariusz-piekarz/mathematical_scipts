# Algebra różniczkowa — odbiór rozbudowy DA-20–27

## Zakres i źródło
ITER6, dokładny commit produkcyjny `45193b51addfd82523bae736bf556772482f1e48`.
27/27 rozdziałów aktywnych; DA-01–19 pozostają na niezmienionych blobach i historycznych odbiorach.
DA-20–27: 66 nowych własnych dowodów, 21 przykładów, pełne audyty M/DG-01/E3/S3/R3 zgodnie z raportami lokalnymi. Łącznie 475 jednostek formalnych, 229 dowodów, 107 przykładów/kontrprzykładów.
Wyniki głębokie zewnętrzne wyodrębniono i wskazano dokładne źródła, m.in. ADH 2017, twierdzenia Rosenlichta, Aschenbrennera–van den Driesa i van der Hoevena oraz twierdzenie o różniczkowej własności wartości pośredniej z 2022 r.

| Rozdział | Blob |
|---|---|
| DA-20 | 9deafb0cc276a490d3605112b82f8e3e912ad094 |
| DA-21 | 176b7c2f388c520d000cd237a8cd5563be6ac347 |
| DA-22 | 68d5be0aa07d7f2a50852123b7852813e3a048c2 |
| DA-23 | 272de335e51b19e6bf9f2e22d1e98cb78654c877 |
| DA-24 | b0b5e7ee68b41c2aac88944b45abebfda22ca3c6 |
| DA-25 | aa6a73764aa82a2f0f4fc741927f3d39328599ca |
| DA-26 | d2cf4d303ac1e6eee7bfcefaeff6c0c98e9c5964 |
| DA-27 | d90b43470363c8d0e477a6a3a96b47568ae68877 |

## Spójność i CI
Raport źródłowy: `audits/differential_algebra/2026-12-28-DA20-27-globalny.md`.
- 554 etykiety, 802/802 rozwiązanych odsyłaczy z właścicielami, 0 duplikatów, 0 odsyłaczy do późniejszych rozdziałów DA. 749 wewnętrznych, 53 zewnętrzne, 21 dokładnych zewnętrznych właścicieli, aliasy AA/AP uwzględnione.
- 25/25 regresji DA20–27, 29/29 testów routera, terminologia DA 27/27, kontekstowy skaner nowych rozdziałów bez naruszeń.
- Dedicated DA 52402627329 SUCCESS; canonical content index 52402627346 SUCCESS; standards 52402627340 SUCCESS; scoped router 52402627624 SUCCESS. 10/10 uruchomień tego commitu SUCCESS.
- Dedykowany workflow kompiluje wyłącznie DA PDF i niezbędne cztery AUX (TG, AA, AP, KAT w draftmode), niezależnie od dotychczasowego szerokiego workflow.
- Pierwsze inspekcje produkcyjne wykazały zbędną samotną stronę z dwiema liniami przejścia DA22→23 oraz dwa błędne wydrukowane symbole implikacji w Lemacie 25.2. Usunięto tylko zbędny most, poprawiono komendę LaTeX, dodano regresję. Żadne hipotezy, dowody, przykłady, etykiety i odsyłacze nie zmieniły się w tych deltach. Pierwsze i drugie artefakty nie zostały wydane jako gotowy tom.

## PDF i przegląd wizualny
- Artefakt 18094138040, 247 stron, 1 854 978 bajtów.
- SHA256 ZIP: 28d3608a05c81ce1cdb3219f4f64568e14b1d20beacf4260010f0a7788fb6bbd.
- SHA256 PDF: 9a4b16afefe9eadd0d9e4b671afe744dbdd76268430a68dde92e9fa250c81a50.
- Dokładny spis treści 27/27; ostatni rozdział kończy się kompletną sekcją o ograniczeniu o-minimalności.
- Log: 0 undefined/multiply defined, missing character, Overfull h/vbox, czy duplikatów celów.
- 1048 nazwanych celów; 937/937 wewnętrznych linków ma istniejące cele. 30 zewnętrznych GoToR (12 AP, 9 AA, 6 KAT, 3 TG) do zadeklarowanych plików PDF, 14 URI.
- Wszystkie 248 stron poprzedniego artefaktu obejrzane jako render, a 247 stron ostatecznego wyrenderowane i porównane. 213 stron identycznych pikselowo po uwzględnieniu usuniętej strony; zmiany treści składu tylko na fizycznych 6, 7, 216 i 229 (pozostałe różnice to przesunięcie numeracji). Ostatni render stron zmienionych oraz 217–247 sprawdzony: strona 217 otwiera już DA-23, strona 229 ma prawidłowe symbole implikacji. Brak blokujących usterek, ucięć i samotnej strony. Treść całego nowego zakresu sprawdzono również w ekstrakcji pod kątem niepoprzedzonych ukośnikiem komend LaTeX.
