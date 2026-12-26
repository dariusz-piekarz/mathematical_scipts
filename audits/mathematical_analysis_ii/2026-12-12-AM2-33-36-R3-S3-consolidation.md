# AM2-33–36 — uzgodnienie R3/S3 i przekazanie techniczne (12.12.2026)

Właściciel AM2-DK01-R3S3-2026-12-11. Przypięte źródła 4add6c8176b15407e4a6e57970d93aa3a7c021f9. Kontrola 11/11 raportów na c443ac27a92e3de203fa4e086923de00e6e4ce22: 154/154 wierszy PASS/PASS, 4/4 łańcuchy blobów. Aktualne końce ponownie potwierdzone. Bez ponawiania E3/DG-01.

| Rozdział | R3/S3 | Historyczny blob | Aktualny blob | E historyczne | DG-01 |
|---|---|---|---|---|---|
| AM2-33 | 29/29 | a26108f3d7d9223e77efdc4387940136e7551685 | 61db44c8f2c3bf7f476609c13e06bd30d0dcc72d | E3 | in_progress |
| AM2-34 | 54/54 | 544c714622cc79bc9f3665258fb3f4d6f2918d10 | 5d538557108ebb8cfd9d2c1e58209e857fac1019 | E0 | in_progress |
| AM2-35 | 41/41 | 6527a120bc310f1de59ffc9b1cbe6e8d6a7e368e | b8c84a3e028fb7c30ce85930f621a234f9e65851 | E0 | in_progress |
| AM2-36 | 30/30 | 38b406305ce270f7cd1cff6db73aebd58f3a5832 | 3dfd28ab86a3b30582421c520dc2616725aa82bc | E0 | in_progress |

- AM2-33: [część 1](2026-12-12-AM2-33-36-R3-S3-repair-part1.md), [część 2](2026-12-12-AM2-33-36-R3-S3-repair-part2.md), [część 3](2026-12-12-AM2-33-36-R3-S3-repair-part3.md).
- AM2-34: [część 4](2026-12-12-AM2-33-36-R3-S3-repair-part4.md), [część 5](2026-12-12-AM2-33-36-R3-S3-repair-part5.md), [część 6](2026-12-12-AM2-33-36-R3-S3-repair-part6.md).
- AM2-35: [część 7](2026-12-12-AM2-33-36-R3-S3-repair-part7.md), [część 8](2026-12-12-AM2-33-36-R3-S3-repair-part8.md), [część 9](2026-12-12-AM2-33-36-R3-S3-repair-part9.md).
- AM2-36: [część 10](2026-12-12-AM2-33-36-R3-S3-repair-part10.md), [część 11](2026-12-12-AM2-33-36-R3-S3-repair-part11.md).

Historyczne reviewed_blob, dowody i statusy zachowane. Dodano pending_consolidation_revalidation w obu rejestrach. M/E linked i inwentaryzacja migawkowa bez zmian. Różnice wejść historycznych E:
| Zależność | Historyczny blob | Bieżący blob |
|---|---|---|
| chapters/pl/mathematical_analysis_i/33-zastosowania-rachunku-calkowego.tex | 34a1c39b711ac8f3ade38b3a6881653656363c85 | missing |
| chapters/pl/mathematical_analysis_ii/30-calki-wielokrotne-i-zamiana-zmiennych.tex | 4e60dc6a42f34cdd53c31aff96609a19524c2439 | 2d81b6fe775c2cf77edba2c7afe8cfcf264c2cbb |
| chapters/pl/mathematical_analysis_ii/31-calki-na-zbiorach-nieograniczonych-i-z-osobliwosciami.tex | 9ddeadbd7d41180afb6870fb2cc45726fae98f35 | debfbd9e7e1f38a33bf84f6dd7409b8b5018eb8b |
| chapters/pl/mathematical_analysis_ii/32-calki-zalezne-od-parametrow.tex | 07af47da4b4b335537959cc34751f5794e7e550d | c0920251dda43c7e5eab1a01a9dbfe200ed2c1b7 |
| chapters/pl/mathematical_analysis_ii/34-miara-hausdorffa-i-calkowanie.tex | 997dae2c286749e0673ea354bfff79813b44741f | 5d538557108ebb8cfd9d2c1e58209e857fac1019 |
| chapters/pl/mathematical_analysis_ii/35-krzywe-dlugosc-i-prostowalnosc.tex | d111578ad499a3a7bc54e67e00db86a521b7a163 | b8c84a3e028fb7c30ce85930f621a234f9e65851 |

Nie utożsamiać różnic z regresją ani PASS. Kontrole semantyczne w raportach 1–11; pełne uzgodnienie produkcyjne centralnie. Otwarte: CI/PDF aktualnych źródeł, WebGL/Atlas, produkcyjny resolver i terminologia. Przekazanie merytoryczne partii 9/10; następnie AM2-37–40 (217 zgłoszeń). Globalnie 1160/1377 napraw i rewalidacji.
