# OP01 — stabilizacja 04, 29.11.2026

Migawka wejściowa 4bdb84faea04a1a83a27056d336997260133e26e, blob e46f702eaadb195e84dbba5efbc6cc237f2e0372 (identyczny z wersją CI 46236383713).
## Cross-check
- AM2-01, blob be60dab9dcee873b96a9b8927abfc8a216c0618a: prop:operator-norm12 zawiera pełny dowód aksjomatów normy, równoważności ciągłości i ograniczoności oraz zupełności przestrzeni operatorów. Usunięto powtórzenie dowodu w OP01, zachowując prop:op01-banach i dowód struktury algebry operatorów.
- AM2-07, blob bdfa79d5c464ecffe3ee55036e34271fcd3e8865: definicja algebry Banacha i przykład operatorów. Etykiety def:banach-algebra31 i ex:banach-algebras31 występują także w AF31. To istniejący konflikt do rozważenia w OP09, nie zmieniono źródeł AM2/AF.
- AF28, blob bbbdb1650f7a32157be412de7f18a77e8f369f10: def:topologies-ap28 wprowadza SOT na przestrzeniach Banacha. Dodano odsyłacz; OP01 zachowuje porównanie WOT/SOT/SOT*, potrzebne w teorii operatorów.
- LA21, blob bb8c965e0ed761bbad13a5f08a686440109d3ca2 (odczyt wcześniejszej migawki): komutant w skończonym wymiarze; OP01 rozszerza kontekst o domkniętość w WOT. Dodano odsyłacz.
- AF32, blob 42164826cae471ebcdbb01f9d76cf23a2be479c9: podprzestrzenie redukujące w dowodzie twierdzenia spektralnego, pozostają tam do migracji.
- Archiwalny kandydat OP01 jest wcześniejszą wersją, nie drugim aktywnym rozdziałem. Przejrzano drzewo plików archiwalnych; nie ukończono pełnotekstowego skanu wszystkich archiwów (limit wywołań). Nie deklaruje się globalnej deduplikacji.

## Wynik
13 zachowanych etykiet, 4 lokalnych i 7 zewnętrznych wystąpień odsyłaczy; lokalne cele i stos środowisk sprawdzono statycznie. Rozszerzono regresję parsera. Nie uruchomiono lokalnych testów ani kompilacji, dotychczasowe CI dotyczy poprzedniej wersji. Audyt z poprawką strukturalną, licznik czystych stabilizacji 0. Nie zmieniano AF, AM2 ani LA. Kolejny krok: CI i czysta kontrola skróconego rozdziału.
