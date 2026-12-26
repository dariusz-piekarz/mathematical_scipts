# AZ I — globalny S 50, etap 2: rewalidacja Teorii miary

26.12.2026 — **globalny S nadal otwarty**. Zakres etapu: wyłącznie siedem zmienionych właścicieli ME, stan po raporcie `2026-12-26-AZ1-global-consistency-50-part1.md` i commicie `e8d708d129cbdcf73e82fa2ae8f79bc8562a25fc`.

Porównano 14 dokładnych blobów (7 par stary/nowy), 24 różnych etykiet w 93 jawnych wystąpieniach, 25 przypisań zależności w S43. Wszystkie zbiory rozdziałów korzystających z danego właściciela odpowiadają historycznym przypisaniom. Dla każdej etykiety porównano całe środowisko i bezpośredni dowód, jeśli występuje, z dodatkowym porównaniem oddzielnego dowodu ogólnego ME-21 i kontekstu wzoru biegunowego. 14 środowisk identycznych, 10 z wyjaśniającą zmianą zapisu lub treści; 17 bezpośrednich dowodów ze zmianami. Weryfikacja zmian kontraktów i konkretnych użyć nie jest ponownym pełnym audytem matematyki wszystkich 93 wystąpień lub wszystkich treści właścicieli.

| Właściciel | Rozdziały AZ | Etykiety | Wystąpienia | Stary → nowy blob |
|---|---|---:|---:|---|
| ME-04 | AZ1-12 | 2 | 2 | `5909ede35bd1d0a5aede12c5c994003fd69d88a2` → `b5263b2aac32c63e13a0a3a2ba36f54d4d685284` |
| ME-08 | AZ1-12, AZ1-20, AZ1-21, AZ1-22, AZ1-23, AZ1-24, AZ1-29 | 7 | 31 | `f3b6b0a687891c507585dabd9738ef8acad83c7b` → `98bb6fac30fac913fe86c6f7f9a803ff56a1adff` |
| ME-12 | AZ1-12, AZ1-21, AZ1-22, AZ1-23, AZ1-24 | 4 | 29 | `f19810777ce1c0780a1ccb53636b76199a9ffa0f` → `936b0af4f84192cf46584ecc78cd2e3daaf3da88` |
| ME-13 | AZ1-20, AZ1-21, AZ1-22, AZ1-30 | 2 | 6 | `29a2ddd208d01b7a28d6fb8083b9cc0426d092c4` → `6b0e77b8ac1d839b145264d567d787fd24c26bc9` |
| ME-20 | AZ1-22, AZ1-23, AZ1-24 | 5 | 16 | `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c` → `d99c0a234b78c65477587b9043a67a012b19db11` |
| ME-21 | AZ1-22, AZ1-23, AZ1-24, AZ1-30 | 2 | 5 | `87a497048f3ffde0bffb4898d00dfe6e92eb80be` → `9f219d4462f70a91f8f366b125c2c8ff21ea5954` |
| ME-22 | AZ1-24 | 2 | 4 | `a4cda3335f8ff83488f3a147a5094bb644135d38` → `3c58cff0b475c68c09d68aa9ddae2329639a6d7e` |

## Rozliczenie kontraktów

### ME-04

Twierdzenia o niezmienniczości i zewnętrznej regularności bez zmian. Doprecyzowano dziedzinę podobieństwa i skończoność miar przy odejmowaniu; AZ1-12 zachowuje użyte oszacowania i niezmienniczość.

Etykiety i miejsca wystąpień (numery wierszy w zweryfikowanych źródłach AZ):
- `thm:invariance-lebesgue`: AZ1-12: 461.
- `thm:lebesgue-outer-regular`: AZ1-12: 1396.

### ME-08

