# HA-01–25 — końcowy odbiór spójności i techniczny (27.12.2026)

25/25 DK-01 (R3/S3), E3 i DG-01 w udokumentowanym zakresie właściciela HA-E3-S3, z zachowaniem historycznych dowodów i jednorazową rewalidacją rzeczywistych delt. Wszystkie 25 źródeł i bezpośrednio sprawdzone zależności zgodne z odbiorem. Globalna spójność skryptu, odsyłacze oraz końcowy skład PASS. Nie powtarzano stabilizacji ani pełnych audytów merytorycznych bez delty.

Źródła i resolver: `cde98144093ddb54ad8a4f6979260db4a68286b2`. Dokładny commit uruchomienia końcowej kompilacji: `6d2d972aadd1b06d8b5df68a1545842ee1683539` (znacznik z tym samym wejściem HA).
Przed zapisem ponownie porównano całe drzewa Git. Na bazie `817c6305ffa372c50745179d5a498754a44b1d36` nie zmieniły się źródła HA, FA, DT ani wejścia ich kompilacji; zmieniły się inne zakresy, w tym katalog, GMET, AMM, PDE. Wymienione niżej delty PDE zrewalidowano zakresowo. Dowód globalnego indeksu jest przypięty do wcześniejszego kandydata, nie deklaruje ponownego odbioru nowych rozdziałów innych skryptów. Uzgodniono aktualne M/E/kanoniczny przez podmianę wyłącznie obiektu harmonic_analysis w kompletnych najnowszych rejestrach; reszta zachowana.

## Weryfikacja

| Bramka | Dowód | Wynik |
|---|---|---|
| Pierwsza końcowa kompilacja | 52113885461 | FAIL logu: 5 overfull (HA-06, 09, 11, 18, 20); naprawione |
| Ponowna kompilacja HA z zależnościami FA/DT | [52114647202](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/52114647202) | PASS: oba zadania i końcowa bramka |
| Kanoniczny indeks/resolver | [52114621625](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/52114621625) | PASS: 1243 dokumenty, 26853 etykiety, 0 nierozwiązanych i niejednoznacznych odsyłaczy, 0 błędnych odsyłaczy lekturowych |
| Integracja DT/HA | [52114621639](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/52114621639) | PASS; 26 DT, 25 HA, 994 etykiety; 74/74 kwalifikowanych odsyłaczy HA, 36 importów DT |
| Notacja | [52114621628](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/52114621628) | PASS |
| Mapa / numeracja / terminologia / grading / struktura | 52114621586, 52114621574, 52114621610, 52114621613, 52114621715 | PASS |

PDF: artefakt [17978331734](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/52114647202/artifacts/17978331734), zweryfikowany ZIP SHA-256 `a9781a8f9e5a8573a235559e63482423a1f5f96d41fbe576657be99c60ed143d`. Plik harmonic_analysis.pdf: 325 stron A4, 172 pozycje zakładek; przegląd wizualny 17 plansz obejmujących wszystkie strony, osobno pełne widoki stron 37, 64, 81, 162 i 192. Brak stron pustych oraz bloków tekstu wychodzących poza stronę; log bez overfull, brak nierozwiązanych referencji, brak brakujących znaków. Nie jest to ponowna niezależna recenzja matematyczna ani pełny test aplikacji/przeglądarki.

## Bloby źródeł

