# AM2-S — etap 3: końcowy przegląd spójności (13.12.2026)

Właściciel AM2-S-2026-12-13. Migawka źródłowa ITER6: `b0fa084b89bc8ac6ce253d1a2506376da3c15915`. AGENTS.md `763afaeca98643e8f8aed77158cfb218cd010b2c`, §7 i §11. Kontynuacja raportów `2026-12-13-AM2-global-consistency-preflight.md` oraz `2026-12-13-AM2-global-consistency-dependencies.md`; zachować ich zakres i dowody. Nie ponawiano E3, DG-01 ani dowodów, nie zmieniano źródeł TeX.

## 1. Odbiór istniejących źródeł i rejestrów

Odczyt wszystkich 40 rozdziałów w czterech partiach: 40/40 blobów zgodnych z reviewed_blob S, 860 wystąpień etykiet w skanie tekstowym po wyłączeniu komentarzy i listingów; brak powtórzeń etykiet wewnątrz pliku. To kontrola pomocnicza, nie zamiennik resolvera. Z pełnego, nieobciętego drzewa Git (8369 wpisów) i czterech rejestrów zweryfikowano 40 unikatowych ścieżek w identycznej kolejności w books.json, audit_registry.json, global_detail_audit.json, example_detail_audit.json. M verified, E E3, R/CI/PDF pass: wszystkie 40/40 na rzeczywistych blobach; S in_progress 40/40 przed formalizacją. Ścieżki dowodów R/CI/PDF/S istnieją w drzewie. Zero rozbieżności w tej kontroli strukturalnej. Bloby wejściowe: books `3cb17c429c8be71e8243ceb51f8b7a9ec79a1362`, rejestr S `04bf5de8859fc18092d40174b759b98039edba16`, M `5949c7311edc162dcbf452ea4152b786069d9c87`, E `9b2bff28c9a7e714f2647e72d11735fe6da8e9d1`, dokument książki `da351714d6497245d3fa47931dd1e325fc7fc525`. Walidacja odczytowa w złączu, nie uruchomienie lokalnego skryptu audit_registry_view.py.

## 2. Właściciele i granice zakresów

| Zakres AM2 | Uzgodnienie właściciela |
|---|---|
| 01–07 | AM2: podstawy norm, szeregów i algebr Banacha potrzebne do kursu; FA: ogólna teoria przestrzeni i operatorów. AM2-07: własny dowód szeregu Neumanna, RTPC-18: zastosowanie do różniczkowania odwrotności. Wspólne dawne nazwy etykiet nie oznaczają tożsamości właścicieli; rozstrzyga kwalifikowany cel. |
| 08–13 | AM1-18: klasyczne twierdzenie aproksymacyjne Weierstrassa (6/6 aliasów, bez ponownej kopii w AM2-12); AM2-12: Stone–Weierstrass. AM1-30: granica jednostajna całek Riemanna; AM2-10 odsyła do dowodu. AM2: ciągi i szeregi funkcyjne oraz analiza wielowymiarowa. |
| 14–22 | AM2: podstawowy rachunek różniczkowy, normy i oszacowania w zakresie kursu; RTPC-17/18/19: rozwinięcie ogólnego rachunku i całek wektorowych. RTPC-18 zawiera pełne dowody twierdzeń o funkcji odwrotnej i uwikłanej; odsyłacze AM2 nie są samodzielnymi źródłami do zastąpienia tych dowodów. Zachować obecne dowody i uzgodnić ewentualne przejęcia na poziomie jednostki, bez kopiowania odsyłacza zwrotnego do tej samej tezy. AL-08/10/11: algebraiczna wieloliniowość i formy naprzemienne. |
| 23–27 | AM2: rząd, podrozmaitości euklidesowe, ekstrema; DG: rozwinięcie teorii rozmaitości, FSG: ogólny rachunek na rozmaitościach Banacha. |
| 28–37 | AM2: rachunek całkowy w przestrzeni euklidesowej i zastosowania, ME: ogólna teoria miary i całki, GMT: teoria miar geometrycznych; RTPC-03: bezwzględna ciągłość. AM1: jednowymiarowe wyniki źródłowe. |
| 38–40 | AM2: formy i twierdzenia całkowe w zakresie kursu; DG-10/AT-09/TOP-09: wersje ogólne, do których prowadzą odsyłacze porównawcze; TOP-04: grupa podstawowa. |

