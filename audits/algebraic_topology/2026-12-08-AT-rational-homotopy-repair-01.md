# AT — wymierna teoria homotopii: audyt naprawczy 01

Data 08.12.2026. Źródło 9113eca8d4711abba8b03ae3f5ccebc18ffbb30a, blob 19ce79aa11e672d1d6e33e80e9fe8a2227142809. Zakres: całość sekcji 1–3, bez sekcji 4–7. Wynik: wymagane poprawki, zapisane; nie jest to czysty odczyt stabilizacyjny.

| Jednostka | Wynik odczytu i naprawa |
|---|---|
| def:at-rat-equivalence | Doprecyzowano punkt bazowy, wymierny typ skończony, znaczenie iloczynu tensorowego i abelowość wyższych grup; hipoteza n≥2 zachowana. |
| lem:at-rat-divisibility | Definicja skalarów poprawna; dopisano całkowitość mianowników, pełną rozdzielność względem wektorów, przypadki 0 i 1. Obie odwrotności kanonicznego morfizmu sprawdzone. |
| fact:at-rat-localization | FHT 8.6, 9.6–9.7 i 9.8: zweryfikowano tekst numerowanych twierdzeń; 9.7(i) daje parę CW, 9.7(ii) przedłużanie odwzorowań i homotopii. Dopisano uzasadnienie punktowanych klas (punkt bazowy pozostaje w X), jawny typ CW celu i brak potrzeby skończonego typu. |
| thm:at-rat-local-unique | Uzupełniono konstrukcję obu odwrotności i diagram w grupach homotopii przez jawne izomorfizmy i_X,i_Z; udowodniono Q-liniowość homomorfizmu jednoznacznie podzielnych grup. |
| def:at-rat-cdga | Określono Q-liniowość morfizmu, stopień jedynki, znaczenie kohomologii i kocyklu przed użyciem quasi-izomorfizmu. |
| lem:at-rat-coho-product | Uściślono stopnie reprezentantów, przypadek stopnia 0, drugą zmianę reprezentanta, dwuliniowe przedłużenie. |
| def:at-rat-free | Wprowadzono mnożenie w iloczynie tensorowym algebr z gradacją przed pierwszym użyciem; sprawdzono łączność i znaki, wolność ilorazu algebry tensorowej oraz przemienność z gradacją. |
| lem:at-rat-extend-d | Wypisano oba znoszące się współczynniki znakowe; sprawdzono zachowanie ideału relacji w algebrze tensorowej. |
| Konstrukcja P_m | Wskazano własność w stopniu 0, zachowanie ideału relacji i d²=0; wyliczono P_0=Q; zdefiniowano odwzorowanie afiniczne i kompozycję cofnięć na generatorach. |
| def:at-rat-apl | Zdefiniowano sumę prostą po stopniach, operacje i jedynkę; rozpisano zgodność rodziny i kontrawariantność. |
| fact:at-rat-apl-derham | FHT 10.9 i 10.10 zweryfikowane; izomorfizm algebr na kohomologii wynika z quasi-izomorfizmów algebr kołańcuchów, nie utożsamia się iloczynów na poziomie kołańcuchów. |
| def:at-rat-minimal | Uściślono dobry porządek jednorodnej bazy i argument, że minimalność przy V^{<2}=0 pozwala uporządkować według stopni. |

Źródło: Y. Félix, S. Halperin, J.-C. Thomas, Rational Homotopy Theory, GTM 205, 2001, DOI 10.1007/978-1-4613-0105-9; sprawdzony tekst twierdzeń 8.6, 9.6, 9.7, stwierdzenia 9.8 oraz twierdzenia 10.9 i wniosku 10.10 w podglądzie https://djvu.online/file/de1o1UEQ3Qp4m. Nie przypisujemy własnych dowodów twierdzeniom zewnętrznym.

Odczytano bieżące źródła AT-02, AT-03, AT-04, AT-06, AT-08, AT-14; nowe cele odsyłaczy występują w tych plikach. Dotychczasowe cele AT-07 i AT-11 zachowano bez zmian. Bloby odczytanych źródeł: AT-02 8dc1e70c99d47b034fc27f3aadfafbc31463f3d1; AT-03 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1; AT-04 c121a2d27a0a95276f4cfdc0dbe512fd38261c2f; AT-06 e4e8fee73a5edffeaa50fbe308e8e6fb59e60416; AT-08 a0b3aa521a2b6eba7f6ddd57062f4decd47dc606; AT-14 4095949e6a1b0ca77f378a35f3cf016c302a13d6. Kontrola strukturalna: 7 sekcji, 13 dowodów, 7 przykładów, 43 zachowane etykiety, środowiska domknięte. Sekcje 4–7 identyczne bajtowo z wejściem. Nie zweryfikowano wszystkich archiwalnych źródeł i nie uruchomiono CI ani kompilacji. Dalsza kontrola właścicieli, zależności i pozostałych twierdzeń zewnętrznych otwarta. Status: audyt naprawczy 3/7, stabilizacje i odbiór przykładów niezaliczone. Następnie sekcje 4–5.
