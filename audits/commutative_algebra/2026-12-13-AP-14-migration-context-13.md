# AP-14 — lokalny odbiór kontekstu migracyjnego i globalny skan, partia 13

AP-owner; AGENTS.md 763afaeca98643e8f8aed77158cfb218cd010b2c. Źródło AP-14 8cd0d8359d7af5abfa8d8a4205bf11b3764311ad, preview ALG-17 943ae94640f06a1a8903878f6c681a828af94297 i ALG-18 f785df6dc9a009a467b2663c41d32151d4564cca, bez zmian. Odczyt zmienionych kontekstów i bezpośrednio dotkniętych zastosowań, nie ponowny audyt dowodów.

| Zakres | Wynik |
|---|---|
| ALG-17, stożek styczny | PASS: po usunięciu definicji algebraicznej pozostaje definicja Spec(gr_m A), na niezerowym noetherowskim pierścieniu lokalnym; gr z AP-14 określone przed zastosowaniem. |
| ALG-17, punkt afiniczny i węzeł | PASS: lokalizacja w AP-14 nie wymaga noetherowskości; maksymalne ideały punktu spełniają hipotezy. Zachowano przykład afiniczny i jego zależność od późniejszego Hilberta–Samuela. Węzeł i liczby dualne mają te same algebry z gradacją, geometryczna interpretacja pozostaje w ALG. |
| ALG-17, filtracje i Artin–Rees | PASS: A noetherowski, I ideał, M fg; przypomnienia nie rozszerzają zakresu tez. Zachowane etykiety sekcji dla nawigacji. |
| ALG-17, przecięcie Krulla, rząd i dziedzinowość | PASS: rozdzieloność dla lokalnego noetherowskiego A; rząd z AP-14 stosowany dla niezerowych elementów, zgodnie z konwencją formy początkowej. |
| ALG-17, Hilbert–Samuel i regularność | PASS: ponownie ustanowiony lokalny kontekst i ciało reszt; M fg, gr_m M jest skończenie generowany przez iloraz modułu Reesa, gr_m A jest ilorazem algebry wielomianów. Naturalna surjekcja i kryterium dziedzinowości zachowują hipotezy; przykład CM i rachunek Hilberta–Samuela węzła korzystają z zachowanych wyników. |
| ALG-18, stożek normalny | PASS: przypomnienia zwykłej Rees są tłem, bez stosowania jej noetherowskiej tezy do ogólnych schematów. Definicja stożka normalnego pozostaje niezależna od ciała; struktura A/I i dokładność lokalizacji zgodne z AP-14. |
| ALG-18, deformacja do stożka normalnego | PASS: rozszerzona Rees dla dowolnej przemiennej k-algebry, bez warunku noetherowskości; lokalizacja g, włókna nad 0 i poza 0 oraz płaskość zgodne. Skończony typ stosuje się wyłącznie przy skończonym typie A nad k; przypadki I=0 oraz I=A pozostają prawidłowe. |

28 wystąpień kwalifikowanych odsyłaczy w preview (21+7), sprawdzonych w lokalnych kontekstach. Brak koniecznych poprawek. Zachowano 80 dowodów i 25 przykładów po normalizacji zmienionych odsyłaczy zgodnie z raportem 11. Nie powtarzano ich matematyki.

## Globalni importerzy
Raport 12: 25/25 ALG, 13/13 AP. Pobrany artefakt 16696879581 z wcześniejszego PR #46 jest zgodny z SHA256 a7f632a56347bc4e73d5c28908f87b79cfa329bb70ad1754306bf30c3bb209af; zawiera wyłącznie zbiorcze statystyki indeksu i raport bramki, nie pełny wykaz źródeł odsyłaczy. Nie stanowi dowodu globalnego braku importerów. Zamiast ponawiania kompilacji przygotowano izolowany skan git grep dokładnych 16 etykiet w całym śledzonym drzewie, z wykluczeniem archiwów, audytów, szkiców i nieaktywnego preview. Gałąź ap-14-importer-scan-2026-12-13, commit feee0f3efff00fcc632f1c55c5b97bff0134d730. Przypięty kandydat 04c7029bd83218f50d26d76363d2dcf23ebedafd i baza cd66d35c1221a85f5dbed46e0d93b0f7400d2383. Workflow wyłącznie na izolowanej gałęzi, bez PDF, bez zmian źródeł i bez formalnych statusów. Ostatnie sprawdzenie API nie zwróciło jeszcze przebiegu; odbiór i analiza artefaktu otwarte. Nie traktować braku wyników jako PASS.

## Zależność AP-13
ITER6 cd66d35c1221a85f5dbed46e0d93b0f7400d2383, dwa commity względem 939140b: zmiany wyłącznie RTPC-22 i jego raport. PR #46 head ffcf662c663988c810163a586ad4841e58e05b45, merged=false, mergeable=true. Aktualnie odczytane przebiegi head: notation gate 49166796653 FAIL, RTPC/FSG 49166796674 FAIL; cztery pozostałe workflow 49166796671,49166796698,49166796672,49166796664 PASS. Mergeable nie oznacza odebranych bramek. Bez scalenia i bez ingerencji w RTPC. Następnie: odbiór skanu, rozliczenie rzeczywistych importerów, ograniczone przekazanie i uzgodnienie bazy przed aktywacją. Bez ponawiania AP-13/14.