MCT, Fatou, DCT, przeliczalna addytywność oraz zgodność Riemann–Lebesgue bez zmiany tez. W całce zespolonej doprecyzowano argument funkcji, mierzalność części i liniowość; DCT uzupełniono o mierzalność modyfikacji i kolejność uzasadnienia całkowalności a.e. W dowodzie zgodności całek poprawiono właściciela kryterium Darboux na AM1-30 (etykieta istnieje, treść zgodna), nie zmieniając zakresu twierdzenia. AZ1-12 stosuje zgodność składowo, AZ1-20 liniowość i oszacowanie modułu; pozostałe zastosowania graniczne utrzymują dotychczasowe hipotezy.

Etykiety i miejsca wystąpień (numery wierszy w zweryfikowanych źródłach AZ):
- `thm:mct`: AZ1-21: 221, 478, 716; AZ1-22: 423, 787, 1601; AZ1-24: 314, 521, 2034, 2547, 4676.
- `thm:fatou`: AZ1-21: 655, 1513; AZ1-24: 3308, 3956; AZ1-29: 895.
- `def:complex-integral`: AZ1-20: 54.
- `thm:integral-complex-linear`: AZ1-20: 337.
- `thm:dct`: AZ1-12: 585; AZ1-20: 918; AZ1-22: 168, 415, 1286, 1793; AZ1-23: 972; AZ1-24: 554, 2979, 3214; AZ1-29: 1613.
- `cor:integral-countable-partition`: AZ1-12: 263.
- `thm:riemann-to-lebesgue`: AZ1-12: 1271.

### ME-12

Tonelli i Fubini: zmieniono jedynie nazwy środowisk twierdzeń, a w dowodach doprecyzowano funkcje przekrojowe, przypadki zerowej/nieskończonej miary, całkowalność i modyfikację na zbiorach miary zero. Miara produktowa: stwierdzenie niezmienione; zgodność z miarą Lebesgue'a: doprecyzowano całkowitość wymiarów i że niezupełność dotyczy miary, nie samej σ-algebry. Nowy argument dla zbiorów zerowych przez pokrycia prostopadłościanami nie jest kołowy. AZ1-12 explicite używa ograniczenia miary Lebesgue'a do σ-algebry produktowej, pozostałe kontrakty nie zmieniły się.

Etykiety i miejsca wystąpień (numery wierszy w zweryfikowanych źródłach AZ):
- `thm:tonelli-12`: AZ1-21: 316, 760, 1004; AZ1-22: 494, 1355, 1830; AZ1-23: 1633; AZ1-24: 173, 465, 501, 1232, 2400, 3062.
- `thm:fubini-12`: AZ1-12: 1246; AZ1-21: 1009; AZ1-22: 649, 1434, 1837; AZ1-23: 1640; AZ1-24: 282, 548, 1464, 3007.
- `thm:product-measure-12`: AZ1-24: 455, 1070, 1125, 2362, 2501.
- `thm:lebesgue-products-12`: AZ1-12: 1265.

### ME-13

Twierdzenie o zamianie zmiennych i równanie biegunowe identyczne. Uzupełniono dowód o addytywność, skończoność na zbiorach zwartych, moduł ciągłości jakobianu, mierzalność przeciwobrazów i złożeń. W przykładzie biegunowym doprecyzowano globalną bijekcję, dodatni jakobian i lokalną odwrotność (AM2-21, etykieta i hipotezy zweryfikowane). AZ1-20 i AZ1-30 stosują twierdzenie do dyfeomorfizmów C¹, AZ1-21/22 do całkowania biegunowego funkcji odpowiednio nieujemnych lub modułu/składowych.

Etykiety i miejsca wystąpień (numery wierszy w zweryfikowanych źródłach AZ):
- `thm:change-variables-13`: AZ1-20: 740; AZ1-30: 3569.
- `eq:polar-13`: AZ1-21: 312, 757, 1069; AZ1-22: 473.

### ME-20

