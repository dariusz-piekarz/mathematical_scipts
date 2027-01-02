# AT-34 — korekta numeracji po odbiorze PDF

CI 48184663114 PASS, artefakt 16227143728, 553 strony. AT-34 strony PDF 526–548; dodatek A 549–553. Weryfikacja PDF ujawniła nagłówek Rozdział 33 zamiast 34: po przeniesieniu AT-31 na koniec pominięto ustawienie licznika. Dodano setcounter{chapter}{31} przed AT-32 oraz asercję regresyjną. Zachowano dodatek na końcu, bez zmian matematyki. PDF wymaga ponownego odbioru.
