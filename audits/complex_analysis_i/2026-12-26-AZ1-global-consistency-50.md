# AZ I — końcowy globalny S 50/50

26.12.2026 — **PASS w uzgodnionym zakresie AZ1-01–50**. Kandydat wejść: `06bcc20c12e0fe677c658cc8a2212dc30a226cf5`, tree `3d64469e755eefe76b9c3c6937564343c3955d14`. Master `bb2f344208c1d5e9601bcd9da4e898fbf636b171`, manifest `00394c16bc9edff9c686e9a72dbfb51ba3eae832`. Nie jest to odbiór aplikacji ani globalny PASS całego repozytorium.

## Dowody

- Etap I: `2026-12-26-AZ1-global-consistency-50-part1.md`, commit e8d708d — struktura, graf, kwerenda archiwum, delta S43, DG/ALG/AA.
- Etap II: `2026-12-26-AZ1-global-consistency-50-part2.md`, commit 3303afa — 25 zależności ME.
- Etap III: `2026-12-26-AZ1-global-consistency-50-part3.md`, commit 3037417 — HA, AZ1-48/50, wszystkie 43 historyczne S rozliczone.
- Etap IV: `2026-12-26-AZ1-global-consistency-50-part4.md`, commit 40be94a — 7 nowych rozdziałów, 86 przypisań, umiejscowienie materiału i rozdzielenie zakresu.

50/50 aktywnych źródeł na dokładnie zgodnych blobach; master, katalog, manifest i rejestry zgodne. Wszystkie formalne E3 i DG-01 (50/50) oraz dotychczasowe świadectwa techniczne zachowane. CI 51968274189 90/90, resolver 51968274094 (1154 dokumentów, 25527 etykiet, brak błędów odsyłaczy), wcześniejszy techniczny kandydat 283a18a36e3a9217262eaf0cdb50488d14505fdf i PDF 671 stron — wykorzystano zgodne świadectwa z etapów, nie ponawiano CI/PDF. Od S43 dodano wyłącznie 7 wierszy input w masterze; brak zmiany kolejności wcześniejszych pozycji.

1080 unikalnych etykiet, 1242 odsyłacze lokalne, 1692 kwalifikowane (1184 wewnętrzne, 508 zewnętrzne), 324 różne krawędzie wewnętrzne, 0 brakujących wewnętrznych i 0 odsyłaczy do późniejszych pozycji, graf wewnętrzny acykliczny. 27 plików archiwum i 20 historycznych szkiców zachowane; wycofane nieaktywne kopie AZ1-40–46. Nie twierdzimy, że przeszukano wszystkie gałęzie ani wszystkie niejawne zależności semantyczne. W szczególności zachowane rozróżnienie treści AZ/HA/OP i terminologia „granice niestyczne”.

## Rejestr i jego aktualność

S43: 500 przypisań, 423 niezmienione, 43 zmiany mastera, 34 pozostałe zmiany rozliczone w etapach I–III; jedno zmienione źródło AZ1-48. Dodano 4 przypisania wynikające z rozszerzenia AZ1-48 (AZ1-05/07/16, AM2-11). Nowe AZ1-40–46: 86 przypisań właścicieli, 65 zgodnych i 21 rewalidowanych oraz 7 przypisań mastera. Łącznie **597 przypisań aktualnych blobów** (w tym 50 masterów). Zachowano wszystkie historyczne kontrakty i historię wpisów S. R: odnowiono wyłącznie 25 zmienionych przypisań w 6 rekordach, zachowując poprzednie świadectwa i historię. Status R pozostaje PASS; nie oznacza nowego przebiegu pełnej bramki.

Od punktu etapu IV zmiany GMT, HA-25 i narzędzi CI/testów pozostają poza rzeczywistymi wejściami AZ. Pięć odpowiednich wycinków katalogu/rejestrów porównano bez różnic. 259 dodanych/185 usuniętych aliasów od etapu IV do 04f50e4c; dalsza delta do kandydata: 460 dodanych/259 usuniętych, wyłącznie ME-29/30 i GMT-06–24; brak przecięcia ze wszystkimi kwalifikowanymi celami AZ oraz brak zmian pozostałych grup aliasów. Nie zmieniono źródeł AZ ani ich 597 przypisań w stosunku do rozliczonych wejść. Zapis obejmuje tylko rejestr, raport i lokalny plan; bez zmian innych skryptów.

