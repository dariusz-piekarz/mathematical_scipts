# AP-22 — mapa migracyjna i rozliczenie świadectw 04

Data: 2026-12-15. Gałąź ap-22-inactive-draft-2026-12-15; szkic 9056bcfa587175f75a1a0d3e67db81a580462ee6 (26 różnych etykiet, 20 jednostek formalnych, 14 środowisk proof, 2 przykłady). Wobec ap-21-stacked-migration-2026-12-14 gałąź była ahead 18, behind 0 w odczycie przed zapisaniem niniejszego raportu. ITER6 nie jest bazą bezpośredniej aktywacji.

## Mapa materiałowa i granice migracji

| Donor i przypięty blob | Zakres | Cel / operacja proponowana |
|---|---|---|
| ALG-04 f3c5fd51239a553f7180222746a529942f505b7a | definicja różniczki uniwersalnej (bez etykiety), st:kahler | AP-22 ap:def:relative-derivation, ap:def:kahler-universal, st:kahler; w ALG-04 zastąpić definicję i stwierdzenie z dowodem odsyłaczami |
| ALG-04 | sec:differentials, przykład ostrza i kryterium Jacobiego, zastosowanie do dywizora kanonicznego | zachować w ALG-04; dwa lokalne ref do st:kahler przekierować kwalifikowanym atlasref |
| ALG-12 062c3dbd9d5aa77598a51b8d9a123de907a1f272 | ga:st:jacobian-lifting | AP-22 ga:st:jacobian-lifting; zastąpić stwierdzenie i dowód w ALG-12 odsyłaczem |
| ALG-12 | ga:def:smooth-standard | zachować etykietę i geometryczną treść lokalną, definicję algebraiczną delegować do AP-22 ap:def:standard-smooth |
| ALG-12 | ga:st:smooth-base-change, ga:st:smooth-composition | zachować tezy geometryczne i etykiety; algebraiczne rachunki zastąpić zastosowaniami AP-22 ap:st:standard-smooth-base-change i ap:st:standard-smooth-composition po zachowaniu przejścia lokalnego |
| ALG-12 | ga:sec:infinitesimal-lifting, ga:thm:smooth-flat-geometric oraz geometryczne przykłady | zachować w ALG-12; nie aliasować do twierdzeń o innym zakresie |

Proponowane dokładne aliasy fizycznie migrujących etykiet (2, nieaktywne):
- ALG-04::st:kahler → AP-22::st:kahler
- ALG-12::ga:st:jacobian-lifting → AP-22::ga:st:jacobian-lifting

Nie aliasować etykiet pozostających fizycznie u donorów. W konfiguracji ALIASY_PO_SCALENIACH.json na odczytanej gałęzi brak trafień obu proponowanych kluczy. Globalny skan odwołań i rozliczenie pozostałych importerów nadal wymagane. W szczególności nie usuwać geometrycznych tez o zmianie bazy i składaniu: ich dowody zawierają przejście od standardowych algebr do morfizmów.

## Zależności szkicu — fizyczne cele 6/6

| Klucz | Blob pliku docelowego |
|---|---|
| AA-16::aa:tw:modules-free-universal | a814f9d6e56f33f7d7f580702c134fde3919cf07 |
| KAT-09::cat:ex:kahler-rep | ba29509af0b6b3ddb744922bf92aff007e098100 |
| AP-02::aa:tw:localization-universal | 8e3db6109456cea2e30f50360be24672cff09d8e |
| AA-18::aa:tw:tensor-universal | 5bf65800d31da64c174159418d994a9b58e75e5d |
| AA-18::aa:tw:tensor-right-exact | 5bf65800d31da64c174159418d994a9b58e75e5d |
| ALG-12::ga:thm:smooth-flat-geometric | 062c3dbd9d5aa77598a51b8d9a123de907a1f272 |

Sprawdzenie etykiet w źródłach na gałęzi szkicu; nie jest to produkcyjny resolver. Zależność zwrotna ALG-12→AP-22 po migracji dotyczy innych jednostek niż AP-22→ALG-12 (charakteryzacja geometryczna); graf na poziomie dokumentów może mieć cykl, graf tez wymaga osobnego rozliczenia.

## E3 i DG-01 — dowody i ograniczenia

- Nowa teoria: cztery raporty stabilizacji i sceptyczny odbiór dad1592adef93409cdf498e70ef3a0b2ef08474d; 18/18 nowych jednostek, 12/12 nowych środowisk proof, 2/2 przykłady, dodatkowy argument jednoznaczności. Ten sam blob szkicu. Jest to świadectwo zakresowe, nie automatyczny formalny odbiór DG-01/E3 całego rozdziału.
- ALG-04: rejestr M in_progress, reviewed_blob ae439f8c70f08db07b339bf94118b71202a7ca52, raport audits/algebraic_geometry/2026-12-07-ALG-00-10-registry-reconciliation.md; E2, 48/48, ten sam reviewed_blob, raport audits/algebraic_geometry/2026-12-07-ALG-04-final-technical-acceptance.md. Bieżący donor f3c5fd5... nie jest tym blobem; otwarta formalizacja wcześniejszej migracji AP-15.
- ALG-12: M in_progress, reviewed_blob 4c9b9f130002c6e953c67ecc10573cfe143dc91c, raport audits/algebraic_geometry/2026-12-04-ALG-12-reference-repair.md; E2, 8/8, ten sam reviewed_blob, raport audits/algebraic_geometry/2026-11-29-ALG-12-detail-reopen.md. Bieżący donor 062c3db... nie jest tym blobem; otwarty odbiór techniczny zmienionego zakresu AP-07.
- KAT-09: M pending, E0. Etykieta fizycznie istnieje; nie przenosić statusu AP na KAT.
- AP-22: brak aktywnego wpisu M/E i brak potwierdzonego odrębnego odbioru E3/DG-01 na całym aktualnym szkicu w odczytanych rejestrach. Nie awansować statusów na podstawie 2+1. Rozliczyć historyczne świadectwa na poziomie jednostek i ewentualne zmiany zakresu, bez powtarzania zaakceptowanych dowodów. AP-21 i wcześniejszy stos mają według raportu aktywacji otwarte bramki centralne; nie dublować CI.

Wynik: mapa materiałowa i 2 aliasy proponowane, 6/6 fizycznych celów zależności; formalne E3/DG-01 nadal otwarte. Nie zmieniano źródeł donorów, rejestrów, konfiguracji aliasów, manifestów ani ITER6. Nie wykonywano kompilacji, resolvera ani ponownego audytu matematycznego. Następnie przygotować izolowany preview donorów z zachowaniem etykiet geometrycznych, porównać świadectwa dla konkretnych jednostek oraz zidentyfikować importerów i cykl dokumentowy; dopiero potem atomowa migracja i odbiór centralny.
