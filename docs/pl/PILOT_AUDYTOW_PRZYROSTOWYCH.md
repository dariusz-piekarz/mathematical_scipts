# Pilotaż audytów przyrostowych — instrukcja dla czatów skryptowych

Stan: infrastruktura P0 i rozszerzenie szkiców P3 na ITER6; P1 odebrany wykonawczo; P2 i aktywacja przydziałów nadal otwarte. Nadrzędne AGENTS.md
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
Od 16.12.2026 obowiązuje jeden audyt naprawczy, jeden wspólny E3/DG-01 i jeden wspólny S3/R3. Walidator pilotażu musi obsłużyć tę ścieżkę obok historycznych 2+1/1+1; nie twórz sztucznych wpisów dla starszej wersji narzędzia. Do czasu potwierdzenia technicznego nowej ścieżki stosuj udokumentowany ręczny odbiór według AGENTS.md; nie przypisuj pilotażowi PASS.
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

## 6. Stopniowe wdrożenie bez przerywania prac (08.12.2026)

Infrastruktura podstawowa: 239e1b7f8bd90a93fd903b602a7faf39fc46ca67.
Rozszerzenie szkiców: 3c2dfc44a668d59253a741fc79151f23e8adaccd,
CI na gałęzi przygotowawczej 48099914152 PASS. P1: CI 48097497058,
35/35 odsyłaczy LIE-07 oraz odtwarzalny punkt wznowienia; nie jest to
odbiór matematyczny. Odbiór P2 przez właściciela nadal niepotwierdzony.
Symulowany rejestr na audit-assignment-genesis-test-2026-12-08 nigdy
nie może być scalony do ITER6.

### Właściciele — najbliższe naturalne wznowienie

Nie przerywać odbioru technicznego w toku; w audytach uznać wykonane odczyty i kontynuować tylko brakujące pokrycie. Przy
najbliższym rozpoczęciu partii odczytać AGENTS.md i ten dokument, przypiąć
HEAD, odczytać plan i rejestry oraz zapisać punkt wznowienia. Właściciel
potwierdza w swoim planie:
- identyfikator właścicielski (jawna trwała nazwa, nie domniemane ID czatu),
- dokładne ścieżki aktywne i szkice, przewidywane nowe ścieżki,
- etap, bloby, raporty i następny krok, zakresy odroczone,
- czy przydział jest wyłączny, przekazany czy zwolniony; przy konflikcie
  nie zmieniać zakresu do uzgodnienia z drugim właścicielem.

W pierwszej kolejności pilotaż LIE, następnie DA i AT (szkice i integracja).
Właściciel stosuje narzędzia odczytowe do następnej rzeczywiście potrzebnej
partii; nie powtarza zakończonych audytów w celu migracji. Jeśli nie ma
wykonawczego dostępu do Git/Node/Python, zapisuje ograniczenie i stosuje
dotychczasową procedurę. Centralny czat nie deklaruje wykonania w innych
czatach. P2 jest zaliczony dopiero po odczycie rzeczywistego raportu
właściciela i potwierdzeniu pokrycia, wpływu zmian oraz kosztu pracy.
LIE-08 został już poddany dalszym odczytom; nie wymaga ich ponowienia.
Jeśli brak mapy jednostek, wybrać kolejną potrzebną partię w LIE.

### P3: aktywacja rejestru dopiero po uzgodnieniu

Na podstawie potwierdzonych lokalnych deklaracji centralny czat
przygotowuje propozycję pełnej inicjalizacji z przypiętym HEAD i
rzeczywistymi zakresami; weryfikuje brak nakładania się ścieżek, obecność
planów i stan szkiców. Nie zastępuje nieznanego przydziału pustym.
Zachować rozdział między trwałym przydziałem treści a krótką rezerwacją
wspólnych rejestrów i katalogu. Zmiana zakresu już istniejącego przydziału
i zwolnienie szkicu po aktywacji wymagają uzgodnienia; nie wykonywać
nieatomowego release/acquire podczas równoległej pracy.