Zakres przyszłego przejęcia odebranych fragmentów przez RTPC zgodny z `audits/extended_differentiation_integration/2026-12-13-RTPC-AM2-reuse-and-banach-scope.md` (blob `aba70573f94b47bb7e2960e78f30578815e2a1a7`). Nie przeprowadzano migracji w tym etapie. Uzasadnione rozwinięcia dydaktyczne i wersje szczególne zachowano, bez nowych kopii.

## 3. Zależności logiczne i odsyłacze w przód

Przegląd odsyłaczy 40 źródeł i celowany odczyt potencjalnych krawędzi wstecznych, wraz z istniejącymi odbiorami jednostek i uzgodnieniem 81 historycznych zależności z etapu 2. Rozróżnienie krawędzi logicznych (D: dowód/definicja) i tematycznych (T) na konkretnych użyciach:

- 02→03: T, zapowiedź zbieżności bezwarunkowej; 07→15: T, zapowiedź rachunku Frécheta. Odsyłacz do RTPC-18 przy szeregu Neumanna nie zastępuje niezależnego dowodu AM2-07.
- 12→18: T, zapowiedź Taylora; 12→24: zastosowanie analityczności w przykładzie, bez wykrytej zależności zwrotnej wyniku AM2-24 od tego przykładu.
- 15→17 (w. 51–52): T, uzupełniające izometrie iterowanych operatorów; 17→15/16: D, reguła łańcuchowa i wzór przyrostu. Definicja pochodnej nie jest uzasadniana wynikiem z AM2-17.
- 23→25: T, zapowiedź podrozmaitości; 24→29/34: T, autor jawnie wskazuje niezależność dowodu od późniejszych wyników; 26→40: porównanie z narożami; 27→38: zapowiedź orientacji sfery.
- 29→37: zapowiedź całki powierzchniowej; 30→31: porównanie formuły radialnej, w AM2-31 niezależne wyprowadzenie; 31→34: przyszłe zastosowanie już ustalonych faktów metrycznych.
- 32→34: D w zakresie konwencji normalizacji miary Hausdorffa (definicja w AM2-34, w. 41, niezależna od AM2-32); 32→40: T, zapowiedź transportu Reynoldsa; 40→32: D, rachunek transportu z parametrem. 34→35/36 i 35→36/39: T, zapowiedzi zastosowań.
- 39/40→DG-10/AT-09/TOP-09: porównania ogólnych twierdzeń po samodzielnych dowodach; TOP-04: użycie definicyjne bez wykrytej zależności zwrotnej (etap 2).
- AM2-01 i AM2-13: kierunek kryterium domkniętości wymagający wyboru przeliczalnego korzysta z jawnie wskazanego AM1-07::ma1:lem:closed-sequential, którego sformułowanie i dowód (w. 166–171) wyraźnie przyjmują ten aksjomat. W AM2-13 wybór punktów z nieograniczonego zbioru ma tę samą podstawę. Odczyt w klasycznym zakresie z wyborem, nie twierdzenie o dowodliwości w ZF; zależność aksjomatyczna odnotowana, bez redakcyjnej zmiany odebranych źródeł. Kierunek domknięty ⇒ granice ciągów należą do zbioru nie wymaga tego wyboru.

Nie stwierdzono cyklu logicznego w zbadanych potencjalnych cyklach, ani nowego problemu wymagającego otwierania odebranych jednostek. Jest to zakresowy przegląd jawnych odsyłaczy i konkretnych użyć z dowodami poprzednich odbiorów, nie automatyczny pełny graf wszystkich niejawnych zależności matematycznych ani formalny dowód acykliczności. Nie utożsamiać grafu odsyłaczy Atlasu z grafem dowodów.

## 4. RTPC-01: zmienione wejście techniczne

