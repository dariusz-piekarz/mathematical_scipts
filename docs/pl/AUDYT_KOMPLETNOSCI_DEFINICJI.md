# DK-01 — globalna kampania kompletności definicji i sformułowań

Decyzja użytkownika 08.12.2026 po wykryciu niejawnego rozszerzenia ciała w DA-13. Obowiązuje wszystkie skrypty i szkice. Jest bramką merytoryczną DG-01, nie zastępuje dowodów i nie stanowi mechanicznego powtórzenia E3.

## R3 i S3 — obowiązkowe kryteria odbioru (08.12.2026)

**R3 (matematyczny):** kompletność wszystkich hipotez potrzebnych do sensowności i prawdziwości, warunków definiujących, konkluzji, istnienia, dobrego określenia i wymaganej jednoznaczności konstrukcji oraz istotnych przypadków brzegowych. Sprawdź również, czy założenia naprawdę wystarczają do wniosku; brakująca hipoteza nie jest tylko usterką stylistyczną.

**S3 (redakcyjno-semantyczny):** jednoznaczne typy, przynależność i relacje obiektów, struktury macierzyste, parametry, kwantyfikatory i ich kolejność, zakresy indeksów, dziedziny, przeciwdziedziny, reguły działania, notacja oraz zakres i zmiany kontekstu lokalnego. Każda zmienna musi być związana lub jawnie ustalona. Dopuszczalne jest dziedziczenie jawnego, jednoznacznego kontekstu; nie wolno odtwarzać go z późniejszego dowodu lub intuicji specjalisty.

### Kompletność kontekstowa S3 (15.12.2026)

- Oznaczenia zwyczajowe i jednoznaczne w danej dziedzinie nie wymagają osobnego definiowania. Oznaczenia charakterystyczne dla skryptu, np. dysku lub okręgu jednostkowego, wystarczy ustalić raz przed pierwszym użyciem, jeżeli zachowują jednoznaczne znaczenie.
- Dane, struktury i symbole wspólne rozdziału lub sekcji można ustalić na początku odpowiedniego zakresu. Nie powtarzaj ich mechanicznie w każdej definicji, tezie i dowodzie.
- Każdy nowy lokalny symbol, zmiana znaczenia lub zakresu, nieoczywista mapa, parametr i indeks wymagają jawnego wprowadzenia przed użyciem, z typem, zakresem i kwantyfikacją odpowiednimi do treści. Nie zakładaj np. że homomorfizm strukturalny jest inkluzją bez takiego założenia.
- Przy odczycie S3 sprawdź definicje, tezy, dowody, przykłady i tekst ciągły względem rzeczywiście obowiązującego kontekstu. Raportuj konkretne luki, nie brak sztucznej samodzielności jednostki. E3 korzysta z tego samego pokrycia dla przykładów, bez osobnej rundy.
- Czysto notacyjne i redakcyjne doprecyzowanie zachowujące treść matematyczną wymaga jednego lokalnego odczytu zmienionych fragmentów, bez nowych rund stabilizacji lub sceptycznego odbioru. Udokumentuj zakres, równoważność oraz stare i nowe bloby. Nie nadaje to brakującego E3/DG-01; istotne zmiany poza naprawą kompletności podlegają zwykłym regułom.

Oba kryteria stosuje się do każdej definicji, lematu, twierdzenia, wniosku, przykładu, konstrukcji i sformułowania w tekście ciągłym, już przy tworzeniu materiału, w odczycie naprawczym, stabilizacjach i odbiorze sceptycznym. Dla każdej jednostki raportuj osobno R3 i S3 (PASS/defekt/otwarte); jeden defekt może naruszać oba kryteria. DK-01 jest PASS tylko przy pełnym udokumentowanym pokryciu obu. Defekt blokuje nowy DG-01 również wtedy, gdy późniejszy dowód pozwala domyślić się poprawnego sformułowania.

Przykład: „Niech t będzie elementem przestępnym” bez wskazania rozszerzenia i ciała, nad którym t jest przestępny, narusza S3; jeżeli brak założenia zmienia sens lub prawdziwość wyniku, narusza także R3. Poprawne ramy mogą mieć postać: „Niech K ⊂ L będą ciałami, a t ∈ L będzie przestępny nad K”, z dodatkowymi hipotezami zależnymi od konkretnego wyniku.

R3/S3 są składnikami istniejącej DK-01, nie nowymi rundami 2+1/1+1 i nie konkurencyjnym rejestrem. Wykorzystuj istniejące raporty DK-01, jeśli rzeczywiście dowodzą obu kryteriów; w przeciwnym razie uzupełnij wyłącznie brakujące pokrycie. Nie przypisuj retrospektywnie fikcyjnych odczytów i nie anuluj automatycznie historycznych statusów. Poniższe kryteria szczegółowe służą ocenie obu osi.