Publikować inicjalizację dopiero po potwierdzeniu wszystkich bieżących
właścicieli i braku rozbieżności HEAD, oddzielnym commitem, bez force.
Do tego czasu nie traktować nieistniejącego ledger jako blokady
dotychczasowej procedury §2 AGENTS.md. Mechanizm nie jest serwerowym
uwierzytelnieniem ani automatycznym nadawaniem statusów.

### P4: kolejność

Po odebraniu P2 i uzgodnieniu P3: LIE -> DA/AT -> pozostałe aktualnie
pracujące skrypty, następnie skrypty wznawiane później. Odbiory historyczne
zachować. Formalne bramki per jednostka stosować do zakresu posiadającego
mapę semantyczną i odpowiednie dowody; dla starszych danych utrzymać
dotychczasową ścieżkę rozdziałową. Globalne CI, PDF i audyt spójności
pozostają zgodne z AGENTS.md; nie uruchamiać ich dodatkowo tylko na
potrzeby wdrożenia.

Pozostaje otwarte: wielokrotne przenoszenie dowodów, zmiany redakcyjne
o zachowanym znaczeniu, atomowa zmiana zakresu przydziału, pełne rozliczenie
wycofywania szkiców oraz końcowa ocena użyteczności P2. Nie blokują
odczytowego użycia narzędzi, ale ograniczają automatyzację.

## 7. Łańcuchy odbiorów i wycofanie szkicu — rozszerzenie przygotowawcze

Wielokrotne zachowywanie odbiorów: python tools/audit_evidence_preservation.py
--root ROOT --chain FILE. FILE jest tablicą kroków. Każdy zawiera revision,
evidence_ref i manifest (ścieżkę JSON w evidence_ref); kroki od drugiego
zawierają dodatkowo reconciliation (ścieżkę JSON w evidence_ref).
Rewizja źródłowa musi być przodkiem odpowiadającego commitu dowodowego,
a ten przodkiem następnej rewizji źródłowej. Powtórzenie rewizji lub
pominięcie uzgodnienia blokuje odtworzenie. Narzędzie przelicza bramkę
każdego kroku na przypiętych danych, a nie wczytuje cudzej listy PASS.
Każdy pośredni krok wymaga kompletnej struktury dowodowej, w tym aktualnych
wpisów technicznych; nie wymaga sztucznego tworzenia nowych odbiorów.
Zachowane jednostki mają oryginalne odczyty, źródłową rewizję, blob i pełną
historię uzgodnień. Zmiana lub brak wcześniejszego raportu blokuje jego
dalsze przenoszenie. Nowy poprawny zestaw odczytów zastępuje użycie
łańcucha dla danej jednostki. To nadal tylko kontrola strukturalna i
deklarowanego wpływu. Równoważność po zmianie bajtów i starsze dowody
bez mapy pozostają w dotychczasowej procedurze uzgodnienia.

Wycofanie szkicu: osobny tryb tylko odczytowy
python tools/audit_draft_retirement.py --root ROOT --base SHA
--candidate SHA --request FILE. Wniosek zawiera id, actor,
expected_revision, expected_generation, draft, target, integrated_blob,
activation_revision, report, report_blob, dependency_blobs i
dependency_scope_reason oraz jawne potwierdzenia owner_confirmed,
dependencies_revalidated, historical_evidence_preserved,
active_references_reviewed, retirement_approved. Wymaga rezerwacji obu
ścieżek, zakończonej aktywacji, zgodności oryginalnej kopii z aktualnymi
źródłami, formalnego M/E/CI/PDF na aktualnym blobie i zgodności
inwentaryzacji. Kandydat ma jednego rodzica i usuwa wyłącznie szkic.
Historia Git pozostaje dostępna; raport wycofania jest przypięty przed
usunięciem. Sprawdza się pełną literalną ścieżkę w aktywnych książkach,
rozdziałach, katalogu i konfiguracji aplikacji, z wyłączeniem samego
ledger. To nie zastępuje kontroli względnych ścieżek, makr i historycznych
odwołań przez właściciela. Inne usunięcia nadal blokuje zwykły guard.
Po publikacji wycofania osobnym commitem amend zwalnia brakującą ścieżkę,
zachowując aktywny rozdział. Narzędzie nie publikuje ani nie nadaje statusów.

