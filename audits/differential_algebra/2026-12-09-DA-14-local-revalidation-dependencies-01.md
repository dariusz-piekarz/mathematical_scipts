# DA-14 — pierwszy lokalny odczyt po naprawach R3/S3 i zależności

2026-12-09, DA-owner. Migawka odczytu 9f9312e97fb8c8d2e0bb62f6244647665d68ff5f. Szkic poza skryptem: drafts/pl/differential_algebra/14-rownania-rozniczkowe-czastkowe-w-ujeciu-algebraicznym.tex. Historyczny blob 91ce6f379ea10f60b679b69cd49bfe84805edc3e (teoria 2+1 7/7 i przykłady 1+1 3/3); blob po 30 zamianach 48735361d8f0dd686cf782cb03b7d4f42fb6ab17. Odczytano aktualny tekst i diff 79fa2e7a74b18151e894662d91d725541a0838eb oraz historyczne raporty sceptyczne. Wykryto jedno dodatkowe niedookreślenie S3 w dowodzie wymiaru: h_b(r) użyte dla układu b innej długości niż ustalony a. Doprecyzowano dziedzinę indeksów, k>=1, b∈E^k, niezależność różniczkową, definicję h_b(r) oraz t∈N_0. Commit 0acf35852c6c7e5ce0d5dfbe1c0a178c8914661b, blob d7c10288a5bda04f1e1a708a8e45858a44b5111d. Ponownie odczytano wyłącznie zmieniony fragment dowodu po zapisie (wiersze 405–435), nierówność nadal wynika z niezależności i zawierania ciał. Pusty układ nie potrzebuje oszacowania k<=d, gdyż d>=0.

| Jednostka | R3 | S3 | Lokalny odczyt i zachowanie argumentacji |
|---|---|---|---|
| da:def:partial-differential-field | PASS | PASS | Derywacje na K i E mają zgodne ograniczenia; komutowanie daje składanie wielowskaźników, indeks zerowy oznacza identyczność. |
| da:thm:partial-polynomial-universal | PASS | PASS | Niezależne zmienne formalne i skończona suma; przedłużenia wyznaczone przez generatory; komutator zerowy na K i generatorach; ewaluacja unitalna i różniczkowa. |
| da:lem:partial-dickson | PASS | PASS | Minimalność w B i przypadek pusty jawne; dowód podciągami i wyborem minimalnej sumy zachowuje zakres skończonego s. |
| da:def:partial-reduced | PASS | PASS | Typ f, A, indeksów i ideału określony; redukcja w zbiorze oznacza redukcję względem wszystkich elementów, zgodnie z kontekstem i DA-10. |
| da:thm:partial-characteristic-existence | PASS | PASS | Minimalna ranga istnieje; rosnące rangi dają wzajemną redukcję; Dickson i skończona liczba rodzin zapewniają zakończenie, także dla ideału zerowego. |
| da:lem:partial-separant | PASS | PASS | Pierwsza część wymaga zbioru charakterystycznego; druga dla dowolnego niestałego A. Indukcja wykorzystuje wyłącznie ranking i komutujące derywacje. |
| da:thm:partial-parametric-jets | PASS | PASS | Jądro pierwsze; niezerowe I_A,S_A po ewaluacji; poprzednicy lidera nie wykraczają poza r; niezależność dotyczy indeksowanej rodziny. |
| da:thm:partial-kolchin-polynomial | PASS | PASS | Wielomian zerowy dopuszczony; maksimum współrzędnościowe i H pusty zgodne z przecięciami stożków; tożsamość tylko od dostatecznie dużego r. |
| da:thm:partial-differential-dimension | PASS | PASS po doprecyzowaniu | Liczba rodzin wolnych i dowód oszacowania k<=d nadal obowiązują, dla nieskończonej rodziny wystarcza skończona podrodzina; h_b jawnie zdefiniowano. |
| da:ex:partial-one-equation | PASS | PASS | Dane R, Delta i jądro ewaluacji zgodne z historycznym modelem; wyniki i rachunki bez zmian. |
| da:ex:partial-two-cones | PASS | PASS | Dane odziedziczone jawnie, ideał i ciało ułamków jak wcześniej; nie zmieniono modelu ani rachunków. |
| da:ex:partial-incompatible-equations | PASS | PASS | D_2=0 na K, nie na R ani rozszerzeniu; ideał generowany przez oba wielomiany, wcześniejsza sprzeczność nadal wynika z komutowania. |
| Tekst ciągły: ideał różniczkowy | PASS | PASS | Kontekst R i zakres generatorów jawny; D_j D^alpha=D^(alpha+epsilon_j) zapewnia zamknięcie; jądro pierwsze z ewaluacji do ciała. |
| Tekst ciągły: porządek i ranga | PASS | PASS | Ranking według całkowitego rzędu ma skończenie wiele poprzedników i jest zgodny z przesunięciem; stopień dodatni. |
| Tekst ciągły: filtracja | PASS | PASS | Pole generowane wewnątrz E, skończona filtracja i L_i opisane jednoznacznie; char 0 i kolejność zachowane. |
| Tekst ciągły: granice zakresu | PASS | PASS | Powrót do ogólnych ustaleń; s=1 dokładnie odpowiada ostatecznemu wzorowi DA-13; brak nieuprawnionego wniosku dla s>1. |

