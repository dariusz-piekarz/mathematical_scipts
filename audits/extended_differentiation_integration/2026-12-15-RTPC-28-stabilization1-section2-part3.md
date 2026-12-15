# RTPC-28 — pierwsza stabilizacja sekcji 2, partia 3 (15.12.2026)

Przydział RTPC-DK01-28-2026-12-15. Kontynuacja 2026-12-15-RTPC-28-stabilization1-section2-part2.md. Blob wejściowy i końcowy 2bd8d2aec084298b8f70eee1e576cf68cda751b0 (bez zmian źródła). Zakres: wyłącznie alternatywny dowód implikacji (3)⇒(1) twierdzenia thm:rnp-lipschitz15b przez część bezatomową. Jedna dodatkowa recenzja dowodu, bez ponawiania twierdzenia i dowodu podstawowego.

- Redukcja do wariacji — PASS: dominacja, bezwzględna ciągłość, skalarna gęstość zmiany miary, mierzalni reprezentanci względem pierwotnej sigma-algebry, przeniesienie całki dla funkcji prostych i przez aproksymację L1; brak zbędnego założenia zupełności miary.
- Część atomowa — PASS: klasy atomów modulo zbiory zerowe, ich przeliczalność i rozłącznienie, bezatomowość dopełnienia, gęstość na atomach, zbieżność punktowa i L1, przeliczalna addytywność; przypadki pustej rodziny i zerowej miary części bezatomowej.
- Sieć podziałów — PASS: negacja warunku Cauchy'ego z poprawnym porządkiem kwantyfikatorów; kontrakcje uśrednień i zachowanie funkcji stałej na komórkach podziału; wspólne rozdrobnienie i dalsze dzielenie do zadanej maksymalnej miary zachowujące dolne oszacowanie skoku L1.
- Kodowanie — PASS: przedziały półotwarte o właściwych długościach, komórki zerowe pominięte wyłącznie w kodowaniu, zgodność średnich i norm różnic L1, gęsty zbiór końców, niezależność definicji F od poziomu, przedłużenie Lipschitza przez zupełność X.
- Sprzeczność — PASS: przeskalowanie do [0,1], zastosowanie lematu Newtona–Leibniza do F, utożsamienie h_n z uśrednieniami pochodnej; gęstość funkcji ciągłych (regularność miary, funkcje odległości i przypadki brzegowe), kontrakcja i moduł ciągłości. Zbieżność L1 wymusza zanikanie skoków, sprzecznie z ich dolnym ograniczeniem. Sklejenie gęstości części atomowej i bezatomowej oraz powrót do miary wyjściowej.

Wszystkich siedem różnych celów ref/eqref potwierdzono: pięć lokalnych (rtpc:lem:rnp-partition, rtpc:lem:nonatomic-divisibility, rtpc:lem:FTC-Lipschitz-Banach, rtpc:eq:rnp-interval-average, rtpc:eq:rnp-partition-jumps), jeden w RTPC-22 (rtpc:thm:bochner-arbitrary-measure, blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff) i jeden w RTPC-27 (rtpc:lem:vector-variation-ac, blob 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77). Brak zmian, bez pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 14/36 jednostek, 13/27 dowodów, 1/5 przykładów. Alternatywny dowód PASS bez zmian. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 2, partia 4 — dziedziczenie RNP, krzywa Lipschitza bez pochodnej normowej, brak RNP przestrzeni L1. Trzy jednostki, jeden dowód i dwa przykłady. Bez ponawiania partii 1–3.