| HA | Blob | Strony PDF według spisu treści |
|---|---|---|
| 01 | `f727e1290b566f163c396cf4de6e06e9d01a5518` | 6–10 |
| 02 | `f372c47f2047e4ba3e35d551a7b366974c0bee46` | 11–16 |
| 03 | `fd2de268aee143ba1b40c85a2b55d0b57807f1f1` | 17–22 |
| 04 | `6af46725ec760ded7351cdf13ba1fdcaca042f7e` | 23–27 |
| 05 | `457e6e53f258b3d0de3046c5bcf6774124b1d996` | 28–30 |
| 06 | `bbf5a459047018d16ed422a1d871984ce2bd197a` | 31–49 |
| 07 | `91ac4749a5e25748036edce514e1a80da600723c` | 50–54 |
| 08 | `c15b98bce21563b46553f8caef497ae70c9bdb72` | 55–61 |
| 09 | `fff780993558613dce769d7f9b29185aacebe4da` | 62–72 |
| 10 | `adfc78b82128a96fab9e86c164c109b4324c2987` | 73–76 |
| 11 | `86b3c0a29b8787dbb01a3c7b1964701d1861b348` | 77–87 |
| 12 | `2e3675736b0a43a09ead1e5bf03098790b8253ab` | 88–102 |
| 13 | `6b3c61a039fdd81240e01c719cafa24116d52636` | 103–117 |
| 14 | `c4787f9c397af0cd9f2f20dafcdfaa407f9c7511` | 118–126 |
| 15 | `e743c3b99990260f63346b976306ac006d47ba3e` | 127–137 |
| 16 | `31d4a936558edbb234a4fe5baa65860776dd95ad` | 138–149 |
| 17 | `138b9943beb0a985a8588dd521d829d4efc806db` | 150–154 |
| 18 | `be5b1986407d7dbaf7aa46ee32d317c8bb385059` | 155–170 |
| 19 | `4e3628a9627a81a0fb48a0ad02ebb8e64722849f` | 171–184 |
| 20 | `c59eff6d647a345ea9bc634ddd694dd928c3b592` | 185–201 |
| 21 | `77eeb272579a7c18d59e7a44e08909e27f395a5d` | 202–211 |
| 22 | `e24e00680aff4de6a5412b58b3d9a02afbeb3479` | 212–230 |
| 23 | `8b5d5e8a86b1d8bafaec3a62f35ce49258bfc080` | 231–251 |
| 24 | `a5a13b4f91cfb1cc433654a42da0df042e6e647a` | 252–283 |
| 25 | `bfe8ef7f9b149f698770a18146f8c004ea652919` | 284–325 |

## Późniejsze delty bezpośrednich zależności

Sześć blobów PDE zmienionych po odbiorze. Porównano konkretne jednostki i miejsca użycia w HA; zachowano statusy bez ponowienia E3/DG-01.

| Zależność | Stary → nowy blob | Kontrola |
|---|---|---|
| PDE-03 | `2312e3e42efd784285c58712f17341ed886f5893` → `888b0d1869bb7a8224246e7cb703c3467818d584` | HA-15: thm:pde3-mean dokładnie bez zmian; realna i urojona część harmoniczna. |
| PDE-06 | `ed1b662b3f324d0efca35e7a77e9729217b125f1` → `a0de2b2563d08994bdcf9a0b1a42cbde6137aef3` | HA-01: thm:pde6-fejer zmiana jedynie tytułu, treść bez zmian. |
| PDE-07 | `dfd8c662d38147ae1a02d655aafdb2d69e24dc22` → `d52137a6e5a33c2869c12736d98c152abbe30ae9` | HA-11: thm:pde7-laplace dokładnie bez zmian, znak -Δ i stałe zachowane. |
| PDE-08 | `f6133ce4bd38f75938f0ca00e32c91382d0fc29c` → `4deea8b64c90a25428c56eb2e63ad1153f4d42c0` | HA-11/18: thm:pde8-multiplier, thm:pde8-Hs, thm:pde8-uncertainty identyczne; rozróżnienie normalizacji i dodane odesłanie do HA-18 nie zmieniają wyprowadzenia jądra przez HA. |
| PDE-09 | `30091fad12a19e8bc03c3067f84f30c847e43dfe` → `0fb2754a2a64fb4d228723b5bdc815123e985af9` | HA-13/15/16: def:pde9-Wkp dopisany argument miary, bez zmiany definicji/normy; lem:pde9-compact-product identyczny. |
| PDE-10 | `7c5a6eddab393a55f8266559908736708c6d63b5` → `94e2a05753f97a2f6d78ffa770c3fb9256e25b73` | HA-17: thm:pde10-Sobp dokładnie bez zmian; nowe wyniki o śladach nie wpływają na oszacowanie HLS. |

## Uzgodnienie rejestrów i ograniczenia

M: verified i aktualny odbiór techniczny 25/25; wcześniejsze formalne akceptacje zachowane w historii. E: E3 25/25 z końcowym technical_status, candidate_blob i wcześniejszym reviewed_blob potrzebnym do związania historycznych clean_audit_evidence. Nie przepisano historycznych clean_audit_evidence. 26 jawnych rozbieżności historycznych zależności E powiązano z aktualnymi wejściami. Dla HA-01 → HA-03 porównano fragment ex:dt-parseval-zeta: współczynniki, jednostajna zbieżność i identyfikacja z twierdzenia Fejéra są bez zmian; dodano jawne L² i ciągłość. HA-25: historyczna ścieżka ME-23 przeniesiona do GRTOP-07; potwierdzona w HA-25-DK01-partia-01-2026-12-26.md, oba przykłady w partiach 1 i 5.

