# TCN — końcowy odbiór produkcyjny

Kandydat zaakceptowany: a86fe585d48343bd196f35770d0af4ffa7166416, drzewo d04ad030e0135564b397babed2abe416204100e3 na ITER6. Aktywne 43 źródła (42 rozdziały i wprowadzenie); 523 jednostki, 357 dowodów, 80 przykładów. Macierz aktualnych blobów: 2026-12-30-TCN-globalne-wejscia-i-zaleznosci.json. Globalny odbiór 2026-12-30-TCN-globalny.md oraz osobne rewalidacje punktowe terminologii, białych znaków, nagłówków TCN21 i składu końcówki TCN01. E3/DG-01 oraz S3/R3 rozliczone w raportach lokalnych i rewalidacjach, bez ponawiania niezmienionych dowodów. Wszystkie głębokie zewnętrzne wyniki pozostają jawnie oznaczone.

## CI — 8/8 SUCCESS (kandydat a86fe58)
- Nonarchimedean fields book 52706502877.
- Canonical content index and reference checks 52706502796.
- Linear and control theory manifest validation 52706502810.
- Sequential compactness terminology 52706502885.
- Mathematical notation and terminology gate 52706502835.
- Grading and highest-weight terminology 52706502813.
- Polish mathematical terminology 52706502897.
- Chart terminology — mapa 52706502842.

Źródła i manifest TCN zgodne z HEAD; 42/42 skrypty regresyjne wykonane w dedykowanym workflow, Reader 3/3 oraz źródła 2/2; lokalny routing 23/23 z aktualnej aktywacji i synchronizacja globalnego listingu PASS. Canonical PASS, dodatkowy test Reader potwierdza 1063/1063 dokładnie rozwiązanych odsyłaczy (869 wewnętrznych, 194 kwalifikowane, 38 właścicieli), unikalność 566 etykiet. Nie przypisujemy wyników wcześniejszych przebiegów innym źródłom.

## PDF
Artefakt TCN-PDF 18221393579 z workflow 52706502877. PDF: 268 stron (42 rozdziały i wprowadzenie), SHA256 7732ea4038435f0f79b9de5c322c5f07aecfa55e93ec0eef8aa59c9da798dffd, 1120 linków wewnętrznych, 16 URI, 1088 celów i 43 zakładki rozdziałów. Wszystkie wewnętrzne linki poprawne; brak tekstu poza stroną; jedyną stroną o małej liczbie słów jest zamierzona strona tytułowa. Wygenerowano rastrowe podglądy wszystkich 268 stron i przejrzano je jako 23 arkusze kontaktowe, szczegółowo skontrolowano spis i końcówkę rozdz. 1. Brak obciętych wzorów i nakładania treści; dłuższe wpisy spisu mieszczą się na stronie (wpis 34.3 dochodzi blisko numeru strony, czytelny). W logu brak overfull, nierozwiązanych lub wielokrotnie zdefiniowanych odsyłaczy, brak ostrzeżeń o zakładkach PDF lub brakujących znakach.

Pierwszy przebieg de2793a: odrzucony z powodu ostrzeżeń hyperref w dwóch nagłówkach TCN21; poprawka 6208145 dała czysty skład. Drugi artefakt 18222725084 nie został przekazany, gdyż końcówka rozdziału 1 zajmowała odrębną niemal pustą stronę. Punktowa korekta a86fe58 zachowuje treść dowodów i usuwa tę stronę. Bieżący PDF i CI odnoszą się wyłącznie do a86fe58.
