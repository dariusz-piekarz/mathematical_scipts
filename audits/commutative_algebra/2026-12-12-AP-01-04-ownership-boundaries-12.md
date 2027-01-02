# AP-01–04 — granice migracji i koordynacja właścicieli, partia 12

AP-owner; kontynuacja niedokończonego zapisu partii 12. Odczyty ITER6, nie atomowa migawka całego drzewa. AGENTS 601eb2ded9c7e0ab844e288344be7981eaf09d8a, plan AP 0c82706e1f224e95b46f7da9546100990f917531, preflight 8bac7b40ddc631fbe94ab86470eacc1c21f7a70b. Ponownie pobrano standardy, plan globalny, instrukcję pilotażu, inwentaryzację 0a4bc78e7b6bb44695c7cc77bbfe466c63eafa4d i rejestry M 87a9ff54ed9a75b9f326e3fee97a17f8915e26d1, E 710e14a6cc2268ade62e34955c1e94792f014194, kanoniczny c59ec7e6ce07838a98f9dc180bd5e34a26bb1fc6.

## Przydziały
Plan AA: docs/pl/plan_algebry_abstrakcyjnej_aa43_plus.md, cac82d9afc4725a8469ea4121bddae808e875acd, w.340–344. Wyłączny przydział AA-DK01-R3S3-2026-12-08 obejmuje AA-01–26 i pozostaje aktywny do przekazania lub zakończenia. W końcowym wpisie wspólne CI PASS z 09.12, lecz brak jawnego zwolnienia przydziału na rzecz AP.
Plan ALG: docs/pl/plan_geometrii_algebraicznej.md, 564fe9f814112c62183d744938bab7d3a4e51b28, końcowe wpisy 08.12 dotyczą rewalidacji 17 aktualnych blobów i otwartego odbioru końcowego. Brak jawnego przekazania ALG-00/01/04 AP-owner. Plan AP nadal etap 0 i zakaz równoległej modyfikacji AA/ALG. Potrzebne przekazanie ograniczonej migracji AA-12/13/14/23 i ALG-00/01/04 przez użytkownika lub uzgodniony handoff. Nie zatrzymywać pozostałych prac AA/ALG. Bez zmian ich źródeł i planów.

## Bilans etykiet
Odczyt siedmiu pełnych źródeł w poprzednim kroku partii 12; wszystkie bloby zgodne z preflight/partią 10.
| Źródło | Blob | Wszystkie | Do AP | Pozostają |
|---|---|---:|---:|---:|
| AA-12 | 4f9f42bcdb3a30bd310e38232a8977f7b9a58f7e | 36 | 36 | 0 |
| AA-13 | 8745f0b833ee65bba44655ce8f905f966d85a425 | 21 | 16 | 5 |
| AA-14 | d84ca5e5115dc8455d5a306845e085b260f85e7e | 25 | 25 | 0 |
| AA-23 | c9487f8c6e9945cf403329eded4de3bfe7cf4785 | 20 | 1 | 19 |
| ALG-00 | 5da4153f9802f312fe4c2dc03408e3f5863beace | 25 | 1 | 24 |
| ALG-01 | 4ec44141b30fb14f5920038d2b1f2737068cef99 | 29 | 3 | 26 |
| ALG-04 | ae439f8c70f08db07b339bf94118b71202a7ca52 | 107 | 11 | 96 |
| Razem | |263|93|170|

Bilans etykiet, nie liczba jednostek ani dowód pełności wycięcia nieetykietowanej treści. Zachować 93 historyczne klucze w mapie aliasów do 82 celów. Nie pozostawiać drugiego fizycznego właściciela przeniesionej etykiety. Przy zachowaniu numeracji AA-12/14 rozważyć krótkie nawigacyjne rozdziały bez przeniesionych fizycznych etykiet; decyzja o postaci mastera otwarta.