Definicja Radona, lemat dla σ-skończoności i regularność skończonej miary metrycznej bez zmiany tez. Dowody doprecyzowują rosnące borelowskie pokrycie i lipschitzowskość odległości. W definicji nośnika dodano dowód domkniętości; pełną miarę wyrażono poprawnie jako zerową miarę dopełnienia. AZ1-24 już używa dokładnie tego warunku oraz przeliczalnej bazy C, więc żadna korekta źródła AZ nie jest potrzebna.

Etykiety i miejsca wystąpień (numery wierszy w zweryfikowanych źródłach AZ):
- `def:radon-measure-20`: AZ1-22: 39; AZ1-23: 830; AZ1-24: 155, 2908.
- `lem:radon-sigmafinite-inner-20`: AZ1-23: 836, 986.
- `thm:finite-metric-regular-20`: AZ1-22: 762, 1611; AZ1-23: 1554; AZ1-24: 143, 433, 1107, 1815, 4211.
- `def:support-radon-20`: AZ1-24: 1323.
- `thm:support-fullmass-20`: AZ1-24: 1338.

### ME-21

Twierdzenia o reprezentacji na zwartym metrycznym K i na lokalnie zwartej przestrzeni Hausdorffa mają te same przesłanki i wnioski. Zapis całki i zdanie o braku wymagania globalnego ograniczenia L doprecyzowano. Porównano dowód bezpośredni i oddzielny dowód ogólny (supremum zawartości otwartej, kompaktowość nośników, kryterium Carathéodory'ego); zmiany wyjaśniają istniejące kroki, nie zmieniają reprezentowanej klasy miar. AZ1-22 stosuje wersję C_c, AZ1-23/24/30 wersję zwartą z jednoznacznością.

Etykiety i miejsca wystąpień (numery wierszy w zweryfikowanych źródłach AZ):
- `thm:compact-riesz-21`: AZ1-23: 879; AZ1-24: 687; AZ1-30: 2320.
- `thm:riesz-positive-21`: AZ1-22: 229, 1738.

### ME-22

Definicja zbieżności wąskiej: jedynie jawne indeksowanie ciągu; lemat o prawdopodobieństwach na zwartym metrycznym Y bez zmiany tezy. Dowód uwzględnia pustą przestrzeń i rozwija metodę diagonalną; termin ośrodkowość i zapis całek zgodne. Wszystkie trzy zastosowania w AZ1-24 wymagają podciągu miar probabilistycznych na zwartym metrycznym K.

Etykiety i miejsca wystąpień (numery wierszy w zweryfikowanych źródłach AZ):
- `def:narrow-measures-22`: AZ1-24: 201.
- `lem:compact-prob-22`: AZ1-24: 399, 2005, 2463.

## Stan kolejki

Wszystkie 25 przypisań ME rozliczone bez konieczności zmian AZ. Razem z etapem I: 29/34 zmienionych przypisań zależności rozliczone. 39/43 historyczne rozdziały mają teraz zachowane albo rozliczone kontrakty. Pozostałe historyczne AZ1-20, AZ1-30, AZ1-48, AZ1-50:
- HA-03 → AZ1-20 i AZ1-30 (2 przypisania);
- HA-20 → AZ1-20 (1);
- HA-06 → AZ1-48 (1);
- AZ1-48 → AZ1-50 (1) oraz zmiana samego źródła AZ1-48.
Następnie siedem nowych AZ1-40–46; formalne S całego skryptu dopiero po zamknięciu kolejki.

Przy zapisie ITER6 przesunął się na `4a08abf0b693c33a914781895edaf2905372bb27` (zmiany GMT-11, rejestrów i narzędzi CI/testów). Właściwe wejścia AZ i ME nie zmieniły się, rekordy AZ we wszystkich czterech zmienionych rejestrach porównano — identyczne. Nie ponawiano E3/DG-01, CI, PDF ani globalnego resolvera. Nie aktualizowano jeszcze formalnych statusów S.