Sprawdzono rzeczywisty selektor scripts/example_audit_queue.mjs z aktualnymi blobami HA w izolowanym zakresie HA: 23/25 closed, 0 w kolejce technicznej, 2 rozbieżności mechanizmu historycznych dowodów: HA-13 (odczyt sceptyczny zawiera dodatkową zależność HA-11 względem dwóch stabilizacji, co selektor odrzuca z powodu wymogu dokładnej równości map), HA-25 (historyczna ścieżka ME-23 nie istnieje w katalogu, mimo dokumentowanej migracji do GRTOP-07). Nie zmieniano tych dowodów i nie nadawano fikcyjnych czystych odczytów. Status merytoryczny i odbiór techniczny są udokumentowane; centralny właściciel selektora powinien umożliwić bezpieczne uznanie tych dwóch historycznych przypadków, nie otwierać E3 ponownie. Nie jest to brak dowodu matematycznego ani błąd kompilacji.

O/CI/PDF 25/25 PASS w sprawdzonym zakresie, J automatyczna kontrola notacji i terminologii (nie pełna redakcja), S historyczna stabilizacja plus DK-01. R pozostawiono bez awansu; nie wykonywano testu czasu działania interaktywnych ilustracji. Podział właścicielski HA-09/GMT-02: HA pozostaje kanonicznym właścicielem twierdzenia o silnym typie operatora maksymalnego; ewentualne skrócenie powtórzonego dowodu w GMT należy do właściciela GMT. Wystąpienia „tożsamość” pozostawiono bez masowej zmiany 23 rozdziałów (osobna normalizacja redakcyjna, nie defekt matematyczny wymagający ponownego E3).

Właściciel HA-E3-S3 zwalnia zakres merytoryczny; nie ponawia odebranych zakresów. Dalszy techniczny krok w HA: uzgodnienie dwóch przypadków historycznej ewidencji E z centralnym selektorem (HA-13, HA-25), bez zmiany matematyki.

## Domknięcie selektora E3 — kontrola centralna (27.12.2026)

Baza weryfikacji: `63b64382da72dacfb843e590fb73208c1302dc08`. Naprawiono dwa przypadki już odebranego materiału, bez zmian źródeł HA, dowodów historycznych, M/E, konfiguracji aktywnej kampanii ani bramek CI/PDF.

- HA-13: późniejszy historyczny odczyt sceptyczny sprawdza dodatkowo HA-11. Akceptacja rozszerzenia wymaga zachowania wszystkich wcześniejszych par ścieżka–blob, potwierdzonego aktualnego E3, jawnej rewalidacji każdej dodatkowej zależności na blobie zależnego rozdziału i zgodności z aktualną mapą. Zmiana w stabilizacjach, usunięcie zależności lub rozbieżność jej hash pozostają blokujące. Bez nadania brakujących odczytów.
- HA-25: dawna ścieżka ME-23 została wycofana, GRTOP-07 jest w katalogu i ma aktualny blob wpisany w mapie. Wymagamy jednoznacznej deklaracji `dependency_migrations`, obu zgodnych blobów, wycofanego poprzedniego celu, obecnego nowego celu, raportu i zakresu; nie uznajemy migracji przy istniejącej starej ścieżce z innym blobem. Źródłowe dowody: HA-25-DK01-partia-01 i partia-05 (2/2 przykładów) oraz raport odbioru końcowego. Nie przepisano historycznych map.

Testy lokalne `node --test tests/example_audit_queue.test.mjs`: **38/38 PASS** (16 dotychczasowych + 22 nowe, w tym przypadki odrzucenia). Porównanie funkcji planQueue na kompletnym katalogu, rejestrze E i aktualnych blobach Git: 1247 aktywnych ścieżek przy analitycznie nieograniczonym wyborze; przed 605 closed, 631 material, 11 technical, po 607 closed, 629 material, 11 technical. Pełne wiersze wszystkich 1245 pozostałych rozdziałów identyczne; różnica dokładnie HA-13 i HA-25. Wyizolowany HA: **25/25 closed**, 0 material, 0 technical, 0 blocked. Nie zmieniano domyślnej kampanii produkcyjnej.

Brak osobnego workflow GitHub dla selektora; wykonano celowane testy przed integracją oraz pełne porównanie kolejki na przypiętej migawce Git (lokalna, odczytowa kontrola). Nie uruchamiano ponownie CI/PDF, resolvera ani E3/DG-01 na niezmienionych wejściach merytorycznych. Tym samym dwa blokery ewidencyjne HA zamknięte. Nie pozostaje dalsza kolejka HA w zakresie audytów E3/DG-01/DK-01 i odbioru technicznego rozliczonego w tym raporcie.
