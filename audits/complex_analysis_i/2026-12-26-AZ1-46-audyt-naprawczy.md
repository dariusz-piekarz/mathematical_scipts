# AZ1-46 — jeden audyt naprawczy (26.12.2026)

Baza `fbb6548d1055f94c3c749df3d9b5a3e0a0de2a44`, rodzic `59c7249ce2f72e6c6d3209feebf3f48fb98906ee`. Szkic przed naprawami `20a4a484dc478a975ac22abb8c70333ffe2070d9`; po naprawach `6a1ce735cc4dcc955a43515e93f1ad27577a19c7` (1395 wierszy, 53488 bajtów, SHA256 `f21eff79a09ede0ca2015f6f76b170d9703cffaab55c70b46b5a5dba87e41100`). Na bazie odczytano AGENTS, standardy, globalny i lokalny plan, inwentaryzację, rejestry M/E i DK-01, instrukcję pilotażu przyrostowego. Zgodność bieżącego źródła i lokalnego planu potwierdzona także na rodzicu. Zachowano wszystkie równoległe zmiany: kontekstowe akceptacje standardów, test KH, routing CI/testy infrastruktury i test ME-01; nie zmieniają źródeł właścicieli, parsera ani skanera użytego w tym odczycie. Zmienione narzędzia CI będą częścią późniejszego odbioru technicznego; nie wykonywano CI. Wyłączny przydział AZ I: szkic, lokalny plan i raporty AZ1-46.

## Odczyt naprawczy

Sprawdzono 3/3 sekcje, 15/15 jednostek numerowanych (4 definicje, 5 lematów, 4 twierdzenia, 1 stwierdzenie, 1 wniosek), 11/11 dowodów i tekst ciągły. Brak wykrytej sprzeczności głównych twierdzeń, poprawki uzupełniające uzasadnienie, notację i hipotezy; bez rozszerzenia zakresu i bez dodawania nowych przykładów.

| Dowód | Kontrola matematyczna i wynik odczytu |
|---|---|
| Kryterium Carlesona | Pokrycie łukami J_z i składowymi E_t; punkt 0, łuk pełny i łuk długości 1 bez jednego punktu; Tonelli i funkcja maksymalna. Test F_{a,p} ma normę 1; stałe Q ≤ B oraz C ≤ (2+π)²Q z właściwego oszacowania mianownika. Przeniesiono przypadek miary zerowej przed obliczenia. |
| Jednolita stała interpolacji | Banach/Fréchet, surjektywny operator ewaluacji i skalowanie otwartej kuli, w tym zerowe dane. Uczytelniono odsyłacz FA-12. |
| Nieskończony Pick | M=0, M>0 i skończona macierz Picka; przekątna wymusza zerowe dane dla M=0; Montel i jednoczesne warunki dla wszystkich indeksów, podmacierze główne. Dodano jawny odsyłacz do klasy Schura. |
| Separacja iloczynowa | Kontrola obu nierówności logarytmicznych, wyrazu k=j oraz tożsamości 1−ρ². Maksymalne zajęte komórki dyadyczne pokrywają wszystkie indeksy, także w zerze; j_Q ma h>u/2, zaś wszystkie h_k≤u. Stała 2(2+2π)²L; w drugą stronę s>0 i Q skończone dają jednolity dodatni iloczyn. |
| Oszacowania Grama | Konwencja liniowości w pierwszej zmiennej, dokładna macierz i biortogonalność, moduł sumy, jawne sprzężenie na brzegu i norma sum funkcji dualnych. Doprecyzowano zapis macierzy sprzężonej transponowanej i nierówności Cauchy'ego–Schwarza. |
| Twierdzenie interpolacyjne Carlesona | Skończone dzielenie przez B_F, maksimum modułu na dyskach R<1; stała 1/K i pozostałe implikacje. Kongruencja E_n P_n E_n i M²G_n−D_nG_nD_n* daje dodatnią półokreśloność przy M=√(β/α)||w||; w=0 osobno. |
| Oszacowania pochodnych H² | Ortogonalność na okręgu, radialna miara 2r dr, podstawienie t=r² i całkowanie przez części z kontrolą granicy w 0; suma radialna monotoniczna. Pochodna iloczynu i stała 4. Dopisano brakujące szczegóły tego rachunku. |
| Rozkład H¹ | Typy czynników B, S_sigma, O_u i c; Jensen dla probabilistycznego jądra, całkowanie względem drugiej zmiennej przez Tonellego i splotowe jądro; izometria śladu. Uzupełniono oznaczenia, definicję funkcji zewnętrznej i uzasadnienie całkowania. |
| Lemat d-bar | ∂L=−1/z; poprawny znak zespolonego Greena po sprzężeniu; wewnętrzny człon O(ε² log(1/ε²)); wszystkie trzy oszacowania i stała 6√n A_0+4nB_0. Gładkie rozwiązanie z transformacji Cauchy'ego, HB na X bez wymagania domknięcia, dual L¹ bez sprzężenia, zanik współczynników ujemnych. Doprecyzowano konwencję współczynników i śladu L². |
| Twierdzenie o koronie | Dolna stała konieczna. Normalizacja i gładkość w otoczeniu domknięcia; trzy pochodne phi_j, stałe A_0, B_0, antysymetria poprawki, holomorficzność. H² i ślad przez zbieżność L², L∞ z reprezentacji Poissona; Montel dla wszystkich n funkcji i skalowanie. Doprecyzowano, że oszacowanie K(n,δ) wymaga warunku 1 z daną δ, oraz jawnie użyto jednoznaczności granicy śladu. |
| Gęstość charakterów ewaluacji | Podstawowe otoczenia skończone i wspólne ε; niezerowość charakteru daje χ(1)=1, korona rozwiązuje równanie dla f_j−χ(f_j)1, sprzeczność. Rozróżniono dopełnienie domknięcia ewaluacji od dopełnienia samego zbioru. |

