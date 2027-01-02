# AM2-37–40 — uzgodnienie R3/S3 i przekazanie techniczne (12.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Przypięte źródła i dowody: b7a1f97733aad2d6b9b265d6665d28fe55a6d881. Odczytano 24/24 raportów, porównano zakresy wierszy PASS/PASS z oboma raportami diagnostycznymi: 217/217, bez braków, nadmiarowych jednostek ani duplikatów. Cztery łańcuchy raportowanych blobów zgodne z historycznym początkiem i aktualnymi końcami. Nie powtarzano dowodów matematycznych.

| Rozdział | R3/S3 | Historyczny blob | Aktualny blob | E | DG-01 |
|---|---|---|---|---|---|
| AM2-37 | 32/32 | cd6f3105ca113491d3c3f4d0c71de0147e4a38ec | 702eff7d4126d48a0de994205093e69463de8bda | E0 | in_progress |
| AM2-38 | 54/54 | 9294eb78afe97338994874919da06fb23887e21f | 4bd914b69646540025f615a7a507445972eec063 | E0 | in_progress |
| AM2-39 | 56/56 | d9b5c42a15b74b0d6709deb4d7b4c848a501c39f | 79d919ad54ac6f86535140457355094caeacb39c | E0 | in_progress |
| AM2-40 | 75/75 | 589009f1b761c8139e03620ac0b8c0dd5dd98b28 | bea12a391d8a71fcdff87458c4af7e1438d145b9 | E0 | in_progress |

- AM2-37: [część 1](2026-12-12-AM2-37-40-R3-S3-repair-part1.md), [część 2](2026-12-12-AM2-37-40-R3-S3-repair-part2.md), [część 3](2026-12-12-AM2-37-40-R3-S3-repair-part3.md), [część 4](2026-12-12-AM2-37-40-R3-S3-repair-part4.md).
- AM2-38: [część 5](2026-12-12-AM2-37-40-R3-S3-repair-part5.md), [część 6](2026-12-12-AM2-37-40-R3-S3-repair-part6.md), [część 7](2026-12-12-AM2-37-40-R3-S3-repair-part7.md), [część 8](2026-12-12-AM2-37-40-R3-S3-repair-part8.md), [część 9](2026-12-12-AM2-37-40-R3-S3-repair-part9.md), [część 10](2026-12-12-AM2-37-40-R3-S3-repair-part10.md).
- AM2-39: [część 11](2026-12-12-AM2-37-40-R3-S3-repair-part11.md), [część 12](2026-12-12-AM2-37-40-R3-S3-repair-part12.md), [część 13](2026-12-12-AM2-37-40-R3-S3-repair-part13.md), [część 14](2026-12-12-AM2-37-40-R3-S3-repair-part14.md), [część 15](2026-12-12-AM2-37-40-R3-S3-repair-part15.md), [część 16](2026-12-12-AM2-37-40-R3-S3-repair-part16.md).
- AM2-40: [część 17](2026-12-12-AM2-37-40-R3-S3-repair-part17.md), [część 18](2026-12-12-AM2-37-40-R3-S3-repair-part18.md), [część 19](2026-12-12-AM2-37-40-R3-S3-repair-part19.md), [część 20](2026-12-12-AM2-37-40-R3-S3-repair-part20.md), [część 21](2026-12-12-AM2-37-40-R3-S3-repair-part21.md), [część 22](2026-12-12-AM2-37-40-R3-S3-repair-part22.md), [część 23](2026-12-12-AM2-37-40-R3-S3-repair-part23.md), [część 24](2026-12-12-AM2-37-40-R3-S3-repair-part24.md).

Diagnostyka: [37–38](2026-12-11-AM2-37-38-R3-S3-diagnostic.md) i [39–40](2026-12-11-AM2-39-40-R3-S3-diagnostic.md).

Errata metadanych części 16: poprawny blob zależności AM2-36 na przypiętym kandydacie oraz w uzgodnieniu partii 9/10 to 3dfd28ab86a3b30582421c520dc2616725aa82bc, nie 3dfd28ab86a3b1069cedf22474f73c5f179651b. Nie zmieniano dowodu. Cel odsyłacza ma2:ch:oriented-integrals dodany w AM2-40 istnieje w AM2-39 na aktualnym blobie.

Historyczne reviewed_blob, dowody i statusy pozostają bez zmian. Uzgodnienie nowych źródeł przez pending_consolidation_revalidation w M/E, bez awansu E3/DG-01. Pełne porównanie historycznych zależności i produkcyjnego resolvera pozostaje otwarte; raporty częściowe dokumentują lokalnie sprawdzony zakres. CI/PDF aktualnych źródeł, WebGL/Atlas i wspólne bramki niezaliczone w tym odbiorze. Na b7a1f97733aad2d6b9b265d6665d28fe55a6d881 zaobserwowano przebieg terminologiczny push 49034005708 success, nie utożsamiać go z kompilacją książki ani pełnym odbiorem.

Partia 10/10: 217/217; globalnie 1377/1377 napraw diagnostycznych, nie formalny PASS DK-01 całego skryptu bez pozostałych wymaganych dowodów. Następnie zbiorczy kandydat AM2 i centralny odbiór.
