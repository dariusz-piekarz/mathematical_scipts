# Koordynacja prac równoległych — pilotaż przydziałów

Stan: prototyp na gałęzi przygotowawczej, nie aktywna blokada GitHub.
Zasady nadrzędne: AGENTS.md §2 i §11. Nie przejmować przydziałów
istniejących czatów. Nie inicjalizować pustej ewidencji na ITER6.

## Model

Docelowy plik catalog/work_assignments.json zawiera schema_version=1,
generation i active. Jeden wpis: id, owner (identyfikator sesji podany
jawnie), book, chapters, new_chapters, files, paths (suma tych trzech),
plan, acquired_revision. Ścieżki są dokładne; bez globów. Jeden aktywny
przydział na ścieżkę, w tym wspólny plik. Nowy rozdział musi mieć
uzgodniony zakres i ścieżkę przed rezerwacją. Katalogowy właściciel
materiału nie zmienia się automatycznie po zmianie czatu.

Tryby narzędzia:
- propose ROOT REF REQUEST_JSON: acquire, transfer lub release; wyprowadza
  proponowany stan, nie zapisuje go;
- preflight ROOT REF REQUEST_JSON: porównuje expected_revision,
  expected_generation, id, actor, changed_paths i expected_blobs z
  przypiętym drzewem. Null oznacza oczekiwanie nieistniejącej ścieżki.

Przeniesienie przydziału wymaga jawnego przekazania, punktu wznowienia
oraz uzgodnienia z właścicielem. Brak wiadomości albo upływ czasu nie
zwalnia przydziału. Identyfikator sesji nie jest uwierzytelnieniem.

## Publikacja i granice ochrony

1. Właściciel odczytuje aktualny plan, przydział i HEAD. Zmiany wspólne
   wymagają rezerwacji dokładnych plików lub osobnego krótkiego etapu
   integracyjnego. Nie rezerwować wszystkich rejestrów na cały czas
   tworzenia rozdziału.
2. Propozycję zmiany przydziału publikuje się jako osobny commit z jednym
   rodzicem równym odczytanemu HEAD. Nie łączyć z modyfikacją TeX.
3. Przed aktualizacją ref ponownie odczytać zdalny HEAD. Publikować
   wyłącznie fast-forward, bez force; przy rozbieżności odrzucić propozycję,
   ponownie odczytać przydziały i uzgodnić konflikt. W lokalnym Git
   update-ref z oczekiwanym starym SHA pozwala przetestować CAS.
4. Przed zapisem treści sprawdzić punkt wznowienia, rzeczywisty diff
   przygotowywanego commitu (włącznie z usunięciami i migracjami) oraz
   preflight. Preflight samego deklarowanego wykazu ścieżek nie dowodzi,
   że przygotowany commit zawiera tylko te zmiany. Sprawdzić HEAD
   bezpośrednio przed publikacją. Nie używać automatycznego merge
   w celu obejścia odrzuconej publikacji.
5. Przy przeniesieniu, usunięciu lub zmianie katalogowego właściciela
   rozdziału uzgodnić przydziały i plan migracji przed zapisem. Narzędzie
   nie rozpoznaje jeszcze wszystkich skutków semantycznych migracji.

To mechanizm kooperacyjny. Nie chroni przed klientem omijającym
procedurę; nie ma jeszcze obowiązkowej bramki serwerowej, sprawdzania
autentyczności właściciela. Porównanie rzeczywistego diffu przygotowano
w narzędziu audit_publication.mjs; jego odbiór wykonawczy jest otwarty.
Nie zmienia statusów audytowych.

## Warunki aktywacji

- zinwentaryzować rzeczywiste aktywne przydziały z planów i uzgodnić je
  z właścicielami, wraz ze szkicami poza katalogiem;
- odebrać testy konfliktów, test publikacji na odrębnej gałęzi oraz
  sprawdzanie rzeczywistego diffu;
- uzgodnić obsługę plików wspólnych i migracji;
- dopiero potem utworzyć rzeczywisty rejestr, z przydziałami, nie pusty,
  i włączyć mechanizm w instrukcje czatów.

## Kontrola przygotowanego commitu (08.12.2026)