## Zależności na migawce odczytu

| Rozdział i blob aktywny | Konkretny zakres wykorzystania |
|---|---|
| DA-01 dfeac4c82e94cd144174d2f59a5c6f4cdd378ff0 | aa:def:differential-field: char 0, addytywność i Leibniz dla każdej derywacji; aa:st:differential-field-rules: reguła ilorazu dla pola generowanego i filtracji. |
| DA-02 d6e54d234be6b40d971b64cdc09662ce69fe6ed6 | da:def:differential-ring oraz da:thm:differential-polynomial-universal: wzór współczynnikowy i formalna pochodna; wieloderiwacyjny dowód samodzielnie sprawdza komutator. da:def:differential-ideal i da:thm:differential-ideal-quotient: generowanie, zejście do ilorazu i jądro. da:st:differential-localization: w pierwszych dwóch przykładach dziedzina R/p, S=(R/p) bez zera; zastosowanie osobno do każdej derywacji, komutator znika na dziedzinie i jej ułamkach. |
| DA-10 8dd3d9ad536941c2a633e160271c5019ab6e0885 | da:def:leader-rank-initial: u_A,d_A,I_A,S_A po zastąpieniu zbioru zmiennych i rankingu; da:thm:characteristic-reduced-criterion: odpowiednik, nie przeniesienie dowodu zakończenia dla jednej derywacji. DA-14 sam dowodzi skończoności przez Dicksona. |
| DA-13 2b960ffc91f2c8053b036f096ecc952dd4e25b9f | da:def:differential-transcendence i da:thm:kolchin-ordinary-dimension-polynomial: analogia definicji, zgodność wzoru przy s=1, nie przenoszenie kryterium skończonego zwykłego trdeg na s>1. |

Wszystkie cztery grupy zastosowań uzgodniono ręcznie na aktualnych źródłach aktywnych; nie przeniesiono historycznych hashy zależności ze szkiców. Nie uruchomiono resolvera ani wykonawczych narzędzi pilotażu, brak checkoutu. Nie powtarzano historycznych rachunków ani regresji JS. Pierwszy lokalny odczyt R3/S3 16/16, w tym ponowny odczyt jednego dodatkowo doprecyzowanego fragmentu. Wobec braku formalnych E3/DG-01 dla szkicu zachować wcześniejsze udokumentowane odczyty niezmienionego zakresu, domknąć jeszcze wymagane fazy tylko zmienionych sformułowań/fragmentów (teoria 2+1, przykłady 1+1 w zakresie zmian opisowych), bez ponawiania rachunków. Nie nadano formalnego DK-01/E3/DG-01, nie zmieniono manifestu ani rejestrów i nie aktywowano szkicu.

Otwarte: pełne wyszukanie właściciela Dicksona w aktywnych i archiwalnych źródłach, techniczny PDF DA-01–13, globalna bramka terminologiczna FAIL, odbiór techniczny DA-14. Następnie drugi czysty odczyt zmienionej teorii i sceptyczny odbiór zmienionych sformułowań przykładów (bez rachunków); osobno właściciel Dicksona.
