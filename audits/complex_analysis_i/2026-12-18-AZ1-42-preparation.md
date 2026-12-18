# AZ1-42 — rozpoznanie materiałowe i przygotowanie (18.12.2026)

Baza rozpoznania `6d6465c68ead7954048522efffc2cdc154a74a58`; rodzic zapisu `03165350d42721843c25ddf0059267aef5f2137b`.
Przydział właściciela AZ I wyłącznie do `drafts/pl/complex_analysis_i/42-przestrzenie-hardyego.tex`, planu i lokalnych raportów AZ1-42. Na bazie nie istniało aktywne ani szkicowe źródło o numerze 42; stan AZ I 45/50 pozostaje bez zmian. Nie przejmujemy HA, OP ani ME.

## Rozpoznanie i kanoniczni właściciele

Odczytano 96 rzeczywistych plików (25 HA, 23 ME, wybrane AZ I, OP, FA i 19 szkiców AZ I); kwerenda nazw i treści w źródłach i wynikach wyszukiwania. Odczytano dodatkowo OP-candidate 21/22/25 oraz pięć źródeł archiwalnych migracji OP; brak drugiego właściciela ogólnego H^p i F. i M. Riesza w sprawdzonym zakresie. Wyszukiwanie GitHub nie było indeksowane na najnowszym SHA, więc służy wyłącznie do wskazywania kandydatów; źródła odczytywano na przypiętej bazie. Nie jest to dowód wyczerpania wszystkich gałęzi historycznych lub całego archiwum.

- HA-12: holomorficzne H² na półpłaszczyźnie i dysku, granica w L², charakterystyka współczynnikowa i izometria. Wykorzystano wprost przypadek H² na dysku, bez kopiowania dowodu. Równoległy audyt HA-12 zmienił blob `3b8bb463b893f29c303bc55f1ceb3b873984fcdb` → `b1a61e615065f33d369a978a189048bd1f34c62b` → `4f093ed860990f12bcd445d6eae4f0f7d4c52f7c`; cały fragment od definicji H² na kole do następnego wniosku (definicja, twierdzenie i dowód) pozostał identyczny bajtowo. Nie awansowano statusów HA-12 na nowy blob.
- HA-03: Poisson, Fejér, Parseval i aproksymacje jedności; HA-09: wycentrowany operator maksymalny na R, silne oszacowanie L²; w AZ1-42 tylko przeniesienie na okrąg i nowe oszacowanie nietangencjalne.
- HA-20: rzeczywiste atomowe Hardy i ich charakterystyki; nie utożsamiamy z analitycznym H^p. OP-21/25: mnożniki H∞, jądro Hardy'ego, przesunięcie i RKHS; pozostają przy właścicielach. OP-candidate/22: H² z wartościami wektorowymi, nie dublujemy.
- AZ1-19/20/21: sprzężenie harmoniczne, Poisson dla ciągłych danych i subharmoniczność potęg modułu; AZ1-41: topologia O(D). AZ1-38 ma Jensen, ale w bieżącym dowodzie jednoznaczności wystarcza nierówność średniej dla logarytmu modułu.
- ME: normy, zupełność, twierdzenia graniczne, wariacja, Tonelli, regularność i jednoznaczność reprezentacji. Sześć użytych rozdziałów ME ma formalnie pending/E0: kontrakty potrzebnych twierdzeń odczytano, bez awansowania właścicieli.

