# AL-04 — diagnostyka R3/S3 (09.12.2026)

Właściciel AL-DK01-R3S3-2026-12-09. Rewizja wejściowa fb924e132d1db6a77a662499b9967d5ab8c9cb57; źródło `chapters/pl/linear_algebra/04-macierze-odwzorowan-liniowych-i-zmiana-bazy.tex`, blob `c075855bcf6add675869b2af83c5b8c16e26f6ca`. Pełny ręczny odczyt 1–1265, bez edycji źródła. E3 i DG-01 zgodne z tym blobem według rejestrów E/M odczytanych w inicjalizacji AL (raport AL-01). Bez powtarzania audytów poprawności dowodów; wykonawczy P2 niedostępny.

| ID | Wiersze | Jednostka | R3 | S3 | Zakres naprawy |
|---|---|---|---|---|---|
| AL04-01 | 34–56 | def:lin4-macierz oraz następująca konwencja | PASS | defekt | Macierz zdefiniować jako tablicę z ustalonym rozmiarem (np. rozmiar i rodzina wyrazów); sama rodzina indeksowana pustym zbiorem nie koduje rozmiaru. Jawna reguła równości już wskazuje zamierzone rozróżnienie macierzy 0×n i m×0, więc doprecyzowanie S3, nie zmiana twierdzeń. |
| AL04-02 | 73–112 | prop:lin4-przestrzen-macierzy, dowód 94–106 | PASS | defekt | Ustalić A∈Mat_{m×n}(K) przy rozkładzie oraz λ_ij∈K i zakres obu sum w warunku niezależności; E_ij ma mieć wyraźnie ten sam rozmiar. |
| AL04-03 | 221–241 | def:lin4-macierz-odwzorowania | PASS | defekt | W regule T(b_j)=Σ_i a_ij c_i jawnie ustalić zakres j=1,…,n, również jego pustkę przy n=0. Uzupełnić informację, że współczynniki są jednoznaczne dzięki bazie C; późniejsze twierdzenie dowodzi zgodności współrzędnych. |
| AL04-04 | 502–517 | def:lin4-jednostkowa | PASS | defekt | Jawnie określić I_n∈Mat_{n×n}(K), i,j∈{1,…,n}; n=0 już uwzględniono. |
| AL04-05 | 519–617 | thm:lin4-rachunek-macierzy, dowód 548–600 | PASS | defekt | Ustalić zapis wyrazów A,B,C,A',B',D i zakresy indeksów macierzy wynikowych; w szczególności 1≤i≤m, 1≤ℓ≤q dla łączności. W uzasadnieniu (A(cB))_{ik} wskazać również przemienność mnożenia skalarów, nie tylko rozdzielność. |
| AL04-06 | 683–704 | cor:lin4-kryteria-kolumn, dowód | PASS | defekt | Nazwać a_j∈K^m jako j-tą kolumnę A oraz x=(x_1,…,x_n)^T∈K^n przed testem niezależności; suma po j=1,…,n. |
| AL04-07 | 1004–1026 | cor:lin4-podobienstwo | PASS | defekt | W definicji podobieństwa ustalić n∈N₀, A,A'∈Mat_{n×n}(K) i P∈Mat_{n×n}(K) odwracalną, tak aby wszystkie macierze były nad tym samym ciałem. |
| AL04-08 | 1028–1056 | prz:lin4-podobienstwo | PASS | defekt | Ustalić T:R²→R² jako rzeczywisty endomorfizm przed wzorem i B jako rzeczywistą bazę standardową. |
| AL04-09 | 1058–1077 | rem:lin4-niezmienniki | PASS | defekt | Jawnie odwołać się do oznaczeń A,P,Q z thm:lin4-zmiana-macierzy, ustalić rozmiary i typy izomorfizmów jąder oraz obrazów (x,y∈K^n, Q^{-1} działa na K^m). |
| AL04-10 | 1220–1244 | prz:lin4-rozwiazania-ukladu | PASS | defekt | Jawnie określić A∈Mat_{2×3}(R), b∈R², szukaną kolumnę x∈R³ oraz lokalne ciało R. Parametr t już związany w R. |

Pokrycie: 1–30 wstęp; 31–127 macierze; 128–217 iloczyn z kolumną; 218–410 macierz odwzorowania; 411–618 mnożenie; 619–726 rząd; 727–861 odwracalność; 862–1078 zmiana bazy; 1079–1164 transpozycja; 1165–1245 układy; 1246–1265 podsumowanie. Odczyt obejmuje sformułowania, kontekst, dowody w zakresie kompletności, przykłady, tekst ciągły i podpisy. W pozostałych jednostkach nie stwierdzono defektu R3/S3 w tym odczycie. Zgodne konwencje jawnie ustalone wcześniej nie wymagają mechanicznego powtarzania. 10 zgłoszeń wyłącznie S3, zero R3; otwarte do naprawy, klasyfikacja wstępna do lokalnej rewalidacji. Formalne DK-01 niezamknięte. Bez CI, manifestu i zmian rejestrów.