## Rewalidacja wcześniej odebranego materiału (decyzja 09.12.2026)

W naprawach R3/S3 jednostek z uzyskanym DG-01/E3 wystarcza jeden lokalny odczyt po poprawce. Sprawdź wyłącznie zmienione sformułowanie i jego dowód, konstrukcję lub przykład: kompletność R3/S3 oraz dalszą poprawność matematyczną. Uzupełnienie brakującej hipotezy także należy do tej ścieżki, o ile nie jest nowym wynikiem lub inną zmianą wykraczającą poza naprawę kompletności. Nie zeruj wcześniejszych odbiorów, nie ponawiaj 2+1, 1+1 ani sceptycznego odbioru, nie przeglądaj niezmienionych dowodów. Sprawdź tylko konkretne zastosowania faktycznie dotknięte zmianą. Zaliczone czyste odczyty po ostatniej poprawce wystarczają; nie powtarzaj ich. Po pozytywnym odczycie przejdź do następnej naprawy. Jeżeli odczyt wykryje błąd, napraw go i sprawdź raz zmieniony zakres. Zapisz identyfikator jednostki, poprzedni i aktualny blob, dowód wcześniejszego odbioru i wynik lokalnej rewalidacji. Nie nadaje to brakującego E3/DG-01; odbiór techniczny i brakujące pokrycie DK-01 rozlicz osobno. Reguła ma pierwszeństwo przed ogólną procedurą stabilizacji (AGENTS.md §5.1).

## Kryteria jednostkowe

1. Obiekty: każdy parametr i zmienna mają jawny typ oraz zbiór macierzysty; zakres indeksów i kwantyfikatorów jest określony.
2. Kontekst: wskazane są struktury i relacje między nimi, np. K ⊂ L, topologia przestrzeni, kategoria i ciało skalarów; założenia lokalne muszą mieć jednoznaczny zakres.
3. Operacje: dziedzina, przeciwdziedzina, reguła, warunki dobrego określenia; odróżnienie symboli formalnych od wartości.
4. Definicje: warunki konieczne i wystarczające, brak błędnego koła, przypadki puste i brzegowe, wcześniej wprowadzone pojęcia lub odsyłacze.
5. Twierdzenia i przykłady: wszystkie hipotezy i dane przed użyciem; nie wolno wymagać od czytelnika odgadywania ich z dowodu.
6. Dowody i tekst ciągły: każda nowa konstrukcja ma określoną strukturę macierzystą; zmiana kontekstu jest jawna.

## Egzekwowanie i dowody

Każdy właściciel raportuje identyfikator rozdziału, blob, listę wszystkich jednostek lub pełne zakresy tekstu, wynik każdej jednostki (PASS/defekt/otwarte), poprawki i wpływ na zależności. Nie wystarczy licznik środowisk. Formalny nowy DG-01 blokuje brak udokumentowanej kompletności DK-01. Jeżeli wykryto defekt R3/S3 w odebranym zakresie, zachować uzyskane odbiory i wykonać jedną lokalną rewalidację według powyższej reguły. Dla nowego materiału lub zmian wykraczających poza naprawę kompletności stosować ogólną stabilizację 2+1 / 1+1. Zmiany czysto techniczne bez wpływu na matematykę wymagają udokumentowanego potwierdzenia niezmienności. CI i PDF osobno na aktualnych wejściach. Zakaz nadawania PASS na podstawie skanera.

## Zakres i kolejka

Migawka drzewa ba24e2f873cfedb93999653a9d65541da5d6b9d4: 730 ścieżek TeX pod chapters/pl i 38 pod drafts/pl (liczniki ścieżek, nie zweryfikowanych rozdziałów katalogowych). Dokładny zakres według aktualnego katalogu; uwzględnić tekst ciągły i rozdziały bez formalnych środowisk. Najpierw DA-13 i pozostałe DA, równolegle właściciele bieżących skryptów, następnie systematycznie reszta. Nowy materiał od razu z DK-01. Centralny koordynator uzgadnia kolejkę i dowody, nie przejmuje cudzych rozdziałów. Starsze DG-01 nie dowodzą DK-01; nie anulować zbiorczo historycznych statusów. Na początku kampanii brak formalnie odebranych jednostek DK-01; nie deklarować ukończenia bez pokrycia. Rejestr produkcyjny pilotażu pozostaje odrębny; nie aktywować go przez tę zmianę.

Powiązania: AGENTS.md §4.1a, DG-01, AUDYT_SZCZEGOLOWOSCI_GLOBALNY.md.
