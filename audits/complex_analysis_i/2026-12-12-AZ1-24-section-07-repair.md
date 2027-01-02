# AZ1-24 — audyt naprawczy sekcji 7

12.12.2026. Przydział właściciela AZ I bez zmian. Gałąź az1-integration-2026-12-08. Wejście 06e1781d37bfb0acb697f9f8b8c66bc065afae15; źródło po poprawkach a0473e57cee7ab3d64278ef11914cdaf242cf7de, commit ff9787e9b80556753bc067e488938d04067b06a4. 23 grupy lokalnych zastąpień, sekcje 1–6 zachowane bajtowo. Nie dodano twierdzeń ani przykładów.

## Odczyt jednostek (naprawczy, nie czysta stabilizacja)

| Jednostka | R3 | S3 | DG-01 — zakres sprawdzony i naprawiony |
|---|---|---|---|
| az1:lem:removability-local-compact | naprawiono: borelowskość przed użyciem cap_in | naprawiono: kwantyfikatory dysków, miara i potencjał | zwartość, monotoniczność, przedłużenie miary, całkowalność, jawny dobór wymiernego środka i promienia, przeliczalna subaddytywność, gęstość; przypadek pusty |
| az1:thm:zero-capacity-subharmonic-removability | naprawiono: lokalna nierówność średniej, niepustość, niezależność promienia | naprawiono: SH, R_z, typ potencjału i przedłużenia miary | u+ψ/n, ograniczenia, stała harmoniczna, półciągłość i dobrze określona średnia okręgowa, supremum i regularyzacja, lokalne sklejenie, składowe, jednoznaczność reprezentanta i konieczność |
| az1:thm:zero-capacity-harmonic-removability | zachowano: równoważność i jednoznaczność, skończoność obu przedłużeń | naprawiono: równość ograniczenia, wybór R_a,M_a i typy | przedłużenia obu znaków, zerowa suma prawie wszędzie i punktowo, harmoniczność, gęstość, maksimum na zwartym dysku |
| az1:thm:zero-capacity-holomorphic-removability | zachowano: równoważność i jednoznaczność | naprawiono: równość ograniczenia, typy składowych, rzeczywiste C^2 | przedłużenie harmoniczne, równania CR na gęstym dopełnieniu i przez ciągłość na U, kryterium ciągłych pochodnych, pełny argument konieczności |

Tekst ciągły: borelowskość E ustalona przed założeniem cap_in(E)=0; sprecyzowana dziedzina i przeciwdziedzina funkcji w definicji ograniczenia modułu. Rozróżnienie lokalnego ograniczenia z góry i modułu oraz warunku wystarczającego dla usuwalności holomorficznej zachowane. Nie stwierdzono potrzeby zmiany tez.

## Zależności i technika
Odczytano 14 różnych celów (17 wystąpień po zmianie) w sześciu źródłach: AZ1-14 83e42709cd35b5bf7ae58f3d12383da61dbe, AZ1-21 7def7627e7a79fdd258e4a1ad5fe892fb37046a1, PDE-19 aaebb2a942633c56d5a512aa5b02dc2726b119a6, AZ1-22 8a849fff11c18af19a7ff5006a190be130d9ea8e, AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf, AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0. Bloby zgodne z raportem tworzeniowym. W źródle rozdziału sprawdzono również definicję pojemności wewnętrznej i twierdzenie o potencjale zbioru zwartego o pojemności zero. 53 etykiety zachowane, 84/84 lokalne ref, 105 atlasref (53 cele), 35 dowodów, stos środowisk bez błędów. Kontrola tekstowa przez API, nie produkcyjny resolver. Brak checkoutu wykonawczego. Rejestry M/E, kanoniczny i inwentaryzacja nie zawierają jeszcze ścieżki szkicu (nie nadawano formalnych statusów).

Audyt naprawczy 7/7 sekcji i 35/35 dowodów. Następnie pierwszy czysty odczyt stabilizacyjny sekcji 1–2 (8 dowodów, 12 jednostek numerowanych oraz tekst ciągły), dalej kolejne sekcje; drugi odrębny czysty odczyt i sceptyczny odbiór po ostatniej istotnej zmianie. CI/PDF, pełna historia archiwalna, produkcyjny resolver i formalne E3/DG-01 pozostają otwarte. Bez aktywacji i zmian ITER6.
