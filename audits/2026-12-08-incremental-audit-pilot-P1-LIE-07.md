# P1 — odczytowy pilotaż LIE-07 (08.12.2026)

Zakres centralny: kontrola infrastruktury, nie nowy audyt matematyczny i nie przejęcie przydziału. Odczyt źródła i rejestrów na 239e1b7f8bd90a93fd903b602a7faf39fc46ca67. LIE-07: chapters/pl/lie_algebras/07-prezentacja-serrea.tex, blob a8dbca79570b44f821b61bdb22aeb4be0500eb20. Właścicielski raport: audits/lie_algebras/2026-12-08-LIE-07-skeptical-theory-review.md (9baf85170882d4ef7bdce081bb60c33ec3186f7e) i targeted-stabilization-03 oraz repair-and-historical-coverage.

## Wynik

Wykonano funkcję scan z przypiętego ekstraktora (lexical-0.2) na rzeczywistym źródle odczytanym przez API GitHub, w izolacie JavaScript. Nie uruchomiono pełnego CLI ani nowego resolvera SQLite na LIE-07. Rekonstrukcja tekstu z rozłącznych zakresów zgodna w całości. Osiem dowodów, jeden przykład, jedna definicja, dwa lematy, cztery twierdzenia, dwa wnioski, jeden rysunek i trzy środowiska strukturalne. 11 etykiet, 35 wystąpień odsyłaczy i 20 różnych celów, zero diagnostyk parsera. Nie oznacza to pełnego pokrycia semantycznego ani rozwiązania wszystkich odsyłaczy.

Porównanie z wejściem audytu 983c17a3909d8e920f667e738e467a7a9981cf2a, blob 5ea91f15c038d4af4d8ca19fd0b95391e2891a09: dowody 1,5,8 identyczne bajtowo; 2,3,4,6,7 zmienione, zgodnie z raportem. Przykład zmieniony bajtowo; charakter i odbiór zmiany odsyłaczowej pochodzą z raportu właściciela, nie z automatycznej klasyfikacji. Sześć blobów LIE-01–06 dokładnie zgodnych z raportem stabilizacji 03. Nie powtarzano dowodów i rachunków.

## Pokrycie i koszt

Siedem niepustych zewnętrznych zakresów kontekstu: m.in. hipotezy i odwracalność A, konstrukcja wolnej algebry i jednorodność ideałów, przejście od klasyfikacji do prostoty. Podpis rysunku jest poza samym tikzpicture. Sama lista bloków proof nie wystarcza do DG-01; ekstraktor zachowuje te fragmenty, ale nie przypisuje sam ich znaczenia. Brak trwałej mapy jednostek oraz rozstrzygnięcia zależności niejawnych jest otwarty. Czas samego scan w pojedynczym pomiarze ok. 5 ms (bez pobrania źródła, indeksowania, walidacji i oceny semantycznej); brak podstaw do oszacowania oszczędności całego audytu.

Stan formalny z przypiętych rejestrów: DG-01 pending, E0, M/E/CI/PDF unknown w rejestrze centralnym. Inwentaryzacja wskazuje poprzedni blob 5ea91f15c038d4af4d8ca19fd0b95391e2891a09. To nie neguje raportowanego odbioru merytorycznego, ale wymaga uzgodnienia przez właściciela przy odbiorze technicznym. Centralny czat nie zmienia tych wpisów.

P1: odczyt leksykalny i porównanie zakresu z raportem wykonane; pełne wykonanie CLI/resolvera na tym materiale i ocena przez właściciela pozostają do potwierdzenia. P2: wybrać aktualnie potrzebną partię w porozumieniu z właścicielem, nie rekonstruować fikcyjnych historycznych odczytów. Przygotować mapę semantyczną przed nowymi odczytami i sprawdzić użycie zachowanych dowodów. Brak zmian TeX, planów lokalnych, rejestrów audytowych i przydziałów.