W tekście wprowadzającym uporządkowano miary Lebesgue'a, L∞ i ślad f*, przypomniano operator Poissona w §3; zastąpiono „tożsamość” słowem „równość” w rachunku warstwowym. Uściślono istniejący kontrprzykład tekstowy f(z)=1−z (jawna granica 1/f(r) dla r→1), bez dodawania nowych przykładów. Zachowano termin „granica niestyczna”. Nie stwierdzono zasadności poszerzenia treści w tym etapie.

## Właściciele

Ponownie odczytano aktualne rejestry M/E na bazie audytu i sprawdzono istniejące dowody właścicieli na zgodnych blobach; delta na rodzicu niezwiązana z M/E. FA-06/11/12 i ME-12 nadal pending/E0: nie awansowano statusów. Hipotezy używanych wyników sprawdzone jak w partiach 1–3, w tym zespolony Hahn–Banach dla podprzestrzeni niekoniecznie domkniętej oraz dual L¹ dla miary m skończonej.

| Źródło | Blob | M/E |
|---|---|---|
| `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex` | `0d5943891f4f73a96bde6b81d0f84c0c32684ed4` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex` | `d4158fe476e07f3252fc37b62875fd9324c8b03c` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex` | `39f3eac7553a2c262bbd8e58e89503203e320c42` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/27-rodziny-normalne.tex` | `36f80c73dc9607692892084528bd825f78ac022e` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex` | `4211c95875af495a0bc03592668b238388a3c468` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex` | `53b676f0db93df56b9e1a286131d7201f0709a43` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/44-przestrzenie-bergmana-i-jadra.tex` | `5e64d88f902c9bd5b13d2cebc3d66b8cf47e1865` | verified/E3 (blob zgodny) |
| `chapters/pl/complex_analysis_i/45-interpolacja-holomorficzna.tex` | `d54d87f30457db5167f630e0f0b9bee11414b60a` | verified/E3 (blob zgodny) |
| `chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex` | `4979dd42f42c84bc97491a79baff40933fc080a5` | pending/E0 |
| `chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex` | `cb593cb1da27f83de06925d4bd3b02a64386f88d` | pending/E0 |
| `chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex` | `1054d3936c5cb3977bf7075087c242ea97add9e7` | pending/E0 |
| `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex` | `f19810777ce1c0780a1ccb53636b76199a9ffa0f` | pending/E0 |

## Kontrola po naprawach

- 53/53 źródeł i 4/4 narzędzi sprawdzenia zgodnych z bazą. 22/22 etykiety zachowane dokładnie (także kolejność); 31/31 kwalifikowanych, 20/20 lokalnych odsyłaczy rozwiązanych; 0 ostrzeżeń parsera, zrównoważone nawiasy i delimitery, skaner 0 kandydatów, self-test PASS. To kontrole statyczne, nie kompilacja.
- Nie wykonywano odrębnego E3/DG-01 ani DK-01 R3/S3; brak formalnych statusów, nie zmieniono rejestrów i katalogu. Brak CI/PDF na tym etapie zgodnie ze skróconą procedurą. 49/50 rozdziałów aktywnych; szkic AZ1-46 nieaktywny.
- Etap naprawczy zakończony. Następny krok: jeden wspólny E3/DG-01 pełnego AZ1-46 (włączając przykład tekstowy i nienumerowane rachunki); później wspólny R3/S3 i odbiór techniczny.
