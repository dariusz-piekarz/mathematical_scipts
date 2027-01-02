# OP28 — audyt stabilizacyjny 03 (drugi czysty), 2026-11-29

- Rewizja treści: blob 25df3d72a4a63ac40f73cc67d9b1470657fb3671, bez zmian od 377f52a. Poprzedni czysty przebieg: f726005, CI 46311621197 (4/4 PASS), PDF 177 stron, kontrola wizualna OP28 12/12.
- Kontrola uzupełniająca: zgodność definicji kontrakcji wierszowych i twierdzenia Drury'ego z OP26; rozróżnienie normy Schura–Aglera i supremum z OP27; użycie twierdzeń OP19, OP22, OP23 oraz rachunku potęgowego OP24. Sprawdzono kierunki nierówności i założenia ścisłości, przypadki zerowe, przejścia graniczne i ograniczenie aproksymacji do n<=3.
- Przeskanowano 27 aktywnych rozdziałów OP: brak kolizji z 16 etykietami OP28. Wszystkie 14 różnych odsyłaczy ma dokładnie jednego właściciela (5 lokalnych i 9 w OP19,22,23,24,26,27).
- Przykład 28.10 zachowany; pomocniczy dolny szacunek 1,05884 nie jest przedstawiany jako ulepszenie 1,11767. Dowody Knese'a i Hartza–Richtera–Shalita nadal odłożone do AZ/SCV.
- Brak zmian merytorycznych w drugim przebiegu (2/2). Aktywacja dokładnie tego samego blobu, bez powielania kandydata. Master i katalog zawierają 28 rozdziałów w identycznej kolejności. Testy kandydata przeniesione do CI aktywnej książki, dodana kontrola katalogu/mastera i regresja parsera. Usunięty osobny workflow kandydata, żeby nie kompilować książki podwójnie.
- Odbiór aktywnej rewizji wymaga potwierdzenia CI OP i aplikacji oraz końcowej kontroli PDF. Audyt kontrolny skryptu OP01–28 nadal otwarty; wynik nie jest niezależną recenzją zewnętrzną.
