# RTPC-22 — przydział, pochodzenie i sekcja 1 (13.12.2026)

Kontynuacja po przekazaniu RTPC-21 (cc09f20ca4bfdd5859e8658c5c87408aed73a5d2). AGENTS i wskazane standardy odczytane. Przydział RTPC-DK01-22-2026-12-13, ograniczony do RTPC-22; nie przejmuje RTPC-23/27/28 ani cudzych prac. Aktualny blob 94417400b0fcad227a04be0c1ed4be4e743748a7 zgodny z inwentaryzacją 2f8448c14eae7d0cbb39e52e8f9df4a44ea00724. W drzewie ITER6 brak późniejszego raportu/przydziału RTPC-22; status in_progress pochodzi z historycznego kandydata migracji TM-30/TM-32, nie świadczy sam o aktywnej równoległej pracy. Plan globalny opisuje jego konkretną partię i brak dalszego odbioru.

## Rozliczenie wcześniejszego stanu

- DG-01: in_progress, baseline ff37a5af61387f14f348b5300dbb49a2a80a991b, commit rejestracji d2f9b934bd3b4a969ac24168a62bb23e7f1a0790. Naprawczy blok miary dowolnej b4320a8f14ccf479d7c45a7fbfb7bf78d754b34d; nie zaliczono czystych odczytów, CI/PDF. Obecny rejestr E0, M/E linked, CI/PDF/S unknown. Nie ma podstawy do automatycznego formalnego PASS.
- AF-15B: audyt 34 (mierzalność i Bochner), 44 (czysty 2/2 na f5d1b39e48918066e8a1bf9dc5460058ef10366f), audyt kontrolny reorganizacji 28.11 na 3ce034449f7298dd37e0e328a8e2b7a5749bf3d3 (CI 46129213799 i 46129213841 PASS; bez nowej kontroli PDF). Odzyskano pełny ostatni blob; nie powtarzać zgodnych rachunków i dowodów, uwzględnić zmiany po migracji.
- ME-30: raport kontrolny Birkhoffa z 27.11 dotyczy przede wszystkim RTPC-23, nie jest dowodem odbioru całego RTPC-22.
- RTPC-22 rzeczywiście nosi tytuł „Mierzalność i całka Bochnera”. Nazwa pliku historyczna: Pettis, Dunford, Gelfand i miary wektorowe mają dalsze rozdziały. Nie przenosić ich ponownie.
- 1030 wierszy, 23 jednostki, 12 dowodów, 2 przykłady, 25 etykiet. Sekcje: 7+13+3 jednostki, dowody 2+8+2.

Porównanie po etykietach z AF-15B: identyczne definicje silnej/słabej mierzalności i istotnej ośrodkowości, lemat mierzalności normy, definicje L1/Lp i wniosek zupełności L1. Definicja prostej funkcji różni się treścią, Pettis ma zmieniony dowód. Kryterium Bochnera, DCT, Fubini, zgodność z Riemannem i dowód zupełności Lp mają delty. Nowe względem AF-15B: uwaga o dowolnej mierze, lemat granic, przykład nieośrodkowy oraz trzy jednostki dowolnej miary. Względem migawki ff37a5af wszystkie jednostki sekcji 1 identyczne; w sekcjach 2–3 zmiany dotyczą m.in. prefiksów B/R i niektórych dowodów, do porównania jednostkowego. 

## Sekcja 1 — diagnostyka

| Jednostka | R3 | S3 | Zakres |
|---|---|---|---|
| def:vector-simple15b | PASS | defekt | Typ funkcji, argument, funkcja charakterystyczna i indeksy w definicji komórek. |
| def:measurability15b | PASS | defekt | Jawny mierzalny zbiór zerowy, odróżnienie zmiennej punktowej od funkcji prostej, zakres definicji dla dowolnej miary. |
| def:weak-measurable15b | PASS | defekt | Jawna mierzalność względem Sigma i borelowskiej sigma-algebry ciała. |
| def:essential-separable-range15b | PASS | PASS | Mierzalny zbiór zerowy, domknięta podprzestrzeń, ośrodkowość. |
| thm:pettis-meas15b | PASS | defekt | Typy ciągów, jawny zbiór zbieżności, normujące funkcjonały z FA-06, ogony i Borel–Cantelli z ME-02. |
| rtpc:rem:pettis-arbitrary-measure | PASS | defekt | Jawny kontekst dowolnej zupełnej miary, indeksy i mierzalność funkcji wyboru, przypadek Y=0. |
| rtpc:lem:strong-measurable-limit | PASS | defekt | Typ ciągu i granicy, definicja silnej mierzalności poza wspólnym mierzalnym zbiorem zerowym, zakres X. |

Zależności potwierdzone: FA-06 4979dd42f42c84bc97491a79baff40933fc080a5 (def:dual-topological, thm:hb-normed), ME-02 7eb4751ce38e55a5cbc8f2c796fe4ca0b1b20e7c (def:complete-measure, thm:measure-continuity, thm:borel-cantelli-1), ME-06 7cc4bf6e9b3bdbd04c8ec25a93e9d764ac52a696 (def:simple-function). Kanoniczne prefiksy FA i ME potwierdzone w parserze d826d084c226c8391dbc5787a1e196fbb1405c76. Wprowadzenie ma niepotrzebny kontekst obejmujący całą część; doprecyzować lokalne domyślne założenia rozdziału. 

Nie nadano statusów stabilizacji. Następnie naprawa sekcji 1 na wskazanym blobie; zachować etykiety, sekcje 2–3 oraz treść matematyczną historycznych odbiorów. Bez zmian wspólnych rejestrów.

## Wykonanie sekcji 1

Commit 04fffff536ccdc7d9e5ec832509a28ffff913415, blob f033ce23a395438d873e8498e0cf1ce9611e6f6a. 17 reguł zamian, 25/25 etykiet w tej samej kolejności, bilans środowisk PASS. Ponowny odczyt zgodny; sekcje 2–3 identyczne bajtowo. Jawny kontekst rozdziału, charakterystyka i prawie wszędzie, przestrzeń sprzężona i jej typ; funkcja prosta z jawnością punktu, indeksów i przestrzeni; ogólna definicja silnej mierzalności również dla niezupełnej miary, bez twierdzenia o mierzalności borelowskiej samego reprezentanta. Definicja słabej mierzalności z obiema sigma-algebrami. Istotna ośrodkowość bez zmian. Dowód Pettisa dla skończonej zupełnej miary zachowuje metodę historyczną (normująca rodzina, ogony, Borel–Cantelli), z typami i odsyłaczami FA-06, ME-02. Uwaga dla dowolnej zupełnej miary jawnie rozlicza przypadek zerowy i mierzalny wybór pierwszego minimizatora. Lemat granic ma jawny ciąg, funkcję graniczną, wspólny zbiór zerowy i podprzestrzeń. R3/S3 naprawczo rozliczone 7/7 jednostek, 2/2 dowodów; nie jest to czysta stabilizacja. Bez formalnego E3/DG-01, bez CI/PDF i zmian rejestrów wspólnych.

Następnie sekcja 2, pierwsza partia: mierzalność normy, całka funkcji prostej, definicja Bochnera, L1, kryterium całkowalności (pięć jednostek). Porównać hipotezy i dowody z AF-15B, odróżnić przypadek skończonej miary od sekcji 3; zachować notację B/R oraz właścicieli ME. Nie ponawiać matematyki RTPC-21.