## Granice
AA-12: w.9–273 (AP-01), definicja 275–283 (AP-01 przed użyciem), w.285–860 (AP-02), w.861–949 (AP-03), rozdziałowy label w.4→AP-02. W.274 nagłówek sekcji; zachować kontekst i ustawienia parskip. AA-14 pełny rozdział w.1–746, nie 750 (750 to długość szkicu AP-04). Oba mają zero pozostających etykiet; numeracja, archiwa i niejawne odwołania wymagają uzgodnienia.
AA-13: w.7–228 i 277–455 oraz label rozdziałowy w.3 do AP-03. W.229–276 zachować do AP-05: aa:tw:noether-finite-presentation i aa:prz:noether-finite-presentation-z6. W.456–528 do późniejszego AP-10: aa:def:primary-ideal, aa:lem:primary-radical-prime, aa:prz:primary-decomposition-explicit. Zachowane bloki muszą dostać kontekst i odsyłacze do nowych właścicieli (w.247 i 474). Nie usuwać pięciu etykiet, dowodów ani rachunków.
AA-23: w.158–244 twierdzenie o pierwszych w lokalizacji, dowód i nieetykietowany rachunek ilorazu do AP-02; w.246 zaczyna wniosek o nierosnącym wymiarze, który pozostaje. Zachować 19 etykiet, rysunek, pozostałe dowody i przykłady; w.257/271 i AA-24 w.310 odsyłać do porządkowej wersji odpowiedniości w AP-02.
ALG-00: w.1026–1062 definicja i twierdzenie o pierwiastniku, alias tw:pierwiastek do pełnego wniosku AP-01; w.1024 nagłówek geometryczny, w.1064 przykład podwójnego punktu pozostają. Zachować przypomnienie/odsyłacz bez drugiego dowodu.
ALG-01: w.543–629 (definicja, ACC, alternatywny dowód Hilberta) i 1110–1129 (istnienie maksymalnego) do AP-03. W.631–656 wniosek o skończonym podzbiorze pierwotnych równań zachować wraz z uzasadnieniem; w.1131 i dalej lemat o ciele i dowód Nullstellensatz pozostają. Nie wycinać sąsiednich nagłówków i kontekstu.
ALG-04: zakresy 61–164, 203–229, 269–302, 405–444, 469–519, 521–561, 1793–1848, 4703–4789 zgodnie z preflight. Zakres 4570–4618 jest źródłem adaptacji algebraicznej, NIE zakresem usunięcia: ogólny kompleks Čecha snopu i dowód d²=0 pozostają w ALG; w.4620 rozpoczyna nowe stwierdzenie. Zachować sekcję 4694–4702, wniosek geometryczny 4791–4803 i dalsze uwagi; zastąpić odwołanie w.4802 do tw:affine-cech-exact poprawnym odsyłaczem AP-02 po migracji.

## Dodatkowy odczyt nieetykietowanych jednostek ALG-04
Ponownie potwierdzono aktualny blob ALG-04 oraz AP-02 c7c0d89fe89ab6ef9c15a0fbf642da2b52b9a6d2. W odczytanych zakresach nie wolno wycinać automatycznie:
- 166–191: przykład trzech lokalizacji Z, w tym nieporównywalność Z[1/5] i Z_(5); zachować cały istniejący rachunek w ALG do rozliczenia równoważności z przykładami AP-02.
- 194–201: definicja notacji A_f i A_p; zapewnić jawny kontekst przed użyciami w zachowanej części ALG.
- 231–245: kryterium jednostek i interpretacja geometryczna; zachować interpretację, odsyłać do AP-02/04 w części algebraicznej.
- 247–267: przykład paraboli i lokalnej ewaluacji, zachować.
- 304–314: istniejący TikZ lokalizacji, zachować.
- 446–466: rachunek lokalizacji modułu ilorazowego, zachować wraz z uzasadnieniem i aktualizacją odsyłacza w.462.
- 563–586: kontrprzykład Nakayamy nad k[[t]] i k((t)); zachować pełny argument do porównania z kontrprzykładem AP-04, nie usuwać na podstawie wspólnej tezy.
- 1849–1874: punkty generyczne, nieredukowalność informacji schematowej i nilpotenty; zachować.
- 4791–4803: geometryczny wniosek i dowód, nie jest duplikatem algebraicznego kompleksu.

Nie nadano PASS kompletności nieetykietowanych jednostek: jest to celowany odczyt ochronny, nie pełne porównanie wszystkich dowodów. Nie zmieniano aktywnych źródeł, aliasów ani rejestrów. Nie uruchomiono CI/PDF/resolvera. Następnie uzgodnić przydział do migracji i dopracować od strony AP odbiór nowych/istotnie zmienionych jednostek oraz niejawne zależności, bez powtarzania odebranych R3/S3. Po przekazaniu przygotować kandydata z zachowaniem wszystkich 170 pozostałych etykiet i nieetykietowanego materiału.