| Rozdział | Aktualny blob | Przypisania S | Zmienione przypisania R | S |
|---|---|---:|---:|---|
| AZ1-01 | `99a844b81bb8d224104e155350ca3988dcb67e85` | 7 | 0 | PASS |
| AZ1-02 | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` | 6 | 0 | PASS |
| AZ1-03 | `6a7235de1819226b60878f91af8cbda40b2aefe2` | 5 | 0 | PASS |
| AZ1-05 | `6222a5802e34522ed653c221130382be4ec78243` | 8 | 0 | PASS |
| AZ1-06 | `eab47f367439aabfbadbf3b7351e2b7886b2ed31` | 8 | 0 | PASS |
| AZ1-08 | `364977f823fb630b0b4527625b960e003c1d8ba8` | 9 | 0 | PASS |
| AZ1-09 | `a4d65eb2a4b36b2d7c34be313b291b8da818c559` | 9 | 0 | PASS |
| AZ1-10 | `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c` | 9 | 0 | PASS |
| AZ1-11 | `d65646d3192f9a5a5396e7f7d8767c84af357ffe` | 11 | 0 | PASS |
| AZ1-07 | `0d5943891f4f73a96bde6b81d0f84c0c32684ed4` | 13 | 0 | PASS |
| AZ1-12 | `d4158fe476e07f3252fc37b62875fd9324c8b03c` | 17 | 0 | PASS |
| AZ1-13 | `94b44aa8876513d99ccc90cfa6c2c690ad460a47` | 7 | 0 | PASS |
| AZ1-14 | `83e42709cd35b5bf7ae58f3d12383da12ad61dbe` | 8 | 0 | PASS |
| AZ1-15 | `3069de24d94968db4b7f016c192c1badbea7f516` | 8 | 0 | PASS |
| AZ1-16 | `d1a4fdb4883d3250f72366190751fe294fb2c04e` | 8 | 0 | PASS |
| AZ1-17 | `aa153a8726c57a1bdf4af6525a0ca5960f13293b` | 12 | 0 | PASS |
| AZ1-18 | `dc249224b2863209085b1c813793a371f010af74` | 9 | 0 | PASS |
| AZ1-04 | `059e3ade09bfe6f1c89a98e166491d271a61fd65` | 5 | 0 | PASS |
| AZ1-25 | `8e0d4ffef53e6a087cfc66c2c046a9a17f108344` | 8 | 0 | PASS |
| AZ1-26 | `39f3eac7553a2c262bbd8e58e89503203e320c42` | 11 | 0 | PASS |
| AZ1-27 | `36f80c73dc9607692892084528bd825f78ac022e` | 13 | 0 | PASS |
| AZ1-28 | `cc4de72fad9ec9defb980e93293668c87c721271` | 11 | 0 | PASS |
| AZ1-19 | `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf` | 14 | 0 | PASS |
| AZ1-20 | `1393eb8b87ef2386463e5034baa3a3abf2ec9288` | 11 | 0 | PASS |
| AZ1-21 | `7def7627e7a79fdd258e4a1ad5fe892fb37046a1` | 9 | 0 | PASS |
| AZ1-22 | `8a849fff11c18af19a7ff5006a190be130d9ea8e` | 13 | 0 | PASS |
| AZ1-23 | `c841b0302a4be5e7ee69ce05ae7d395309fb6c70` | 12 | 0 | PASS |
| AZ1-24 | `d17a87e84619a6a5f3c45bc9a471539daa4cd050` | 17 | 0 | PASS |
| AZ1-29 | `c4fbe001ea89eec48886ba550432cfc00455de99` | 15 | 0 | PASS |
| AZ1-30 | `4cd515ed574a6b4398244d5c9714148058ee8d03` | 25 | 0 | PASS |
| AZ1-31 | `7e18f1072411a0dc6f388256608df14bf45da2a6` | 16 | 0 | PASS |
| AZ1-32 | `abfa9578f951373863ff1da15a8992cc4c457990` | 9 | 0 | PASS |
| AZ1-33 | `6ae05d109a1cc8a1c19b9f329b676438d25e307e` | 9 | 0 | PASS |
| AZ1-34 | `81c713df7cf3b49830b3eaa8d702e4c8489b2b82` | 11 | 0 | PASS |
| AZ1-35 | `77600e9a5edabf27eb4a0bfd8ee4fd0dfa71ad0c` | 15 | 0 | PASS |
| AZ1-36 | `1e646c4b27adfb1de2d23f45969f8b704c361a0d` | 19 | 0 | PASS |
| AZ1-37 | `e8d4fdfb483b4feb7833b5ef88b1ee69b1172503` | 17 | 1 | PASS |
| AZ1-38 | `027731538aa77ff1f88fa6b10207f5f4f4e926a8` | 14 | 0 | PASS |
| AZ1-39 | `f9ee9a566032da0733c0aef6d6e67468fa59861e` | 12 | 0 | PASS |
| AZ1-40 | `7f0ebcda62968505b099e7c7400d096fb353bb57` | 7 | 0 | PASS |
| AZ1-41 | `f4b2203940cf7486402a69efa0132bf6f2820e1e` | 9 | 0 | PASS |
| AZ1-42 | `4211c95875af495a0bc03592668b238388a3c468` | 17 | 8 | PASS |
| AZ1-43 | `53b676f0db93df56b9e1a286131d7201f0709a43` | 19 | 8 | PASS |
| AZ1-44 | `5e64d88f902c9bd5b13d2cebc3d66b8cf47e1865` | 15 | 5 | PASS |
| AZ1-45 | `d54d87f30457db5167f630e0f0b9bee11414b60a` | 13 | 0 | PASS |
| AZ1-46 | `d3309f6d7f15860cd4445055e3ca27dad9439f5a` | 13 | 0 | PASS |
| AZ1-47 | `9cb1657189ff34fe95e59511961d280ab1f4cc0a` | 15 | 0 | PASS |
| AZ1-48 | `1f114e7d41a2110b93c340ff5b17e753be8f4d3f` | 17 | 2 | PASS |
| AZ1-49 | `a24382cf2861046fcac04b0dc930eadebf22a2a4` | 15 | 0 | PASS |
| AZ1-50 | `364ffe4194837119b079c03ce48aec806c442567` | 17 | 1 | PASS |

Wynik: 50/50 S PASS na aktualnych wejściach. Zakończenie uzgodnionego zakresu; ewentualny odbiór pełnej aplikacji pozostaje odrębną bramką wspólną.