Narzędzie tools/audit_publication.mjs ma dwa tryby: content i ledger.
Wywołanie: node tools/audit_publication.mjs content|ledger ROOT BASE CANDIDATE REQUEST_JSON.
Oba tryby wymagają dokładnie jednego rodzica równego BASE. Content odczytuje
surowy diff Git bez rozpoznawania przeniesień, porównuje rzeczywiste ścieżki
z deklaracją, sprawdza poprzednie bloby i przydział. Usunięcia, zmiany trybu,
pliki nieregularne i zmiany właściciela katalogowego wymagają osobnego
uzgodnienia migracji. Dodany rozdział musi mieć przydział i wpis w katalogu.
Ledger wymaga wyłącznie zmiany rejestru przydziałów i zgodności z obliczoną
propozycją. Żaden tryb nie wykonuje push ani nie nadaje uprawnienia do zapisu.
Testy obejmują dwa konkurencyjne commity i zwykły push do tymczasowego
lokalnego repozytorium bare. Odrębny test zdalnej publikacji GitHub i bramka
serwerowa pozostają otwarte. Rezerwacja nowych raportów poza rozdziałami
oraz szczegółowa kontrola zmian wspólnych rejestrów wymagają rozszerzenia
modelu przed produkcyjnym wdrożeniem.

## Szkice i aktywacja (P3, rozszerzenie pilotażowe)

Pola drafts i new_drafts zawierają odpowiednio istniejące i planowane
ścieżki TeX w drafts/pl/<book>/ lub sources/pl/<book>_candidate/.
Archiwa i pozostałe przestrzenie sources/pl nie są automatycznie
uznawane za szkice. Nie można obchodzić reguły za pomocą files.
Każda ścieżka pozostaje wyłączna, także plan. Wspólny właściciel kilku
szkiców może zarezerwować je w jednym przydziale; przydział różnych
sesji do jednego planu wymaga osobnego uzgodnienia, nie automatycznego
przekazania. Nie zakłada się żadnej tożsamości sesji z samej nazwy książki.

Aktywacja wymaga jawnego activations: [{draft,target,draft_blob}],
rezerwacji istniejącego szkicu, nieistniejącego celu w new_chapters,
planu i catalog/books.json. Bloby szkicu są przypięte podczas rezerwacji.
Kandydat commitu musi dodawać dokładną kopię szkicu w docelowej książce,
z jednoczesną rejestracją w katalogu; zmiana lub usunięcie szkicu w tym
samym commicie jest blokowane. Nadal obowiązuje kontrola wpisów rejestrów,
manifestu, mastera, etykiet, odsyłaczy oraz CI/PDF według AGENTS.md.
Bramka nie nadaje statusów i nie sprawdza poprawności matematycznej.

Wybrano aktywację przez kopię, zachowującą szkic dla rozliczenia dowodów,
a nie automatyczne usunięcie. Po odbiorze należy uzgodnić przejście
przydziału i wycofanie szkicu. Rozszerzenie już istniejącego przydziału,
zmiana nazw/porządku, migracja różniąca się bajtowo oraz wycofanie szkicu
wymagają osobnego etapu. Nie inicjalizować produkcyjnego rejestru przed
uzgodnieniem wszystkich aktywnych właścicieli. Pilotaż testowy na odrębnej
gałęzi, bez zmian DA/AT i bez aktywacji produkcyjnych.

## Atomowa zmiana zakresu (P3)

Tryb propose przyjmuje action: amend dla istniejącego id i bieżącego
actor. Wymaga expected_revision, expected_generation, reason, pełnego
scope (tablice chapters, new_chapters, files, new_reports, drafts,
new_drafts, activations), jawnego release_paths i expected_blobs dla
sumy starego i nowego zakresu (null dla ścieżki nieistniejącej).
Właściciel, książka, plan i pierwotna rewizja przydziału nie zmieniają
się. Pozostałe przydziały pozostają nienaruszone; konflikt choćby jednej
ścieżki odrzuca całą propozycję. Rejestr zwiększa generation o jeden,
zapisuje uzasadnienie oraz dodane i zwolnione ścieżki. Publikacja
wyłącznie jednym commitem ledger-only i fast-forward, po kontroli
audit_publication.mjs ledger na rzeczywistym diffie. Nie wykonywać
release/acquire jako dwóch osobnych publikacji.

Po aktywacji identycznego bloba szkicu można przeklasyfikować target
z new_chapters do chapters, usunąć parę activations, zachować szkic
i rozdział oraz zwolnić wspólne pliki. Warunek: oba bloby zgodne
z przypiętym blobem aktywacji, cel wpisany do właściwej książki.
Niezakończonej aktywacji nie można usunąć tym trybem. Samo
przeklasyfikowanie nie jest potwierdzeniem formalnego odbioru.
Wycofanie szkicu, anulowanie nieukończonej aktywacji i migracja
zmieniająca bajty wymagają osobnego uzgodnienia.

Istniejące nowe ścieżki po utworzeniu należy odpowiednio
przeklasyfikować (new_drafts -> drafts, new_chapters -> chapters,
new_reports -> files); pełny zakres walidowany ponownie. Nie
zwalniać żadnej ścieżki bez jawnej deklaracji i uzgodnienia planu.
W przypadku nieznanych właścicieli nadal obowiązuje §2 AGENTS.md,
bez inicjalizacji rejestru na podstawie domysłów.
