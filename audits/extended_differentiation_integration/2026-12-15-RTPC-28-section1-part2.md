# RTPC-28 — audyt naprawczy sekcji 1, partia 2 (15.12.2026)

Przydział RTPC-DK01-28-2026-12-15. Kontynuacja raportu 2026-12-15-RTPC-28-section1-part1.md; bez ponawiania partii 1. Źródło e0128501473809bd647ea63d9c951ea953be0b7c -> 5ae52d60080e915b3d1fae24e8ae2b33c35fbe28, commit 0094dceade40fb464d1f4e9739c39b359fee5003.

## Zakres: trzy jednostki, trzy dowody, jeden przykład

- thm:rnp-hilbert15b / thm:rnp-separable-hilbert15b: w dowodzie współrzędnościowym doprecyzowano założenia dotyczące przestrzeni, miary i współrzędnych w przypadku nieośrodkowym oraz skończenie wymiarowym. Rachunek z wariacjami współrzędnych, wspólnym rozdrobnieniem i nierównością Bessela pozwala ograniczyć nośnik współrzędnych miary do zbioru przeliczalnego.
- Dowód alternatywny przez słabą zwartość: jawnie określono zmianę miary dominującej na wariację, przedstawiciela mierzalnego względem pierwotnej sigma-algebry i gęstość skalarną rho. Iloczyn rho g jest silnie mierzalny względem miary pierwotnej; tożsamość całkowa normy oraz testowanie przez funkcjonały uzasadniają odzyskanie miary. Usunięto zależność dowodu od późniejszego dowodu twierdzenia o krzywych Lipschitza.
- rtpc:thm:rnp-ell1: określono ciało skalarów, funkcjonały współrzędnych i miary skalarne; doprecyzowano dominację wariacji współrzędnych przez wariację miary wektorowej. Kontrola przeliczalności aktywnych współrzędnych i całkowalności gęstości.
- ex:rnp-counterexample15b: jawne obliczenie wariacji na skończonym podziale, ujednolicenie typu gęstości i ciała skalarów. Argument przez przeliczalną rodzinę ewaluacji i sprzeczność z ciągłością zachowany.

Kontrola statyczna: dwa środowiska twierdzenie, trzy proof, jedno przyklad; stos środowisk poprawny, lista etykiet niezmieniona, tekst przed i po partii identyczny. Sześć odsyłaczy znaleziono w źródłach RTPC-22 (0fd7a8e40ecd2149f495e405b1580a33b9b29aff), RTPC-27 (9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77) i RTPC-28. Nie uruchomiono CI/PDF ani resolvera globalnego.

Stan: audyt naprawczy 7/36 jednostek, 6/27 dowodów, 1/5 przykładów. R3/S3: dokonano napraw, nie jest to czysty odczyt stabilizacyjny. E0 i DG-01 in_progress bez zmian. Formalizacja pozostaje otwarta.

Decyzja o późniejszym rozszerzeniu rachunku różniczkowego funkcyjnego zapisana odrębnie w 2026-12-13-RTPC-AM2-reuse-and-banach-scope.md (commit 5cde0a36ca70d16edacece2200e8e703d12bdd04). Nie zmienia bieżącego przydziału RTPC-28.

**RTPC-28 — Następnie:** audyt naprawczy sekcji 2 — pierwsza partia; podział według jednostek i dowodów na aktualnym źródle. Bez ponawiania sekcji 1.