RTPC-01: poprzedni blob `85d5be6f93299a949cf7638591e333d567778f3d`, obecny `16e4c983e4f6ecf1f1ce92730d8e907e961d178e`. Zmiany 323→416 wierszy: doprecyzowanie pochodnych uogólnionych, wprowadzenie gęstości przed użyciem, notacja i odsyłacz ME-04. Sekwencja rozdziału, sekcji, środowisk numerowanych i etykiet zachowana w porównaniu tekstowym. Ostatni commit zmiany źródła: `9ae0b67089a83259b5c22765cbe69287c89229d3`.

AM2 importuje cztery etykiety liczbowe:
- RTPC-19: ma2:cor:termwise-integral, ma2:ex:termwise-geometric-integral, ma2:thm:uniform-derivative — blob `51341770d4d6620f1c60dfcf1fdd1163994032d6`;
- RTPC-20: ma2:thm:primitive-newton-leibniz — blob `113c50c03cff10db80f24123eebf3f57eb54d03a`.

Obydwa docelowe źródła niezmienione względem kandydata ef68d062. RTPC-01 nie jest właścicielem żadnej z czterech etykiet. Ponieważ pełna kompilacja RTPC generuje aux, sama zgodność tez i numeracji nie wystarcza do technicznego odbioru; nowy przebieg potwierdzono rzeczywiście, bez ponownego zlecania.

## 5. Bramki po RTPC-01

Wszystkie poniższe przebiegi push na `9ae0b67089a83259b5c22765cbe69287c89229d3`; od tego commitu do przypiętej migawki 7 commitów, zmiany wyłącznie w czterech raportach, planie AM2 i rejestrze audytu; brak zmian źródeł i wejść wykonawczych tych bramek.

| Bramka | Dowód |
|---|---|
| AM2, aux RTPC, PDF, TikZ | [49106331226](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49106331226) PASS, job 151058806481: bootstrap FA/ME/AM1, RTPC, pełna kompilacja AM2, końcowy warunek logu PASS. Log: 488 stron, 40 rozdziałów, 82/82 figur, failures=[]. Artefakt 16673189971. Ostrzeżenia pierwszego przebiegu nie są błędami końcowego logu. |
| Produkcyjny resolver / indeks | [49106331210](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49106331210) PASS, job 151055687613: unresolved_occurrences=0, ambiguous_colliding_reference_occurrences=0; indeks, makra i audyt pokrycia wykonane. Końcowe wymuszenia pełnego pokrycia DG i terminologii w tym zadaniu mają status skipped; nie są dowodem pełnego odbioru aplikacji. |
| Zachowane regresje migracji całkowej i rozszerzeń AM1 | [49106331268](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49106331268) PASS, oba kroki job 151055688099 PASS. |
| Notacja / terminologia | [49106331253](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49106331253) PASS; [49106331191](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49106331191) PASS. |

Wcześniejszy pełny wizualny odbiór AM2: 488 stron (raport 2026-12-13-AM2-local-technical-acceptance.md), 44/44 interaktywne ilustracje (2026-12-13-AM2-interactive-final-acceptance.md), 1377/1377 napraw R3/S3. Nie przypisuje się nowemu artefaktowi niezależnie nieprzeprowadzonej kontroli wizualnej ani równości bajtowej z poprzednim PDF; brak zmiany AM2 i jego matematycznych zależności, nowe aux i końcowy skład zweryfikowane przez bramkę kompilacji. Zachować historyczne dowody M/E/CI/PDF/R, nowe przebiegi są dodatkowym dowodem S. Pełny odbiór aplikacji i fizycznego GPU nie wynika z tych bramek.

## 6. Rozliczenie

W zakresie końcowego audytu S, na podstawie etapów 1–3, uzgodnionych lokalnych odbiorów, celowanego przeglądu właścicieli i potencjalnych cykli oraz rzeczywistych regresji po RTPC-01: rekomendacja S PASS 40/40 na niezmienionych blobach AM2. Nie awansować innych kryteriów, nie ponawiać odebranej matematyki. Zapis w kanonicznym rejestrze i odczyt zwrotny stanowią osobny krok formalizacji. Siedem zewnętrznych rozbieżności inwentaryzacji z etapu 2 nadal do koordynatora; rzeczywiste bloby uzgodniono, nie zmieniać cudzych rekordów. Żadne źródło matematyczne, alias ani inny skrypt nie jest zmieniany przez ten odbiór.