Powyższe rozszerzenia wymagają CI przed scaleniem. Nie uruchamiać ich
na rzeczywistych szkicach w celu testowania; fixture Git obejmuje
sztuczne dane. Nadal otwarte są dowody równoważności przy zmienionych
bajtach, pełny odbiór właścicielski P2 i produkcyjne przydziały P3.

## 8. Ograniczenie narzutu przy braku checkoutu (08.12.2026)

Pierwszy rzeczywisty przypadek LIE-09: właścicielska mapa 12 zakresów,
17271 bajtów, niezależnie zgodne 12 hashy i 4 bloby zależności. Nie jest
to manifest bramki P2. W szczególności typ theorem_proof nie należy
do KINDS bramki: wynik i dowód wymagają odrębnych jednostek i kotwic
leksykalnych. Ręczna mapa ma wartość pomocniczą, nie zmieniać jej
retrospektywnie ani nie ponawiać odebranej matematyki.

Jeżeli brak checkoutu, ale dostępny jest odczyt przypiętych plików
i wykonawczy izolowany JavaScript, użyć istniejącej funkcji scan z
audit_unit_extract.mjs w przypiętej wersji (bez uruchamiania jego CLI).
Wczytać dokładny tekst źródła, sprawdzić blob i rozmiar UTF-8 z Git,
przeliczyć indeksy znakowe na pozycje bajtowe, zachować wszystkie
segments i diagnostics, wypisać kandydatów na jednostki oraz odsyłacze.
Nie przepisywać parsera, zakresów ani hashy ręcznie. Przy braku możliwości
wykonania tej funkcji stosować zwykły raport właścicielski; nie wymagać
ręcznej pełnej mapy wyłącznie w celu wykazania adaptacji. Nie deklarować
wykonania pełnego CLI, resolvera ani bramki pokrycia na podstawie scan.

Potwierdzenie centralne na 942d7c3d24ab2cef23ce9f4eed9066554d142b04:
scan źródła LIE-09 (blob 689ff3ea47b3658773453b1d1638d2d2a0877419),
parser lexical-0.2 (blob 5c582c0b7b16ba2f94eb6df56d98e00b826c9b13)
zwrócił 15 nadrzędnych bloków, 35 rozłącznych segmentów, pełną
rekonstrukcję tekstu, 5 proof, 2 example, 30 wystąpień odsyłaczy i 0
diagnostyk. Przykład: twierdzenie i proof mają osobne granice; istnieją
także fragmenty między środowiskami (np. po proof i po rysunku).
Klasyfikacja i niejawne zależności wymagają właściciela. Nie przenoszono
odczytów i nie uruchamiano bramki. Dla szkiców scan tekstu jest pomocą
odczytową, nie ekstraktem aktywnego rozdziału w katalogu.

Przy następnym nowym lub zmienianym zakresie mierzyć oddzielnie czas
pozyskania danych i narzędzi, klasyfikacji semantycznej, audytu
matematycznego oraz uzgodnienia technicznego. Zapisywać liczbę jednostek
do ponownego odczytu i zachowanych oraz przyczynę zachowania. Nie
wykonywać drugiego pełnego audytu jako pomiaru kontrolnego. Brak
porównywalnego pomiaru oznacza brak podstaw do szacowania oszczędności.
Pełny manifest i P2 nadal wymagają kontraktu §2–3 oraz realnej walidacji.
