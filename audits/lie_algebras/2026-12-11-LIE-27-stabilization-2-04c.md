# LIE-27 — druga stabilizacja, grupa 4/5, partia 3 (11.12.2026)

LIE-owner; migawka 278112f6c9bffcc9c488977a90b432fbcf56ef72; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex, blob 529363acdb346e009dc490e226074c33fd4d2047 bez zmian. Odrębny odczyt 3816–4136 (321 wierszy, 3 dowody, 10 jednostek według stabilization-1-04c). Plan lokalny i zasady AGENTS sprawdzono, standardy, plan globalny, inwentaryzacja i rejestry szczegółowości/przykładów zgodne po blobach z poprzednią partią.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| 3816–3841, inwersje i rodziny znaków | PASS | PASS | Jawna konwencja w^{-1}, zgodność z dowodem długości, typy r_S i sigma_S, identyfikacja podzbiorów z rodzinami znaków, przypadek pusty. |
| 3842–3858, teza o znakach | PASS | PASS | Jednoznaczność T dotyczy reguły znaków, nie wartości sumy; warunek T pustego i formuła dla r_{I(w)}. |
| 3859–3893, działanie Weyla | PASS | PASS | Permutacja par przeciwległych korzeni, iniekcja na dodatnich i surjekcja przez skończoność; podstawienie do sumy, zgodność znaku i I(w). |
| 3895–3912, teza o krotnościach | PASS | PASS | Ustalona dominująca waga całkowita, zakres k, xi w h*, warunek skalara i jednoznaczność w. |
| 3913–4083, rozkład składowych | PASS | PASS | Baza potęgi zewnętrznej z jednowymiarowych ujemnych przestrzeni korzeniowych, k=0,N, addytywność wag i suma prosta, dla każdego S dokładnie jedna potencjalna waga mu; całkowitość xi wynika z niezerowości. |
| 3913–4083, reprezentant dominujący i norma | PASS | PASS | nu=lambda+rho ściśle dominująca; równość norm dla rzeczywistych wag wynika z Casimira. Dominujący reprezentant y istnieje bez założenia regularności. Niezmienniczość wag i normy; delta=nu-y należy do Q_+. |
| 3913–4083, równość i jednoznaczność | PASS | PASS | Dodatniość parowania nu+y z każdym korzeniem prostym wyklucza niezerową delta. Dwa składniki w Q_+ muszą osobno znikać; suma dodatnich korzeni zerowa tylko dla pustego T. S=I(w), mu=w lambda; trywialny stabilizator regularnej nu gwarantuje jednoznaczność w. |
| 3913–4083, istnienie i krotność | PASS | PASS | Niezmienniczość krotności wagi w lambda i jednowymiarowość wagi najwyższej; S=I(w) daje właściwy stopień i wagę przesuniętą. Każda niezerowa para musi być identyczna, zatem brak innych składników. Uwzględniono także xi spoza P. |
| 4085–4123, ilorazy i augmentacja | PASS | PASS | Krotności z dokładnej projekcji Casimira, niezmienniczość c przy działaniu przesuniętym, jedyny element długości zero; B_0 izomorficzny z M(lambda). Surjektywność augmentacji, prostota celu i jedyny największy właściwy podmoduł R(lambda). |
| 4125–4136, dalszy zakres | PASS | PASS | Nie wyciąga się rozkładu prostego z filtracji; rozszczepienie, niezerowość składowych różniczki i zgodność znaków pozostają do wykazania. |

Brak nowych defektów R3/S3 i koniecznych zmian. 11/11 różnych jawnych celów ref (6 lokalnych, 5 zewnętrznych); odczytano sformułowania oraz sprawdzono właściwe fragmenty dowodów lokalnych dotyczące liczby inwersji i niezmienniczości formy. 3/3 bloby zależności zgodne z pierwszą stabilizacją: LIE-10 6acaf291bdbf941ce699c1afdfc920d43e271e8f, LIE-12 9bc75d67cb910f72920df49aa20a638275be8075, LIE-14 9701535887b55b1c76f65f20bda54bd4ddfcb965. Kontrola statyczna JS: 5565 wierszy wraz z końcowym pustym, 56/56 unikatowych etykiet, 50 dowodów całości, 3 dowody partii, stos środowisk i bilans klamer partii PASS.

Druga stabilizacja: 3/5 grup zamknięte, grupa 4: 8/23 dowodów, całość 34/50 dowodów, odczyt do 4136/5565, pełne rundy 1/2. Bez aktywacji, nowych przykładów i zmian formalnych rejestrów; sceptyczny odbiór, resolver, archiwa, CLI, P2, CI/PDF otwarte. Następnie grupa 4 partia 4 — powiązanie wag całkowitych, własności filtracji Verma i ograniczone moduły projektywne (3 dowody; 4138–4436).
