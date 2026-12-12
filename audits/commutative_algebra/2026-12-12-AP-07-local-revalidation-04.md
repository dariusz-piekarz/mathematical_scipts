# AP-07 — lokalna rewalidacja i zależności historyczne, partia 04

Odczyt nieaktywnego szkicu na blobie 5ed6cdc472840e5124bddac06fb811ecab17217b, AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, plan f8c984c5450ca93dcf31bff79460ed46f574ffb8. Bez edycji źródeł.

## Lokalny odczyt po naprawie
R3/S3 PASS w pięciu dotkniętych zakresach, nie w całym rozdziale:
- aa:lem:integrality-determinant: r>=1, macierz dołączona nad B, iloczyn adj(D)D z rozwinięcia kolumnowego, pusty minor przy r=1, anihilacja jedynki; przypadek pierścienia zerowego rozliczony wcześniej.
- lem:field-integral: R z jedynką jako podpierścień ciała L jest niezerową dziedziną; m>=1, wszystkie wykładniki m-1-j nieujemne, poprawna tożsamość w L również dla m=1.
- aa:lem:integral-maximal: kontrakcja pierwsza, homomorfizm ilorazów dobrze określony i injektywny, rozszerzenie całkowite, zastosowanie wydzielonego lematu przy B/q będącym ciałem. Druga implikacja zachowana.
- aa:tw:integral-finite-fibers: jedynie odsyłacz AA-18; cel aa:tw:tensor-commutative-module wraz z dowodem identyczny z historycznym; nie powtarzano dowodu.
- domknięcie całkowite: elementy A spełniają T-a, zamknięcie na różnicę i iloczyn z poprzedniego twierdzenia; definicja normalnej dziedziny z właściwym ciałem ułamków.
Zero nowych koniecznych korekt. Odczyt lokalny napraw R3/S3, nie nowy pełny audyt.

## Historyczne zależności
Odczytano 12/12 par SHA z raportu AA-24 z 05 XII: 2 identyczne (TG-01 i ALG-03), 10 zmienionych. Wykonano porównanie etykietowanych jednostek dziewięciu zmienionych źródeł, AA-18 rozliczono już w partii 03. Istotne:
- AA-09: definicja ideałów pierwszych/maksymalnych, kryterium ilorazu, odpowiedniość ideałów i współmaksymalność identyczne; w CRT doprecyzowano s i działania iloczynu, w definicjach dziedziny, homomorfizmu i generowanego ideału kwantyfikatory oraz przypadek pusty.
- AA-10: twierdzenia o PID/UFD i przykład euklidesowości Gaussa identyczne.
- AA-11: lemat konstrukcji ciała ułamków, Gauss i podzielność wielomianów identyczne; część definicji zmieniona, bez przyznania pełnego odbioru całego źródła.
- AA-12 i część AA-23 przeniesiono do AP-02; aktualny odebrany AP-02 8e3db6109456cea2e30f50360be24672cff09d8e zawiera definicję lokalizacji, odpowiedniość pierwszych, lokalność i ciało reszt. Odczytano tezy i właściwe fragmenty. Odpowiedniość uwzględnia zbiory multiplikatywne zawierające zero.
- AA-16: definicja modułu, kryterium podmodułu i własności istotnych konstrukcji identyczne w wymienionych jednostkach; nie przenosić statusu całego AA-16.
- AA-19: definicja ciała ułamków identyczna, w twierdzeniu aa:tw:fractions-field dodano oznaczenie Frac(R).
- AA-22: twierdzenie o normalizacji identyczne; dla AP-07 jest to odniesienie rozróżniające pojęcia, nie przesłanka dowodu. Wymiar i pozostałe zastosowania AA-23/24 należą do przyszłego AP-09.
- LA-06: tożsamość macierzy dołączonej ma dopisany pełny rachunek kolumnowy, teza zachowana. AP-07 zawiera własne uzasadnienie nad dowolnym pierścieniem przemiennym, nie zakłada ciała.
- ALG-01: jednostka lem:field-integral (teza i dowód) znakowo identyczna na d10481c3a7d78402c6a2d79dd525ca0a3c3d2be1 (blob 686bffdb8beaa1ced08cef374189c581b526ac1c, raport 04 XII), 43a2de4227e27d2f441c72994918b0169766f1aa (4ec44141b30fb14f5920038d2b1f2737068cef99, historyczny reviewed_blob) i aktualnym da7675e758248f007579117ca24aac2ca5d0e860. Adaptacja uzupełnia tylko hipotezę wspólnej jedynki i zapis sumy. Wykorzystano historyczny odbiór i jeden lokalny odczyt, nie powtarzano dowodu od podstaw.

Aktualne rejestry AA-24 i ALG-01: migration_technical_pending, E2/in_progress z historycznymi reviewed_blob, nie formalny PASS aktualnych źródeł. Nie nadawano AP-07 E3/DG-01 ani pełnego DK-01. Pozostałe zmienione nieetykietowane zależności nie były kompleksowo porównane. Going-down pozostaje propozycją poza obecnym zakresem. Następnie zamknięcie brakującego pokrycia DK-01 i porównanie wszystkich odsyłaczy/importerów oraz granic migracji; bez ponownego audytu niezmienionych dowodów i przykładów.
