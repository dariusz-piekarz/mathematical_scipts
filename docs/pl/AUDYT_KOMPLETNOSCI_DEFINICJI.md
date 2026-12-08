# DK-01 — globalna kampania kompletności definicji i sformułowań

Decyzja użytkownika 08.12.2026 po wykryciu niejawnego rozszerzenia ciała w DA-13. Obowiązuje wszystkie skrypty i szkice. Jest bramką merytoryczną DG-01, nie zastępuje dowodów i nie stanowi mechanicznego powtórzenia E3.

## Kryteria jednostkowe

1. Obiekty: każdy parametr i zmienna mają jawny typ oraz zbiór macierzysty; zakres indeksów i kwantyfikatorów jest określony.
2. Kontekst: wskazane są struktury i relacje między nimi, np. K ⊂ L, topologia przestrzeni, kategoria i ciało skalarów; założenia lokalne muszą mieć jednoznaczny zakres.
3. Operacje: dziedzina, przeciwdziedzina, reguła, warunki dobrego określenia; odróżnienie symboli formalnych od wartości.
4. Definicje: warunki konieczne i wystarczające, brak błędnego koła, przypadki puste i brzegowe, wcześniej wprowadzone pojęcia lub odsyłacze.
5. Twierdzenia i przykłady: wszystkie hipotezy i dane przed użyciem; nie wolno wymagać od czytelnika odgadywania ich z dowodu.
6. Dowody i tekst ciągły: każda nowa konstrukcja ma określoną strukturę macierzystą; zmiana kontekstu jest jawna.

## Egzekwowanie i dowody

Każdy właściciel raportuje identyfikator rozdziału, blob, listę wszystkich jednostek lub pełne zakresy tekstu, wynik każdej jednostki (PASS/defekt/otwarte), poprawki i wpływ na zależności. Nie wystarczy licznik środowisk. Formalny nowy DG-01 blokuje brak udokumentowanej kompletności DK-01. Jeżeli wykryto defekt, zachować historyczne dowody i otworzyć dotknięty zakres; poprawki istotne wymagają stabilizacji 2+1, przykłady 1+1, zmiany czysto redakcyjne wymagają udokumentowanego potwierdzenia niezmienności matematycznej. CI i PDF osobno na aktualnych wejściach. Zakaz nadawania PASS na podstawie skanera.

## Zakres i kolejka

Migawka drzewa ba24e2f873cfedb93999653a9d65541da5d6b9d4: 730 ścieżek TeX pod chapters/pl i 38 pod drafts/pl (liczniki ścieżek, nie zweryfikowanych rozdziałów katalogowych). Dokładny zakres według aktualnego katalogu; uwzględnić tekst ciągły i rozdziały bez formalnych środowisk. Najpierw DA-13 i pozostałe DA, równolegle właściciele bieżących skryptów, następnie systematycznie reszta. Nowy materiał od razu z DK-01. Centralny koordynator uzgadnia kolejkę i dowody, nie przejmuje cudzych rozdziałów. Starsze DG-01 nie dowodzą DK-01; nie anulować zbiorczo historycznych statusów. Na początku kampanii brak formalnie odebranych jednostek DK-01; nie deklarować ukończenia bez pokrycia. Rejestr produkcyjny pilotażu pozostaje odrębny; nie aktywować go przez tę zmianę.

Powiązania: AGENTS.md §4.1a, DG-01, AUDYT_SZCZEGOLOWOSCI_GLOBALNY.md.
