# AT-17 — próba pierwszej stabilizacji (2026-12-06)

Faza: stabilization_attempt; clean: false; wejściowy blob 2e1f8c9ffa9435594031a137c3e4d44f99d71a70; wynikowy blob c3b51e4738df9b18ac56b4573463624a5ff3c2b0. Stabilizacja pozostaje 0/2, ponieważ wprowadzono poprawki.

## Kontrola
- W początkowych sekcjach sprawdzono normalizację parametryzacji tubularnej, wspólny promień, homotopię metryk, pustą podrozmaitość oraz domenę punktowanego ściągnięcia. Definicję uramowania ograniczono do gładkich izomorfizmów w konstrukcjach gładkich; dodano argument jednostajnej aproksymacji ciągłych uramowań przez gładkie oraz wersję względną na walcu, z kontrolą najmniejszego rozciągnięcia. Doprecyzowano konwencję Thoma nad pustą bazą, domenę Q/∂Q i wybór rurki poza ∞.
- W dowodzie dualności i lokalnego rachunku kapowego potwierdzono konwencję pierwszej ściany sympleksu z AT-11; współczynniki całkowite i modulo 2, przypadek n=0 i torsja. Sprawdzono konstrukcję lokalnego modelu liniowego i radialne ściągnięcie dla widm MO/MSO, skończony etap CW, zgodność orientacji końców walca, stabilizację przez dodanie prostej.
- W zależnościach potwierdzono istnienie twierdzenia o klasie Thoma i dualności Poincarégo (AT-11, blob 739627de81c28127018f6d79883524c405fc19b5), wynik o pierwszym stabilnym pniu (AT-16, 6ef572193d6e13c706d8b0c51e3a4039ce8c2901), etykiety transwersalności względnej (DG-15, 40ffa495e4fb898f11b031f73d6390667291f5d7), otoczenia tubularnego (DG-16, 05d1387d7a72b8376d9bed945b36e469bd276824), klasy Thoma (DG-17, 82ee0db52ea6cd3fcdb1429f468e7a0bd74a5c87). Nie powielano ogólnych dowodów geometrii różniczkowej.
- Ponowny odczyt zmodyfikowanego źródła: 18 unikatowych etykiet, brak nierozwiązanych lokalnych ref/eqref, 12 dowodów, 8 przykładów; środowiska sprawdzone przy zapisie. Nie dodano przykładów ani nie zmieniono innych rozdziałów.

## CI
Dla 05a936f3: AT-17–18 (47633173138), AT-17–DG-19 (47633173163) i bramka notacyjna (47633173147) PASS. Globalny CI nadal FAIL. Dla 2f278221 nowe CI w toku (AT-17–18: 47633499347). Odbioru wizualnego PDF i uruchomienia listingu nie wykonano.

Następnie pełny odczyt stabilizacyjny na nowym blobie, bez zmian źródła jako warunek 1/2. Formalne rejestry bez zmian.
