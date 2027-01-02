# Kolizje etykiet — diagnostyka i zabezpieczenie CLI, 12.12.2026

Migawka źródeł: eaf6e8e3ee66090f5579cf391bbc3fbe5da6aeb7. Izolowana poprawka b9817f957df910a42e8309f87533308d47ceca5d, CI 48965218635.

- 735 dokumentów, 24 015 odsyłaczy, 0 brakujących, 0 niejednoznacznych.
- 354 powtórne wystąpienia, 353 współdzielone nazwy, wyłącznie między skryptami; 248 nazw cytowanych i 105 niecytowanych. Brak konfliktów w jednym skrypcie i niejednoznacznych odsyłaczy kolizyjnych.
- Parser, rejestr etykiet i audyt pochodzenia: 52 + 10 + 4 = 66 testów PASS. Ścisłe indeksowanie zwróciło 2 z powodu powtórzonych nazw. Nie zmieniono kryterium ani nie nadano globalnego PASS.
- Rzeczywisty defekt: CLI show bez zakresu wybierał pierwszy rekord z tabeli labels. Zastąpiono wybór odczytem label_occurrences, listą kandydatów przy wieloznaczności, kodem 2 oraz opcją --document. Test obejmuje oba prawidłowe cele i brak właściciela.
- Nie zmieniono etykiet LaTeX, źródeł rozdziałów, aliasów ani wyboru celów odsyłaczy. Współdzielona nazwa nie dowodzi tożsamości matematycznej wyników; ewentualne scalenie materiału należy do właścicieli skryptów.
- Przed integracją do dc021eab04d5aea598d32a30ab706aceaf5a0b21 potwierdzono identyczność blobów parsera, testów, rejestru etykiet i API z bazą testu. Odbiór globalny aktualnych źródeł pozostaje otwarty.
