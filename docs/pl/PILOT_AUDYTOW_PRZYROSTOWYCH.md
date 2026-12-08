# Pilotaż audytów przyrostowych — instrukcja dla czatów skryptowych

Stan: przygotowanie pilotażu, nie aktywacja na ITER6. Nadrzędne AGENTS.md
§1–7 i §11. Nie modyfikować statusów historycznych tylko z powodu pilotażu.
Nie wprowadzać nowych przykładów lub zakresów bez uzgodnienia z użytkownikiem.

## 1. Minimalny tryb pilotażowy (odczyt)

Przed rozpoczęciem odczytać bieżący plan, rejestry M/E, rejestr kanoniczny
i HEAD. Wybrać jeden rzeczywiście potrzebny etap w skrypcie; nie otwierać
ponownie odebranego rozdziału wyłącznie w celu testowania narzędzi.
Przypiąć commit źródłowy, zweryfikować dostępność narzędzi i wersji
resolvera. Wymagane: Git, Node 22, Python 3.12. Jeśli czat nie ma
wykonawczego dostępu do repozytorium, korzysta z przygotowanych wyników CI
lub wykonuje udokumentowany odczyt ręczny, bez deklarowania wykonania CLI.

- audit_registry_view.py --ref SHA --chapter PATH --details: istniejące
  dowody rozdziału, nie nowy status.
- audit_unit_extract.mjs ROOT SHA PATH: inwentarz leksykalny, również
  kontekst i diagnostyki. Ustalić rzeczywiste jednostki semantyczne;
  oznaczyć rachunki i argumentację w tekście ciągłym.
- audit_unit_compare.mjs ROOT OLD NEW PATH: kandydaci do dopasowań,
  zmiany i niejednoznaczności. Nie traktować ich jako dowodu tożsamości.
- audit_unit_resolver_bridge.py --root ROOT --ref SHA --extracts FILE:
  pełny przypięty indeks aplikacji i rozpoznane cele odsyłaczy;
  wejście jest tablicą ekstraktów. Nie mylić odsyłacza z zależnością
  dowodową. Nie odtwarzać indeksu przy każdym odczycie bez potrzeby.
- audit_unit_impact.mjs ROOT REF REQUEST_JSON [EDGES_JSON|-] [BRIDGE_JSON]:
  kolejka potencjalnych wpływów. Ręcznie zweryfikować niejawne zależności,
  zwłaszcza gdy brakuje klasyfikacji lub zakresu.

## 2. Tryb dokumentowania nowych odczytów

W istniejącym raporcie (lub jego przypiętym załączniku JSON, bez nowego
rejestru statusów) zapisać mapę rozłącznych zakresów bajtów, identyfikatory
jednostek, ich rodzaje, hash, przypięty blob, klasyfikację kontekstu,
diagnostyki i zależności. Hash jednostki jest SHA256 konkatenacji
8-bajtowej długości big-endian i bajtów każdego zakresu w kolejności.
Dane odczytów: review_id, phase, clean, unit_sha256, source_blob,
dependency_blobs, report i report_blob. Jedna sesja audytu może obejmować
wiele jednostek pod tym samym review_id; każda faza musi być odrębna.
Odczyt zmienionej teorii 2+1, przykładów 1+1; bezpośredni E3 tylko na
udokumentowanym istniejącym materiale bez koniecznych poprawek.
Odbiór rachunkowy wykonać raz, potem wykorzystywać dowód na zgodnych
wejściach. Nie przenosić liczników w miejsce rzeczywistego pokrycia.

audit_coverage_gate.py --ref SHA --manifest FILE: sprawdza strukturę
mapy i dowodów, a nie treść matematyczną. SHA wskazuje przypięte źródło
z dostępnymi raportami i technicznymi wpisami CI/PDF. Manifest może być
zapisany w kolejnym commicie. Nie wymagać od historycznego rozdziału
rekonstrukcji wszystkich dawnych odczytów tylko po to, aby użyć narzędzia.

## 3. Lokalna zmiana i zachowanie dowodów

audit_evidence_preservation.py --before OLD --after NEW
--old-evidence-ref EVIDENCE_COMMIT --old-manifest TRACKED_PATH
--new-manifest FILE --reconciliation FILE.

OLD i NEW są przypiętymi rewizjami z odpowiednimi źródłami i raportami;
EVIDENCE_COMMIT zawiera pierwotny manifest i leży między nimi.
Dokument uzgodnienia zawiera before_revision, after_revision, before_blob,
after_blob, report, report_blob, changed_paths (cała różnica drzew) oraz
units: dla każdej jednostki jawne potwierdzenie identity_confirmed,
context_unchanged, dependency_scope_reviewed, unresolved_impact_addressed
i rzeczowe uzasadnienie reason. Manifesty zawierają local_dependency_ids
i dependency_blobs. Brak lub zmiana zależności blokuje ponowne użycie
dowodu. Niezmienione jednostki z pełnym uzgodnieniem mogą korzystać
z oryginalnych odczytów; zmienione potrzebują właściwego odbioru.
Narzędzie przelicza kandydatów wewnętrznie i sprawdza finalną bramkę;
nie przyjmuje gotowej listy zaakceptowanych przeniesień z zewnątrz.
Wynik nie nadaje statusów. Łańcuchy wielokrotnych przeniesień i zmiany
bajtów o zachowanym znaczeniu wymagają odrębnego uzgodnienia; nie
zmieniać historycznych blobów w raportach.

## 4. Wznowienie i publikacja

Po partii: audit_resume.py create --ref SHA --input REQUEST; przy
wznowieniu check --ref HEAD --input CHECKPOINT. Kontynuować dopiero po
uzgodnieniu zmian dotkniętego zakresu. Nie traktować braku konfliktu jako
upoważnienia do przejęcia cudzej pracy.

Do aktywacji przydziałów stosować PROJEKT_KOORDYNACJI_AUDYTOW.md.
Mechanizmy audit_coordination i audit_publication są kooperacyjne,
nie obowiązkowe serwerowo. Nie inicjalizować fikcyjnej pustej ewidencji.
Publikacja tylko bez force, na właściwym HEAD; wspólny rejestr chroniony
na poziomie wpisów. Zmiany globalnych metadanych i migracje wymagają
odrębnego uzgodnienia centralnego.

## 5. Kryterium wdrożenia

Etap P0: odbiór techniczny prototypu oraz uzgodnienie różnic ITER6.
P1: pilotaż odczytowy na jednym aktywnym zakresie właściciela, porównanie
z rzeczywistym raportem i ocena kosztu; bez zmiany procedury odbioru.
P2: jeden nowy/poprawiany rozdział z mapą semantyczną i dowodami, próba
przeniesienia odczytów; potwierdzić brak pominiętych jednostek.
P3: inwentaryzacja aktywnych przydziałów, uzgodnienie z właścicielami
i test publikacji na odrębnej gałęzi.
P4: dopiero po odbiorze P1–P3 aktualizacja instrukcji produkcyjnej
i stopniowe wdrożenie w czatach. Zachować ścieżkę istniejącej procedury
dla rozdziałów bez map jednostek.

Nie traktować sukcesu testów syntetycznych jako odbioru P1/P2.
Nie wykonywać dodatkowych pełnych audytów w celu zaliczenia pilotażu.
