# ALG — zależności niejawne i zgodność migawek, partia 01 (07.12.2026)

Migawka fcf7e31826a80c974fca5e3afb4c46f983e3b866. Kontynuacja pięciu raportów global-consistency-01–05. Bez ponawiania E3 i DG-01.

## Zgodność rejestrów i tomów

- Wszystkie 25 aktywnych źródeł ALG występuje dokładnie w odpowiadających im tomach: I 00–10, II 11–21, III 22–24; odczytano trzy entrypointy.
- catalog/global_detail_audit.json: 25/25 verified, reviewed_blob zgodny z drzewem. catalog/example_detail_audit.json: 25/25 E3, reviewed_blob zgodny. Razem 50/50.
- Dodatkowe mapy dependency_blobs w clean_audit_evidence: DG-01: 0 rozbieżnych zapisów w istniejących mapach (nie oznacza kompletności map). E3: 30 historycznych wystąpień różnicy, 13 różnych czwórek (odbiorca, ścieżka, dawny blob, aktualny blob), dotyczących 6 rozdziałów. Nie są to automatycznie błędy matematyczne ani powód do resetu E3. Nie przepisywać dawnych migawek.

| Odbiorca | Zmienione zależności historyczne |
|---|---|
| ALG-13 | ALG-04, ALG-12, AA-13, AA-18 |
| ALG-14 | ALG-04, ALG-05, AA-13, TOP-23 |
| ALG-15 | ALG-04 |
| ALG-20 | AA-17, LIE-02 |
| ALG-21 | AA-17 |
| ALG-22 | ALG-04 |

Pobrano dawne i aktualne bloby dla wszystkich 13 par odbiorca–zależność. Porównano 31 par odbiorca–etykieta wprost cytowanych przez odbiorców: wszystkie etykiety zachowane. Dla 26 porównanie rozpoznanych bloków deklaracji dało identyczną treść; dla pozostałych 5 wykonano celowany odczyt: sec:wiazki (doprecyzowanie zgodności ograniczeń i morfizmów), sec:differentials (warunek d(c1_A)=0, jawna k-liniowość), aa:ch:module-tensor-product (identyczny nagłówek i odczytany wstęp; cytowane konkretne wyniki o iloczynie tensorowym niezmienione), lem:nakayama (tylko tytuł, hipotezy i teza identyczne), def:sheaf-cohom-v12 (zachowane formuły i kategoria, rozwinięcie uzasadnienia lewostronnej dokładności, rezolucji i niezależności). TOP-23 jest w ALG-14 porównaniem wersji topologicznej, nie przesłanką. Nie stwierdzono zmiany cytowanych hipotez/tez w odczytanym zakresie. Nie sprawdzono jeszcze wszystkich zmian w dowodach źródeł i niejawnych zastosowań; nie nadawać globalnego PASS na podstawie samych deklaracji.

## Krytyczna zależność między tomem I i II

Odczytano siedem atlasref ALG-04→ALG-14 oraz siedem ALG-14→ALG-04 na aktualnych źródłach. ALG-04, tw:affine-cech-exact (linia 4693) dotyczy dokładności kompleksu lokalizacji i jest oddzielony od twierdzenia o acykliczności. ALG-14, ga:thm:affine-cohomology-vanishing (linia 939; zastosowanie algebraicznego kompleksu w linii 1047) korzysta z tego wyniku. Nie wolno odwrotnie uzasadniać dokładności kompleksu lokalizacji znikaniem kohomologii. ALG-14 wykorzystuje też wcześniejsze konstrukcje źdźbła, różniczek i lokalizacji; odniesienia do rachunku na P1 i jawnego parowania są porównawcze.

ALG-04, tw:curve-coh (linia 2978) korzysta z znikania afinicznego, porównania Čecha i skończoności Serre'a (linia 3002). tw:rr-euler (linia 3066) korzysta m.in. z acykliczności snopów wiotkich (linia 3083). tw:serre-curve (linia 3151) jest zastosowaniem ogólnej dualności Serre'a, jawnie oznaczonej jako wynik cytowany w ALG-14 (linia 4415). Brak cyklu w tym rozliczonym łańcuchu, ale tom I nie jest samodzielny dowodowo w tym zakresie: rzeczywiście przyjmuje wyniki tomu II. Jest to jawnie zaznaczone w ALG-04 (linie 2936–2937,4540,4800). Do kolejki decyzji integracyjnych: przed odbiorem tomu I wyodrębnić listę przyjmowanych twierdzeń pomocniczych i sprecyzować zakres jego samodzielności; nie kopiować automatycznie pełnej teorii snopów z tomu II. Jeśli wymagana pełna samodzielność dowodowa, potrzebny odrębny lokalny materiał dla krzywych, nie kosmetyczna zmiana odsyłaczy.

## Stan

Kontrola zgodności bieżących blobów 25/25 w obu rejestrach. 13/13 historycznych par zależności zbadanych na poziomie cytowanych deklaracji; pełniejsze rozliczenie zmian w ich dowodach i przesłanek niejawnych pozostaje otwarte. Krytyczny łańcuch ALG-04/14 rozliczony w powyższym zakresie. Nie zmieniano TeX ani rejestrów merytorycznych. Następnie kontrola niejawnych zależności ALG-06–10 (przecięcia, klasy Cherna, GAGA, Lefschetz) i ALG-11–16 (równoważność afiniczna, właściwość, acykliczność, generowanie Serre'a i obfitość), następnie wyższe rozdziały. Zachować kolejkę z global-consistency-01–05. Końcowy resolver, CI/PDF i rewalidacja poprawek otwarte.
