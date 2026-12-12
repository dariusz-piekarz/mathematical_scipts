# AZ1-23 — pierwsza stabilizacja, partia 1: sekcje 1–2

12.12.2026. Wejście 36835644db0abe105ffd36b94b89a14a6d2ab81f; źródło 0379f9b84596e6fa095772847e70e289735374d1. Odrębny od audytu naprawczego odczyt pełnego wstępu, 7 środowisk teorii i 3 dowodów. Porównano zależności z raportem naprawczym 01: AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf; AZ1-20 1393eb8b87ef2386463e5034baa3a3abf2ec9288; AZ1-21 989ee77f4feaa99b345173c047a2871ef1a37d2b — zgodne. Wszystkie 11 różne kwalifikowane cele obecne.

| Jednostka | R3 | S3 | Wynik odczytu i kontrola |
|---|---|---|---|
| Kontekst i konwencje | PASS | PASS | niepusty ograniczony obszar; zwartość domknięcia i niepusty brzeg; typy H, SH i C(X,R) |
| def:general-dirichlet | PASS | PASS | warunki na wnętrzu i brzegu, jednoznaczność z AZ1-19 |
| def:perron-lower-family | PASS | PASS | ciągłość na domknięciu, SH tylko we wnętrzu, skończone wartości, jawne m_g i M_g |
| lem:perron-family-bounds | PASS | defekt | poprawna stała dolna i mocna zasada maksimum; w części o maksimum dwóch funkcji jawnie ustalono v,w i kwantyfikator brzegowy. Odczyt nieczysty tylko dla tej jednostki |
| def:perron-envelope | PASS | PASS | niepusty ograniczony zbiór wartości, skończone supremum, brak przypisywania wartości na brzegu |
| def:perron-harmonic-lift | PASS | PASS | L_B ma określoną dziedzinę i przeciwdziedzinę, dane na dysku jednostkowym ciągłe, reguła łańcuchowa i zgodność na styku |
| lem:perron-lift | PASS | defekt | porównanie harmoniczne, sklejenie, nierówność średniej dla każdego małego promienia (także na styku), zachowanie danych, monotoniczność. Doprecyzowano zapis domkniętego dysku i wskazano kanoniczną definicję miary okręgu zamiast jej odtwarzania. Odczyt nieczysty tylko dla tej jednostki |
| thm:perron-harmonic | PASS | PASS | oba ciągi należą do rodziny i są monotoniczne, ograniczenie w a wyklucza drugą alternatywę Harnacka, h(a)=P_Ug(a), k>=h i k(a)=h(a), mocna zasada minimum na B, dowolność v i a. Nie użyto ciągłości obwiedni przed dowodem. |

Trzy lokalne korekty bez zmiany tez ani celów istniejących odsyłaczy. Nie zaliczono całej partii jako czystej. Czysty odczyt 1/14 dowodów (twierdzenie o harmoniczności) oraz 5/7 środowisk czystych (4 definicje i 1 twierdzenie), 2 lematy otwarte do jednego celowanego odczytu, wstęp czysty. Zależności i treść dowodu twierdzenia nie zmienione, korekty lematów nie zmieniły ich hipotez, tez ani konstrukcji. Nie ponawiać czystego odczytu twierdzenia z powodu tych zmian. Sekcje 3–5 zachowane bajtowo. Kontrola statyczna 43/43 lokalnych ref, 47 kwalifikowanych wystąpień, 31 celów w całym rozdziale; nie produkcyjny resolver. Następnie jednorazowa kontrola obu poprawionych lematów oraz pierwsza stabilizacja sekcji 3–4. Bez formalnego odbioru.
