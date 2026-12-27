# AF-01–05 — techniczny odbiór kontekstu, 27 XII 2026

Wszystkie pięć odrębnych workflow na dokładnych commitach
znaczników ma status completed/success. Sprawdzono wszystkie kroki
z jobów: walidację żądania i checkoutu, testy rozdziałów, kompilację
LaTeX, diagnostykę PDF, odsyłacze i publikację artefaktów. Wszystkie
kroki PASS. Artefakty obecne i niewygasłe.

| AF | Blob sprawdzonego źródła | Commit znacznika | Run | Artefakt |
|---|---|---|---:|---:|
| 01 | b1f4d680b1f783eb3be762977356dc226c82fa90 | 6180f0817752ec66e0ad22c3355452d44f8c4097 | 52077341629 | 17962648627 |
| 02 | ee82448533be1a112e7fd5d2b2cac431ba9bf8e7 | 142b79a77474c99af5f3b7eb08b6cb4f99131d19 | 52078158765 | 17963875358 |
| 03 | 959c2df74a03f5458cac7b68f56b2442b04d83ed | ea343ef8bd86f2a7f869e6991d8da2ca9e63b047 | 52078163732 | 17963905325 |
| 04 | 7ae8fa6c06ac2eac129a53b2b79dcd9c966579a8 | 03d264052aadddcc95bdafe7a92623f4ffdd0663 | 52078168406 | 17964015059 |
| 05 | c0cdff55e0ab346132cea41ff8407483c4a0d36e | 4da1de09c6f1199b510e773a87a3429c4f9cef58 | 52078172563 | 17963855427 |

AF-01 kompilowany samodzielnie, AF-02–05 w tym samym kontekście
01–05, bez późniejszych zmian tych źródeł. Testy rozdziałowe
11+12+14+15+18 = 70/70 PASS. Lokalny skład tego kontekstu
35 stron, obejrzane arkusze wszystkich rozdziałów, brak przepełnień
i nierozwiązanych lokalnych odsyłaczy. Nie pobierano i nie
porównywano binarnie artefaktów produkcyjnych. Nie jest to globalny
odbiór całego skryptu ani weryfikacja wszystkich aliasów biblioteki.
Globalny resolver, pełny PDF po rozbudowie i renumeracji oraz
uzgodnienie rejestrów pozostają w planie.