Właściciele jawnych odsyłaczy (16):
- HA-12: `4f093ed860990f12bcd445d6eae4f0f7d4c52f7c`; DG-01 verified, E E3 (formalna ewidencja na starszym blobie, użyty fragment zgodny).
- AZ1-41: `f4b2203940cf7486402a69efa0132bf6f2820e1e`; DG-01 verified, E E3.
- ME-14: `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5`; DG-01 pending, E E0.
- AZ1-21: `7def7627e7a79fdd258e4a1ad5fe892fb37046a1`; DG-01 verified, E E3.
- AZ1-10: `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c`; DG-01 verified, E E3.
- AZ1-20: `1393eb8b87ef2386463e5034baa3a3abf2ec9288`; DG-01 verified, E E3.
- AZ1-11: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`; DG-01 verified, E E3.
- HA-03: `fd2de268aee143ba1b40c85a2b55d0b57807f1f1`; DG-01 verified, E E3.
- HA-09: `3a512c37ff793c7773f9a18733521964ec11a80c`; DG-01 verified, E E3.
- AZ1-19: `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf`; DG-01 verified, E E3.
- ME-08: `f3b6b0a687891c507585dabd9738ef8acad83c7b`; DG-01 pending, E E0.
- AZ1-09: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`; DG-01 verified, E E3.
- ME-16: `9a5db7b53a74cc9ce4844f95cceba3ae81db3cc8`; DG-01 pending, E E0.
- ME-12: `f19810777ce1c0780a1ccb53636b76199a9ffa0f`; DG-01 pending, E E0.
- ME-20: `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c`; DG-01 pending, E E0.
- ME-21: `87a497048f3ffde0bffb4898d00dfe6e92eb80be`; DG-01 pending, E E0.

## Przygotowany zakres

Szkic blob `34f13150cd9eab7599400bd7b46598acd96b073e`, 711 wierszy, 4 sekcje, 11 jednostek numerowanych, 9 dowodów.
1. Definicja H^p dla wszystkich 0<p≤∞; monotoniczność średnich, oszacowania na zbiorach zwartych, Banach lub zupełna metryka potęgowa, inkluzje.
2. Granice nietangencjalne, okręgowy operator maksymalny; kontrola Poissona przez rozkład na łuki, L² i granice nietangencjalne przy użyciu gęstości.
3. Majorant |f|^(p/2) przez Poissona nieujemnej funkcji L² (jawna ekstrakcja podciągu przez współczynniki Fouriera). Dwie ograniczone funkcje holomorficzne jako iloraz; bez zer mianownika prawie wszędzie dzięki harmonicznemu logarytmowi i Fatou. Fatou, nierówność maksymalna i pełna zbieżność w L^p dla skończonych p; dla H∞ izometria bez twierdzenia o zbieżności w normie L∞. Nie używa rozkładu wewnętrznego/zewnętrznego (AZ1-43).
4. Izometryczny ślad Fouriera dla p≥1, jednoznaczność typu Privalova w H^p, F. i M. Riesz dla miar zespolonych z nieujemnym widmem. Nie twierdzimy, że udowodniono szerszą wersję Łuzina–Privalova dla dowolnych funkcji holomorficznych bez warunku Hardy'ego. Zakres interpretacji Privalova do rozliczenia w audycie naprawczym. Bez nowych samodzielnych przykładów.

## Kontrole i stan

- 32/32 wystąpienia atlasref do 30 różnych celów, 12/12 lokalnych odsyłaczy, 16 unikatowych etykiet, brak kolizji z 45 aktywnymi rozdziałami AZ I na izolowanym zestawie z aktywacji AZ1-41. Stos środowisk czysty.
- Skaner `tools/check_math_standards.py` blob `c5ad8265c6a759780b7f42447ea257a9c890bf1f`, na izolowanej kopii szkicu w docelowej ścieżce chapters/pl (skaner nie wchodzi do drafts): 9 kandydatów integral-domain usunięto przez jawny obszar całkowania T, końcowo 0 kandydatów, self-test PASS. Nie jest to produkcyjny resolver.
- Cztery równoległe commity od bazy dotyczą HA-12 i nieaktywnej ekspansji TD4-18; plan AZ I i inne właściwe bloby niezmienione. Nie modyfikujemy rejestrów aktywnego katalogu, mastera, manifestu, workflow ani innych skryptów.
- Przed audytem naprawczym; nie nadano E3, DG-01, R3/S3 ani technicznego PASS. Bez dodatkowego CI/PDF i bez ponawiania AZ1-41.

**AZ1-42 — Następnie:** audyt naprawczy 11 jednostek, 9 dowodów i tekstu ciągłego czterech sekcji; szczególnie granice i majorant, przejścia L^p dla p<1 i p=∞, całka względem miary zespolonej i zakres jednoznaczności brzegowej. Potem wspólny E3/DG-01 i wspólny S3/R3.
