# AT-17 — zakończenie pierwszego odczytu naprawczego (2026-12-06)

Faza: repair_review; clean: false (wprowadzono poprawki); blob: 2e1f8c9ffa9435594031a137c3e4d44f99d71a70. Nie jest to zaliczenie stabilizacji 1/2 ani formalne nadanie E3/DG-01.

## Zakres zmian i kontroli
- 2c5c23f4: niezależność ściągnięcia od parametrów rurki i metryki; względny iloczyn kapowy, całkowita klasa Thoma, torsja i konwencja znaku AT-11. Usunięto przejściowy duplikat źródła.
- 4c96135d, 385c7e22: skończony etap przestrzeni Thoma, względna perturbacja i kontrola nowych zer, homotopia do lokalnego modelu liniowego, porównanie klasyfikacji wiązek, stabilizacja i dodawanie.
- 8cb6dcaa: izotopia po stabilizacji z obrotem zachowującym orientację; osadzenie kobordyzmu z kołnierzami produktowymi, orientacje brzegowe i wspólna podpora ściągnięcia.
- 05a936f3: dowód twierdzenia o zerach przekroju przez cofnięcie względnej klasy Thoma, jednoznaczność normalizacji włóknowej, relacja równoważności kobordyzmu, zgodność produktu i orientacji, niezmienniczość liczb charakterystycznych, korekta odsyłacza torus–butelka Kleina z DG-03 do DG-19.

## E3 — kontrola przykładów w pierwszym odczycie
8 bloków: stopień S1 (znaki, puste włókno), włókno Hopfa (stabilizacja z AT-16), zera przekroju liniowego (trywialność wiązki orientowanej), grupy w niskich wymiarach (parowanie punktów, okręgi, ciała z uchwytami), torus i butelka Kleina (brzegi wiązek dysków i abelianizacje), RP2 (w1^2=w2=t^2), RP2×RP2 (w2^2=w4=a²b²), RP4 w porównaniu z produktem (w2=0, w4=t^4, niezależność klas). Rachunki zgodne; w przykładzie torusa poprawiono odsyłacz. Nie dodano przykładów. Nie wykonano odbioru wizualnego PDF ani niezależnego uruchomienia interaktywnego listingu w tej iteracji.

## Kontrola techniczna
Ponowny odczyt blobu 2e1f8c9f: 12 bloków dowodowych, 8 przykładów, 18 unikatowych etykiet, brak nierozwiązanych lokalnych ref/eqref, zgodne liczności środowisk. Kontrola odsyłaczy między tomami, kompilacja najnowszego źródła i odbiór PDF wymagają jeszcze potwierdzenia. CI AT-17–18 dla 385c7e22 i 8cb6dcaa zakończony sukcesem; najnowszy run 47633173138 w toku podczas odczytu. Globalny CI 47632677939: 198 błędów i 6 ostrzeżeń; w logu nie wskazano ścieżki AT-17, wykryto m.in. naruszenia terminologiczne w AT-12 i AT-13. Nie naprawiano innych rozdziałów.

## Następny krok
Pierwszy niezależny pełny odczyt stabilizacyjny na aktualnym źródle (1/2), z osobną kontrolą argumentów naprawczych i zależności, następnie 2/2 i sceptyczny odbiór. Nie zmieniano formalnych rejestrów statusów.
