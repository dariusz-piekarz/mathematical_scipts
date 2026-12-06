# AL-17–20 — uzgodnienie historycznych audytów i naprawa AL-17–18

## Źródła i dowody historyczne
Stan początkowy 2ae028973f82570a5e95f27abbb3cd1f524bd658; przydział AL-17–20 w planie lokalnym. Porównano kompletne źródła z blobami raportów zamykających z 22.11.2026 (różnice wierszowe).
| Rozdział | Historyczny blob 2/2 | Blob przed naprawą | Różnica |
|---|---|---|---|
| AL-17 | 05b93309d0e444f1c3fcbe3489cfd98a0f02846f | 23d0da62891b57d1df543e3daa63515823f8a448 | wyłącznie providecommand atlasref, odsyłacz do AA-17, nowa geometria z listingiem |
| AL-18 | ef815633cf3a1f795d912c510fbc8575f21e464d | ef815633cf3a1f795d912c510fbc8575f21e464d | identyczny |
| AL-19 | dd289d5c86452910a89d60ddfbcc558ef6d5be85 | cef5c97b554ec0c0b297f80b5aa7ceeaa044000b | wyłącznie providecommand atlasref i dwa odsyłacze do AA-17 |
| AL-20 | 8d585c7f4c208990ad5f82222cc47f586144c138 | 9a14c0a34d351229b477a5e871d2e511139c1cf4 | wyłącznie providecommand atlasref i odsyłacz do AA-17 |

Raporty: re_audit_from_ch12/17_iteration_02_2026-11-22.md, 18_iteration_02_2026-11-22.md, 19_iteration_04_2026-11-22.md, 20_iteration_02_2026-11-22.md. Historyczne dwa odczyty zachowane jako dowody niezmienionych jednostek, nie jako formalne nowe E3/DG-01. Sprawdzono rzeczywiste deklaracje AA-17 (b15987f20c458a3c1ac64ba62edd548f10af2563): aa:tw:pid-structure i aa:tw:smith-normal-form istnieją; zakres odpowiednio skończenie generowane moduły nad PID oraz macierze nad PID, efektywna procedura dla dziedziny euklidesowej. AL-14 bee81195df7b4f31eac0b4a1c75628bf0e68d3d7, AL-16 f69eea630279c7d78d4b85dea9e5fe9293f66d22: sprawdzono hipotezy i treść używanych twierdzeń o rzutach, stabilizacji jąder, rozkładzie pierwotnym, Cayleyu–Hamiltonie, kryterium diagonalizacji, przestrzeni cyklicznej i minimalnym wielomianie wektora.

## AL-17 — pełny odczyt naprawczy
Blob po naprawie 5c175e72b264b00124b370fb703c6626f6e80abf, commit 2a6999d757351311763ce982569ff54a7c850c2e. Pięć lokalnych jednostek:
- def:lin17-jordan-block: jawne działanie na bazie i dowód dokładnego indeksu nilpotentności, również s=1.
- prz:lin17-nilpotent-blocks: wyznacznik trójkątny, działanie obu macierzy na bazie, zerowanie i niezerowanie potęg, podzielność przez wielomian charakterystyczny.
- prz:lin17-kernel-sizes: jawna różnica d4-d3=0 wyklucza większe bloki.
- prz:lin17-same-char: działanie nilpotentnych części na bazie i uzasadnienie dokładnego wykładnika minimalnego.
- geometria bloku Jordana: określono ciało R, t i n, wyprowadzono wzór dwumianowy również dla n=0, wielomian charakterystyczny i jądro A_t-I, odróżniono przestrzeń własną A_t od A_t^n, podano parametry z listingu. Kod identyczny.
Pozostałe dowody sprawdzone: stabilizacja filtracji, niezależność łańcucha, indukcja na im N i dopełnienie ker N, różnice wymiarów, rozkład na uogólnione przestrzenie własne, równoważność rozkładania wielomianów, jednoznaczność z szeregu geometrycznego, NWW i odczytywanie postaci Jordana. Uwzględniono wymiar zero i dowolną charakterystykę. 7 dowodów, 4 bloki przykładów, uwaga i listing. Zmienione jednostki 0/2; wcześniejsze dowody zachowane dla pozostałego zakresu.

## AL-18 — pełny odczyt naprawczy
Blob po naprawie 5585eb9cacb929cdb2e8aefc8469a94d7a3e7472, commit 813da54f7bfac59543a470c250741fb0c7bb9701. Sześć lokalnych zamian:
- prz:lin18-projector-polynomial: zastosowanie kryterium AL-17 do bloków i jawny rachunek (T-I)^2, kongruencje nad Q oraz suma rzutów.
- prz:lin18-chevalley-example: mnożenie SN=NS, nilpotentność i jednoznaczność.
- cor:lin18-powers-inverse: konwencja lambda^0=1 także gdy j=k>0 i lambda=0.
- thm:lin18-analytic-calculus: jednoznaczne sformułowanie współczynników funkcji stałej 1.
- thm:lin18-exponential: jawna zupełność skończenie wymiarowej przestrzeni endomorfizmów w normie operatorowej.
Pozostałe argumenty: Bezout i kongruencje, niezależność rzutów od reprezentanta, jednoznaczność S,N przez sumy proste przestrzeni własnych (AL-16 definiuje E_gen także poza widmem), współczynniki Hassego w dowolnej charakterystyce, podstawienie nilpotentne, dwustronna odwrotność, mnożenie obciętych szeregów Taylora, odwrotność na otoczeniu widma, przegrupowanie wykładniczej oraz obliczenie rozwiązania ODE. 6 dowodów i 4 bloki przykładów. Zmienione jednostki 0/2; wcześniejszy zakres zachowany. Wynik AL-17 użyty w nowym odsyłaczu AL-18 nie zmienił treści twierdzenia.

## AL-19 i AL-20
Wyłącznie uzgodnienie źródeł i odsyłaczy oraz potwierdzenie zgodności historycznych argumentów przez dokładne porównanie zmian. Nie wykonano pełnego współczesnego odczytu DG-01/E3 ani sceptycznego potwierdzenia tych rozdziałów; nie zaliczono formalnie. Następna iteracja: pełny audyt naprawczy AL-19–20 i pierwsza lokalna stabilizacja AL-17 (zależności sprawdzić ponownie).

## Kontrola strukturalna
Wszystkie 84 etykiety (21/21/20/22) unikalne wewnątrz rozdziałów; poprawne parowanie środowisk, liczby dowodów i przykładów zachowane, listing AL-17 bez zmian. Nie uruchomiono pełnej suity, generatora manifestu, kompilacji, PDF ani listingu. Nie dodano przykładów ani twierdzeń. Formalne E3 i DG-01 pozostają 16/25.
