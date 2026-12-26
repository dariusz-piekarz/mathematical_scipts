# AT-34 — odczyt ukierunkowany sześciu jednostek (pierwsza stabilizacja)

Właściciel: AT-34, gałąź at-34-draft-staging, wyłącznie sources/pl/algebraic_topology_candidate/34-homologia-i-kohomologia-grup.tex. Wejście 07c297adc4e63e9b68e08d652b6dd312291b8a50, blob dfd37b47a03c438b0ea677a1f411f2823d6456aa; po jedynej korekcie wspólnego kontekstu 972d823fcd9c7badd72940ee08f51aa47efbe8d7. Aktualna migawka ITER6 1c1c09c18f3c298722925960235f7b8cd29ea91d: brak AT-34 w czterech rejestrach i brak aktywnego kandydata pod tą ścieżką. Plan ITER6 zawiera historyczny przydział AT-32 i nie odnotowuje jeszcze gałęzi AT-34; nie nadpisywano go. Plan gałęzi przygotowawczej przypisuje szkic AT-34. Bloby właścicieli AA-15, KAT-23, KAT-24, AT-13, AT-33 zgodne z poprzednimi odczytami. Odczytano AGENTS.md i aktualne zasady DK-01/R3/S3 oraz pilotaż. Nie wykonano CLI; ręczny odczyt przez API.

## Odczyt i rewalidacja
ID | Linie wejściowe | Jednostka | Wynik | Uzasadnienie
---|---|---|---|---
U01 | 1–33 | Wstęp i konwencje | zachowano wcześniejszy odczyt; R3/S3 otwarte | Zachowany tekst i kontekst wspólny z sekcji 1; R3/S3 osobno jeszcze nie oceniono w nowym standardzie.
U02 | 35–53 | Niezmienniki i koinwarianty | zachowano wcześniejszy odczyt; R3/S3 otwarte | Zachowany tekst i kontekst.
U03 | 55–104 | Identyfikacje | zachowano wcześniejszy odczyt; R3/S3 otwarte | Zachowany tekst i kontekst.
U04 | 106–124 | Definicja (ko)homologii | zachowano wcześniejszy odczyt; R3/S3 otwarte | Zachowany tekst i kontekst.
U05 | 126–167 | Długie ciągi | R3 PASS / S3 defekt kontekstu | Zrównoważoność Tor, płaskość i Hom rzutowej rezolucji: poprawne; odsyłacz stopnia 0 ma właściwy zakres. W sformułowaniu M pochodzi jedynie z poprzedniej lokalnej definicji, a nie z jawnej konwencji wspólnej.
U06 | 169–175 | Rozgraniczenie modeli | zachowano wcześniejszy odczyt; R3/S3 otwarte | Zachowany tekst i kontekst.
U07 | 177–236 | Rezolucja | R3 PASS / S3 PASS | d_n dla n≥1; d_0 augmentacja, s_n kontrakcja; znaki i dokładność poprawne.
U08 | 238–262 | Normalizacja | rewalidacja zależności; R3 PASS / S3 otwarte | Zachowany tekst; zmiana U07 tylko typuje d_n, nie zmienia kontrakcji ani podkompleksu.
U09 | 264–276 | Współrzędne | R3 PASS / S3 PASS | Teleskopowanie iloczynów, n=0 i degeneracja; poprawne.
U10 | 278–339 | Koróżniczka | R3 PASS / S3 PASS | Hom_R(P_n,M), wszystkie funkcje, znaki i normalizacja; warunki n≥0, M lewy jawne.
U11 | 341–381 | Prawa rezolucja | R3 PASS / S3 defekt kontekstu | Prawa akcja przez inwersję, baza i pełny brzeg; znak i iloczyny sprawdzone. M nie ma jawnego wspólnego zakresu poza poprzednią jednostką.
U12 | 383–415 | Model BG | R3 PASS / S3 PASS | Identyfikacja orbit i degeneracji poprawna; AT-05 nie jest już stosowany poza hipotezami. Porównanie singularne odroczone do sekcji 7.

Sześć jednostek poddano ponownemu odczytowi; U08 jedynie w zakresie wpływu zmienionego typowania d_n. W wyniku nowej bramki S3 ujawniono wspólny defekt zakresu symboli G,R,M (szczególnie U05, U11). Naprawiono w U01 jednym jawnym ustaleniem zakresu rozdziałowego i indeksów. Matematyka żadnej pozostałej jednostki nie została zmieniona; bajty U02–U12 i sekcji 3–7 pozostały identyczne. Nie zalicza się automatycznie czystego odczytu U01/U05/U11 na nowym kontekście ani DK-01 całej partii. U07/U09/U10/U12 — czysty odczyt treści w zakresie ich własnych deklaracji i dotychczasowych zależności, wymagający potwierdzenia po korekcie kontekstu. U12 pozostaje zależna od późniejszego odbioru sekcji 7 (nie przypisano temu dowodowi statusu). U02/U03/U04/U06 nie powtarzano; nowy raport R3/S3 dla nich pozostaje do uzgodnienia z poprzednim odczytem, bez fikcyjnego przypisywania PASS. Odczyt U08 nie był pełną stabilizacją.

## Kontrola dodatkowa
W wykonanym pomocniczym kodzie JS sprawdzono d∘d=0 dla nieznormalizowanego wzoru na brzeg U11 w grupie S3 z lewym modułem regularnym Z[S3], na wszystkich generatorach stopni 1–4 i wszystkich sześciu elementach bazy współczynników: 9324 przypadków bez niezerowego wyniku. Jest to kontrola ograniczona, nie dowód dla dowolnej grupy, nie CLI repozytorium i nie CI. Dowód ogólny pozostaje oparty na rezolucji jednorodnej.

Zachowano 51 etykiet. Brak formalnej mapy hashów i bramki P2, CI/PDF, integracji i nowych statusów rejestrów. Następnie odczyt jawnego kontekstu U01 oraz jego rzeczywiście dotkniętych zależności R3/S3, a następnie stabilizacja sekcji 3–4. Nie powtarzać poprawnych argumentów z powodu wyłącznie redakcyjnego ustalenia zakresu.
