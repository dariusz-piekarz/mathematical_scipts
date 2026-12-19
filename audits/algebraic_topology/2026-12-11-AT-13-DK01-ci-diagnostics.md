# AT-13 — diagnostyka odbioru technicznego i korekta składu

11.12.2026. Przydział właściciela AT pozostaje w zakresie odbioru technicznego AT-13. Żądanie 7ea21618934ce8df10e670f2361751d25a96a825, reviewed_sha 459b505eda21a8f1412deb7638ceabf72fd891b6; CI 48882244962 FAIL, walidacja żądania PASS, artefakt 16572513852. Odczyt rzeczywistych logów pass1 i pass2: obie kompilacje utworzyły PDF (370 i 373 strony); drugi przebieg nie spełnia bramki odsyłaczy i składu. Dwa ostrzeżenia AT-10:1908,1981 dotyczą thm:xviii-ml, którego kanoniczny właściciel jest w AT-30:87 (blob ba5bed3bef906cd8afbe749897e6d5f75f31b778). Skrócony workflow zawiera tylko AT-01–14. Nie usunięto odsyłaczy i nie osłabiono bramki. Najmniejszy dostępny kompletny kontekst z AT-30 to algebraic-topology-global-audit.

Bramka math-standards 48882244916: 131/296 nierozstrzygniętych kandydatów globalnie, zero zgłoszeń AT-13; poprzednio 136/301. Pozostałe konteksty, także wcześniejsze rozdziały AT, otwarte. Nie nadawano zbiorczych PASS.

Trzy poprawki wyłącznie składu (odczyt konkretnych źródeł i logu pass2):
- AT-07, overfull 4.40694 pt: podział długiego ciągu homotopii na dwa wiersze z zachowaniem wszystkich strzałek. aa06b17f46414564f46c62af082f776de4fc95c6 -> 219564f485aa8370427054f4be40b0207358a199, commit a2b084146bd7c83ed98dc15d80969a6437b6a00f.
- AT-11, overfull 37.06085 pt: dwa krótkie ciągi dokładne na osobnych wierszach. 4c4a830b2bc41709e603cf265f570d8fad03b64f -> 77b21bb2e20518bfd58b104a3ad6a4930a6d3912, commit e26697a2f955a189783c61e5dde26c5cad4470f4.
- AT-12, overfull 16.13057 pt: homomorfizm łączący w osobnym wzorze. 66fc5774640b0e98dd7d554b8dc5bb312d1ca092 -> 7db7b5a7c01ed7f5358dd2b31106b4ed2fbc15b8, commit 823ff7abcf8cf043b78b9bbb93237012d8a5b0d6.

Porównanie lokalne: zmieniono jedynie wskazane trzy fragmenty; bez zmian etykiet, odsyłaczy, obiektów, strzałek, hipotez, konkluzji, dowodów i przykładów. Nie ponawiano E3/DG-01. Próba zbiorczego zapisu nie została wykonana ze względu na równoległą zmianę HEAD przez inne skrypty; po kontroli różnic użyto niezależnych zapisów z kontrolą SHA aktualnego pliku. Wykonawcza skuteczność korekty otwarta. Brak lokalnej kompilacji i wizualnego odbioru PDF. Nie zmieniono AT-13, AT-14 ani rejestrów formalnych.

Następnie oddzielne żądanie globalnego CI AT na aktualnym HEAD, kontrola artefaktu i rozliczenie bramek. Globalny lokalny DK-01 pozostaje 14/37.
