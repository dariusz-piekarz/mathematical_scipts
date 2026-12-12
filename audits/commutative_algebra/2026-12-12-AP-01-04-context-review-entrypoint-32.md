# AP-01–04 — rewalidacja kontekstów i punkt wejścia, partia 32

AP-owner; kandydat 3fb6f4c47fc3e7c5d7b9e93af76237a242b6e149. AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1. Przydział 26 bez zmian; aktualne porównanie ITER6 z e38c5c2 nie wykazało zmian w przekazanych źródłach AA/ALG/AP ani planach. Cztery źródła AP nadal zgodne z odbiorem 26.

## Lokalny odczyt napraw 31
| Zakres | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| AA-23 w.159–166 i dwa wnioski | PASS | PASS | S jest podzbiorem A, odpowiedniość zachowuje i odzwierciedla inkluzję; przy wymiarze 0 nie należy do S, przy wysokości p jest pierwszy. |
| ALG-04 w.38–42 | PASS | PASS | Spektrum zdefiniowane przed użyciem, jawny odsyłacz do AP-01 i zapowiedź snopa strukturalnego. |
| ALG-04 w.265–281 | PASS | PASS | Konstrukcja modułu, typy argumentów, działania i funktor przed przykładem w.283; oznaczenie M_p i M_f zgodne z lokalizacją. |
| ALG-04 w.343–354 | PASS | PASS | Pierścień lokalny, skończona generacja i ciało reszt jawne; działanie na ilorazie zgodne z AP-04. |
| ALG-04 w.4454–4489 | PASS | PASS | r=0,1,>=2, indeksy, jednostkowy ideał i typ modułu zgodne z AP-02; kompleks geometryczny daje H^0=M i wyższe grupy zerowe. |

AA-23 blob d3e5481c2d059a98050ce6865a054faabd25100a, ALG-04 be9292f020830905dbe1733eb1735faa3c497120. Odczyt pozostałych zmienionych kontekstów: AA-12/14 nawigacja, AA-24 przeciwobraz ideału maksymalnego lokalizacji, ALG-00 pierwiastnik i przykład podwójnego punktu, ALG-01 zastosowanie Hilberta i maksymalnego ideału, ALG-04 dokładność lokalizacji w rachunku ilorazu, płaskości i przykładzie, zastosowanie minimalnych generatorów do ideału maksymalnego oraz odpowiedniości w konstrukcji snopa strukturalnego. Nie stwierdzono zmiany hipotez potrzebnych w tych zastosowaniach. AA-13 odczytany w partii 31. Kontrola jest lokalna; nie oznacza nowego globalnego DK-01 AA/ALG. Nie otwierano niezmienionych dowodów. Poprawiono literówkę nilradikał na nilradykał w nawigacji AA-12 (bez zmiany etykiet).

## Integracja częściowa
Utworzono books/pl/commutative_algebra.tex i application/config/preambles/AP.tex z preambuły AA; dodano Spec i im, bibliotekę TikZ positioning/calc. Zachowano identyczny blok listingów. Katalog books.json zawiera nowy wpis commutative_algebra z czterema istniejącymi źródłami w kolejności; wszystkie poprzednie rekordy zachowano. Statycznie zgodne 4/4 input z katalogiem, 82 etykiety AP i brak niezdefiniowanych zwykłych ref w obrębie AP. Nie wykonano kompilacji.

Otwarte: rejestracja kodu AP w aplikacji, aliasy, importerzy surowych ref (w tym xr-hyper w DA), inwentaryzacja, manifesty, rejestry M/E/DK/kanoniczny, indeksy, workflow i CI/PDF. Katalog na kandydacie jest celowo częściowo zintegrowany, nie gotowy do scalenia. Nie przypisano formalnego PASS. Następnie konfiguracja aliasów, routing AP i identyfikacja wszystkich importerów z uwzględnieniem zakresów właścicieli.
