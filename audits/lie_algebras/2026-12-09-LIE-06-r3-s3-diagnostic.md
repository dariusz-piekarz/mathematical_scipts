# LIE-06 — diagnostyka R3/S3 materiału odebranego (09.12.2026)

Źródło chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex, blob ee6d0d9bab3a6159adfc713b98807fda5e1731a3 na ITER6. Odczyt wszystkich 170 wierszy treści (171 elementów po podziale po LF z końcowym pustym elementem). Historyczne E3 i DG-01 potwierdzone w obu rejestrach na tym blobie; raport 2026-12-08-LIE-06-skeptical-theory-review.md, odbiór techniczny 2026-12-08-LIE-05-09-technical-acceptance.md, CI 48105326553 PASS, PDF fizyczne 43–47, artefakt 16187804496. Stosować AGENTS §5.1, bez powtarzania odebranych dowodów i rachunków.

| Jednostka / wiersze | R3 | S3 | Defekt i zamierzony zakres lokalnej naprawy |
|---|---|---|---|
| Motywacja 5 | PASS | PASS | Rozróżnienie konieczności relacji od prezentacji. |
| Kontekst rozdziału 7 | PASS | defekt | Określić h*=Hom_K(h,K), Phi, g_alpha i realizację Phi→V; obrazy Q/Z w K i R, r i znaczenie bazy uporządkowanej. |
| aa:lem:lie-simple-root-basis 11–17 | PASS | defekt | Baza modelu rzeczywistego i odpowiadające korzenie, indeksy i=1,...,r, beta∈Phi; h_i i t_alpha z trójki, izomorfizm h→h* przez ograniczenie formy Killinga; zapis sum i przenoszenie współrzędnych całkowitych. |
| aa:def:lie-positive-height 19–22 | PASS | defekt | Jawne Phi, beta∈Phi, zakres współczynników i indeksów, Phi+/Phi−, ht:Phi→Z; znaki dotyczą Z, nie porządku K. |
| aa:lem:lie-root-descent 24–34 | PASS | defekt | Delta jako uporządkowana baza, Phi+ i ht względem niej, zbiór korzeni prostych w różnicy zbiorów; i∈{1,...,r}, b jako całkowita wartość i nieproporcjonalność nad K. |
| aa:tw:lie-triangular-decomposition 36–50 | PASS | defekt | Przestrzenie nad K, Phi± i g_alpha, N_k dla całkowitych k≥1, i,j, indeksy szeregów; l podalgebra i jej szereg pochodny. |
| Rysunek rozkładu 52–65 | PASS | PASS | Wyraźnie liniowy rozkład, nie rozkład na ideały; odsyła do bezpośrednio poprzedzającego kontekstu. |
| Wybór generatorów 69 | PASS | defekt | Dla i=1,...,r, jawne h_i i zależność f_i od e_i, niezerowość f_i. |
| aa:tw:lie-simple-generators 71–79 | PASS | defekt | Kwantyfikacja wyboru generatorów, znaczenie generowania jako podalgebry nad K, jawne Phi+ i beta∈Phi+, indeks i i podalgebra u⊂g. |
| aa:tw:lie-serre-necessary 83–108 | PASS | defekt | h_i,e_i,f_i dla 1≤i≤r; a_ij jako liczba całkowita identyfikowana z obrazem w K, a_ij≤0 dla i≠j przed użyciem wykładnika; delta_ij i potęga zerowa ad, zakres i,j w pierwszych relacjach i ostatniej tezie. Hipotezy już implikują całkowitość i znak, więc nie brakuje nowej matematycznej hipotezy. Przypadek r=1 jest pusty. |
| Uwaga o prezentacji 110–112 | PASS | defekt | Warunkowa konstrukcja przez iloraz wolnej algebry Liego i homomorfizm określony obrazami generatorów (własność uniwersalna), wyraźnie bez twierdzenia o zupełności relacji. |
| aa:lem:lie-ideal-weight-components 116–131 | PASS | defekt | Phi⊂h*, lambda,mu jako funkcjonały, zerowy przypadek g=0 na początku, ad_t∈End_K(g), I=id_g, P_lambda dla lambda∈Phi∪{0}, puste iloczyny; typ rzutów. |
| aa:tw:lie-dynkin-components 133–154 | PASS | defekt | I_1,...,I_s jako podział {1,...,r}, ell=1,...,s, Phi_ell przez współczynniki w bazie, h_i i g_ell nad K; ustalić trójki, kappa, a_ij, t_alpha, zakresy indeksów; przy zmianie znaku zmienić nazwę beta, przy zejściu wybrane n_i>0 wymusza pozostanie w podporze. |
| aa:prz:lie-serre-sl3 157–168 | PASS | defekt | g=sl3(K), h diagonalne śladu zero, E_ij∈M_3(K) i zakres 1≤i,j≤3, wybrana baza Delta, n±, delta_jk; nie zmieniać obliczeń ani wniosku. |
| Zakończenie 170 | PASS | PASS | Wyraźnie odróżnia relacje konieczne od pełnej prezentacji. |

15 jednostek diagnostycznych; R3 15/15 bez stwierdzonych brakujących hipotez, S3 3/15 bez defektów, 12/15 wymagających doprecyzowania. DK-01 pozostaje otwarta. Zależności historyczne LIE-01–05 mają nowe bloby po naprawach R3/S3; konkretne zastosowania należy uzgodnić przy rewalidacji, bez zmieniania historycznych dependency_blobs. Nie zmieniano TeX, manifestu, rejestrów, nie uruchamiano CI/PDF ani P2. Następnie naprawy i pojedynczy lokalny odczyt zmienionych jednostek.
