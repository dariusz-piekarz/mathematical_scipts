# AL-02 — diagnostyka R3/S3 (09.12.2026)

Właściciel AL-DK01-R3S3-2026-12-09. Rewizja wejściowa c4daf2f1ae1a6069029125ea3fb56a82b3cc7cd0; źródło `chapters/pl/linear_algebra/02-wymiar-sumy-proste-i-przestrzenie-ilorazowe.tex`, blob `1c73ece0e8677c04b029b49effb15c2ee9608454`. Pełny ręczny odczyt 1–1185, bez edycji źródła. E3 i DG-01 zgodne z tym blobem według rejestrów E/M odczytanych w inicjalizacji AL (raport AL-01). Nie powtarzano audytów poprawności dowodów; wykonawczy P2 niedostępny.

| ID | Wiersze | Jednostka | R3 | S3 | Zakres naprawy |
|---|---|---|---|---|---|
| AL02-01 | 27–37 | sumy kardynalne we wstępie | PASS | defekt | Ustalić I jako zbiór, a przy sumie wymiarów wskazać rodzinę podprzestrzeni (U_i) nad tym samym K; kontekst K obecnie wprowadzono dopiero w wierszach 39–43. |
| AL02-02 | 55–69 | lem:lin2-nosnik | PASS | defekt | Przed definicją nośnika określić a_b∈K dla b∈B oraz sumę po skończonym nośniku; odwołanie do wcześniejszego twierdzenia jest obecnie dopiero w dowodzie. |
| AL02-03 | 331–349 | prz:lin2-suma-prostych | PASS | defekt | Jawnie wskazać lokalne K=R dla wszystkich U,W,Z i a,b∈R; wszystkie rozpiętości i wymiary są rzeczywiste. |
| AL02-04 | 441–454 | prz:lin2-plaszczyzny | PASS | defekt | Ustalić lokalne K=R, U,W jako podzbiory R³ w obu opisach, a e_1,e_2,e_3 jako standardową bazę R³. |
| AL02-05 | 484–506 | thm:lin2-kryteria-sumy-prostej | PASS | defekt | W (ii) jednoznaczność odnosi się do całej rodziny (u_i)_{i∈I}, u_i∈U_i dla wszystkich i∈I, nie do samego napisu sumy. W szczególnym przypadku dwóch podprzestrzeni nazwać U,W jako podprzestrzenie V. |
| AL02-06 | 624–670 | thm:lin2-wymiar-sumy-prostej, dowód | PASS | defekt | Przed zgrupowaną sumą wprowadzić skończone F⊆I, G_i⊆J_i i a_{i,j}∈K, wniosek o zerowych współczynnikach ograniczyć do i∈F, j∈G_i. |
| AL02-07 | 757–777 | thm:lin2-struktura-ilorazu | PASS | defekt | Przed wzorami działań podać v,w∈V i a∈K oraz dziedziny działań (V/U)²→V/U i K×(V/U)→V/U. |
| AL02-08 | 823–855 | prz:lin2-warstwy-r2 | PASS | defekt | Ustalić lokalnie K=R, (c,d)∈R² przed porównaniem warstw, a L:R²/U→R przed regułą przyporządkowania. |
| AL02-09 | 992–1074 | thm:lin2-iloraz-dopelnienie, dowód 1029–1045 | PASS | defekt | Wyraźnie przejść do części z AC przed wyborem dowolnego dopełnienia i bazy. Przy teście niezależności ustalić F⊆J skończony oraz a_j∈K. Pierwsza część izomorfizmu dla danego dopełnienia pozostaje bez AC. |
| AL02-10 | 1076–1101 | prz:lin2-dopelnienia | PASS | defekt | Ustalić a,b,x,y∈R oraz lokalne ciało R przed sprawdzaniem niezależności i rozpinania. |

Pokrycie: 1–44 wstęp; 45–242 wymiar kardynalny; 243–456 sumy; 457–707 sumy proste; 708–937 ilorazy; 938–1162 dopełnienia i wymiar; 1163–1185 podsumowanie. Odczyt obejmuje sformułowania, kontekst, dowody w zakresie kompletności, przykłady, tekst ciągły i podpis. W pozostałych jednostkach nie stwierdzono defektu R3/S3 w tym odczycie. Jawne założenia AC i skończone przypadki zachowane, nie dodano hipotez do poprawnych twierdzeń. 10 zgłoszeń wyłącznie S3, zero R3; otwarte do naprawy. Formalne DK-01 niezamknięte. Bez CI, manifestu i zmian rejestrów.
