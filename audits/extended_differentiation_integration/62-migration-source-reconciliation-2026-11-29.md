# RTPC — rozliczenie migracji, etap I: aktualność źródeł i etykiety

Baza kandydata 67f9600b9c7919e33137f822ed2dece5fa3a5527; porównanie z gałęzią biblioteka-matematyczna-iteracja-6 w rewizji 856a6cf43928ecffcdb7702783afd25ff5278624. Drzewa obu rewizji odczytano w całości (bez truncation). Wszystkie 19 plików w staged i planned_sources manifestu mają w kandydacie pierwotne SHA blob. W gałęzi integracyjnej 17/19 blobów zgodnych; różnice tylko w AM1-42 i AM1-43, po jednej zmienionej linii, bez zmian etykiet. AM1-42: zamiana dx na d lambda_1(x) w komentarzu o osobliwej części miary Cantora, blob f90fe2357c598a4bcb4577d7622a3884a3cc2df2. AM1-43: jawne rozróżnienie zgodności Lebesgue/KH w twierdzeniu o zbieżności zmajoryzowanej, blob 59fe2a436ffd56d9ff0ae7022dbd3addcaaeb75e. Obie zmiany przeniesiono do rozdziałów 11 i 12 RTPC, przy czym w AM1-43 dodano również argumenty funkcji podcałkowych i elementów miary. Wersje aktywne niezmienione.

CI 46293706968: job static 141442813701 PASS, 7/7 testów, 682 unikalne etykiety, 432 zachowane etykiety historyczne (suma staged.labels, added.preserved_labels oraz added.moved_labels). Kompilacja w toku podczas kontroli. Nowy commit wymaga CI.

## Podział odpowiedzialności — robocze warunki migracji

| Źródło | Zakres docelowy | Co zostaje w źródle |
|---|---|---|
| AM1 36–43 | RTPC 3–12, łącznie z historycznymi etykietami przeniesionymi w obrębie kandydata | klasyczny Riemann, Darboux, Lebesgue; sprawdzić minimalny pomost BV/AC |
| AM2 10 | RTPC 19 — granice pochodnych i całek wektorowych | ogólna zamiana granic oraz dwa wyniki skalarne wskazane w manifest.retained_at_source_labels |
| AM2 25 | RTPC 20 — wektorowe funkcje pierwotne | ustalić potrzebne odsyłacze dla rachunku całkowego AM2 |
| AF 14–15 | RTPC 17–18 — rachunek Gâteaux/Frécheta, wyższe pochodne i lokalne twierdzenia | elementy niezbędne dla dalszej AF zastąpić odsyłaczami; sprawdzić FSG |
| AF 15A/B | RTPC 21–28 — całki wektorowe, miary generowane i różniczkowanie | ustalić pomosty używane przez dalsze rozdziały AF |
| TM (ME) 25,26,29,32 | RTPC 2,13,16 — pomosty i swoiste zastosowania | konstrukcje i pełne wyniki teorii miary pozostają w TM |
| TM (ME) 30 | RTPC 22–28 — całkowanie i zastosowania | miary wektorowe, wariacja, półwariacja, RNP; dokładne porównanie hipotez 23 par wyników z docs/pl/rtpc_me30_reconciliation.md przed usunięciem powtórzeń |

Nie usuwano żadnego aktywnego pliku i nie aktualizowano katalogu. Zgodność SHA potwierdza aktualność źródła, nie zastępuje porównania zakresu twierdzeń ani inwentaryzacji wszystkich odsyłaczy przychodzących. Następny etap: inwentaryzacja odsyłaczy przychodzących do AM1/AM2/AF i mapa przeniesionych etykiet do docelowych rozdziałów; następnie uzgodnienie ME-30 i decyzja o ostatecznej strukturze.
