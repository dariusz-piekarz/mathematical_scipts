# DA-13 — pierwsza stabilizacja po naprawie R3/S3

Punkt kontrolny ITER6 56c11d9fa74e8ebabb1c258eb6615089236b2170. Źródło 2b960ffc91f2c8053b036f096ecc952dd4e25b9f; identyczne z wersją naprawczą. Odczyt zmienionych jednostek wykonany na źródle; bez ponawiania historycznych rachunków. Nie zmieniano TeX.

| Jednostka | R3 | S3 | Uzasadnienie pierwszego odczytu |
|---|---|---|---|
| Wstęp, K⟨a⟩ | PASS | PASS | L/K i rodzina indeksowana ustalone przed użyciem; generowanie przez wszystkie pochodne daje podciało różniczkowe; dla pustej rodziny K. |
| da:thm:diff-algebraic-finite-trdeg, dowód | PASS | PASS | Wybór P minimalnego rzędu i stopnia zapewnia niezerowy obraz współczynnika wiodącego oraz separantu, także dla r=0. Q jest zwykłym wielomianem w r+1 zmiennych; F zawiera S(b), Q(b,...,D^r b), a S(b)≠0 daje D^{r+1}b∈F. D zachowuje K i wszystkie generatory F, więc F=K⟨b⟩. |
| da:def:kolchin-dimension-function | PASS | PASS | m∈N_0, L^0={()}; generowanie pustą rodziną nad K daje K, stopień przestępności K/K=0. Każda filtracja rośnie i ma sumę E, niezależnie od m. |
| da:thm:kolchin-filtration-comparison, teza i dowód | PASS | PASS | Wspólne L, długości m,k, s,t nieujemne. Dla k=0 pierwsza inkluzja z s=0; dla m=0 wszystkie b_i∈K, można wybrać s_i=0. Gdy oba układy generują E=K i jeden jest pusty, obie inkluzje zachodzą z przesunięciami 0. D(E_j(a))⊂E_{j+1}(a) również dla pustego a. Dla niepustego b maksimum skończonej niepustej rodziny istnieje; indukcja i monotoniczność stopnia przestępności dają tezę. |
| da:thm:kolchin-differential-trdeg, dowód | PASS | PASS | Rodzina C może być pusta, wtedy F(C)=F; E algebraiczne nad F(C) i trdeg_F E≤|C|. Dla dowolnej bazy B o k elementach, przy k=0 F_j=K; przy N=0 warunki dla Dc_ν są puste. Istnienie s wynika ze skończoności rodzin; oszacowanie h_a(r)≤k(s+r+1)+N i granica dają d≤k, także dla k=0. |
| da:thm:kolchin-prime-realization-invariance, teza i dowód | PASS | PASS | R, ev_a, ev_b i r∈N_0 jawne; wspólne jądro jest właściwe pierwsze różniczkowe. Indukowane zanurzenia ilorazu dają po przejściu do ułamków f_a i f_b. Złożenie f_b∘f_a^{-1} zachowuje K i pochodne, więc daje izomorfizmy filtracji. |
| da:ex:diff-algebraic-rational | PASS | PASS | y i y'=Dy formalne w K{y}, ewaluacja do E=Q(t). Derywacja Dt=t², równanie (y'−y²)(t)=0; wcześniejszy rachunek D^jt=j!t^{j+1} zachowany; nie powtarzano obliczeń bez zmiany danych. |

PASS powyżej dotyczy pierwszego odczytu zmienionych jednostek, nie formalnego odbioru rozdziału. Teoria 6/6, przykład 1/1. Zachowane 4/8 dowodów i 4/5 przykładów według wcześniejszego porównania, bez nowej pełnej kontroli tych jednostek.

## Zależności

DA-01 88b323410312d10d60d9fd39bf99ce2b6f4002b7: definicja rozszerzenia różniczkowego zgodna. DA-02 70b4f9096006590df3196ad5151792cabf5f5bb6: własność uniwersalna dla pierścienia różniczkowego i ewaluacji. DA-10 229900dd337ee902eab58ceb6a691c7e476d272a: wzór separantu przy różniczkowaniu zgodny z użyciem w dowodzie kryterium. DA-12 e406b578c81391f2b2bf1f3bd7f7bb39e654c82f: realizacja pierwszego ideału przez ciało ułamków zgodna z użyciem. DA-14 91ce6f379ea10f60b679b69cd49bfe84805edc3e: użycie wzoru na wielomian jednej derywacji nie zmienia się; dla wielu derywacji osobna definicja i zakres, nie automatyczne rozszerzenie na puste układy. Zależności pozostają na wcześniejszych blobach; ich własne naprawy DK-01 nie są zamknięte i po zmianie wymagają oceny wpływu.

Nie zlecano CI, nie generowano manifestu ani nie zmieniano formalnych rejestrów. Brak lokalnego checkoutu, odczyt przez API; nie deklaruje się wykonania CLI. Następnie drugi czysty odczyt zmienionej teorii; później sceptyczny odbiór teorii i przykładu. Formalne DK-01/DG-01/E3 oraz odbiór techniczny otwarte.
