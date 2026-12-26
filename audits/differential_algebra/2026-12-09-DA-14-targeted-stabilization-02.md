# DA-14 — drugi czysty odczyt zmienionej teorii i sceptyczny odbiór zmian w przykładach

2026-12-09, DA-owner. Migawka b0c37ea95b314a3b55cd7702d6b0e4671cc61845; szkic d7c10288a5bda04f1e1a708a8e45858a44b5111d (zgodny z planem i pierwszym lokalnym odczytem w 2026-12-09-DA-14-local-revalidation-dependencies-01.md, blob raportu 1975cb034c62e1602e170b005384a595d0e3d0c4). Historyczny odebrany zakres: 91ce6f379ea10f60b679b69cd49bfe84805edc3e. Nie ponawiano rachunków, testów historycznych ani odbioru niezmienionych jednostek. Odczyt ręczny na przypiętej migawce, bez wykonawczego resolvera.

## Druga stabilizacja — zmieniona teoria i tekst ciągły

| Jednostka | R3 | S3 | Niezależny odczyt zakresu zmian |
|---|---|---|---|
| da:def:partial-differential-field | PASS | PASS | Derywacje są uporządkowaną rodziną, nie zbiorem różnych funkcji; zerowe i powtarzające się derywacje dozwolone. Ograniczenia na K nie narzucają równości przedłużeń. Charakterystyka zero i s>=1 jawne. |
| da:thm:partial-polynomial-universal | PASS | PASS | Wszystkie zmienne formalne są określone przez parę indeksów; ewaluacja R→E zachowuje K i derywacje. Wzór współczynnikowy jest skończony, komutator jest derywacją i znika na generatorach. |
| da:lem:partial-dickson | PASS | PASS | Minimalność oznacza minimalność w B, nie istnienie jednego najmniejszego elementu; pusty B nie wymaga wyboru. Argument podciągów wykorzystuje skończone s. |
| da:def:partial-reduced | PASS | PASS | Redukcja zerowego f określona oddzielnie; dla f niezerowego stopień w nieobecnej zmiennej wynosi zero. Właściwy ideał nie zawiera niezerowego elementu K, więc zbiór charakterystyczny ma prawidłowy typ. |
| da:thm:partial-characteristic-existence | PASS | PASS | Ścisły wzrost rang nie jest sam w sobie argumentem skończoności; wzajemna redukcja zakazuje powtarzających się liderów i porównywalnych wielowskaźników w ustalonej rodzinie; kończy Dickson. |
| da:lem:partial-separant | PASS | PASS | Nieprzynależność I_A,S_A do ideału zależy od charakterystyczności; wzór dla D^gamma A nie wymaga tej hipotezy. Indukcja dla gamma>0 korzysta z rankingu, a nie pierwszości ideału. |
| da:thm:partial-parametric-jets | PASS | PASS | Wykluczone indeksy to całe stożki, łącznie z liderami. Pierwszość jądra i niezerowość obrazów współczynników umożliwiają podzielenie w E; wszystkie wcześniejsze zmienne mają rząd <=r. |
| da:thm:partial-kolchin-polynomial | PASS | PASS | H pusty ma mu_H=0; L_i pusty daje pełny wkład. Ostateczna równość, a nie dla każdego r; wielomian zerowy obejmuje przypadek a algebraicznego nad K i jego pochodnych w algebraicznym rozszerzeniu, gdy h_a=0. |
| da:thm:partial-differential-dimension | PASS | PASS | Jawne h_b(r) nie wymaga k=m. Wybór wspólnego t dla skończonego b jest możliwy dzięki filtracji; oszacowanie przez h_a(r+t) nie zależy od niższych współczynników. Pusta rodzina i d=0 dopuszczone; nieskończoną rodzinę wyklucza skończona podrodzina długości d+1. |
| Tekst ciągły: ideał różniczkowy | PASS | PASS | S pusty generuje zero; domknięcie na wszystkie D_j wynika z komutowania i Leibniza, jądro ewaluacji do ciała jest właściwe pierwsze. |
| Tekst ciągły: porządek i ranga | PASS | PASS | Ranking według (rząd,i,wielowskaźnik) jest zachowany przez dodanie wspólnego wielowskaźnika; ograniczenie rzędu daje skończony zbiór poprzedników. |
| Tekst ciągły: filtracja | PASS | PASS | E/K i a∈E^m wiążą wszystkie symbole; generowanie wewnątrz E, r∈N_0, L_i z liderów, również dla pustego zbioru charakterystycznego. |
| Tekst ciągły: granice zakresu | PASS | PASS | Po przykładach następuje jawny powrót do ogólnego kontekstu; s=1 odzyskuje DA-13, bez bezpodstawnego rozszerzenia wniosku o zwykłym trdeg. |

Drugi czysty odczyt 13/13 grup teorii i tekstu ciągłego, bez zmiany TeX. Sceptyczny odczyt zmienionej teorii pozostaje odrębnym etapem.

## Sceptyczny odbiór zmian opisowych w przykładach

| Jednostka | Kontrola granic nowego sformułowania | Wynik |
|---|---|---|
| da:ex:partial-one-equation | D_1,D_2 zerowe na Q, nie oznacza to obu zerowych na R i E. Ewaluacja jest złożeniem rzutowania i zanurzenia; typ i jądro są zgodne z dawnym dowodem. | PASS R3/S3 |
| da:ex:partial-two-cones | Dziedziczone są K, Delta, R i notacja, ale ideał jest ustalony od nowa; nie dziedziczy się poprzedniego ilorazu ani jego ciała ułamków. Ewaluacja do nowego ilorazu ułamkowego ma właściwe jądro. | PASS R3/S3 |
| da:ex:partial-incompatible-equations | Formalna przestępna t zapewnia sens d/dt na Q(t). D_2=0 na K nie jest dodatkowym ograniczeniem na całe rozszerzenie. Ideał zawiera oba wielomiany, a ewaluacja rozwiązania zachowuje jedynkę. | PASS R3/S3 |

Trzy bloki przykładów bajtowo identyczne z wersją 48735361d8f0dd686cf782cb03b7d4f42fb6ab17 odczytaną w pierwszej rewalidacji; nie zmieniono wcześniejszych rachunków. Odbiór 1+1 zmienionych sformułowań 3/3 zamknięty. Historyczne rachunki 3/3 zachowane, nie odtwarzano obliczeń ani testów JS.

## Kontrola zależności i struktury

Drzewo aktualnej migawki nieobcięte; aktywne bloby DA-01 dfeac4c82e94cd144174d2f59a5c6f4cdd378ff0, DA-02 d6e54d234be6b40d971b64cdc09662ce69fe6ed6, DA-10 8dd3d9ad536941c2a633e160271c5019ab6e0885, DA-13 2b960ffc91f2c8053b036f096ecc952dd4e25b9f dokładnie zgodne z poprzednim uzgodnieniem. Nie powtarzano jego odczytów. Porównanie list etykiet: 13/13 zachowanych, bez zmian kolejności. Nie nadano formalnego E3/DG-01/DK-01; szkic nieaktywny, manifesty i rejestry bez zmian, bez dodatkowego CI. Otwarte pozostają sceptyczny odbiór zmienionej teorii, kanoniczna własność lematu Dicksona, resolver i techniczne bramki DA. Następnie sceptyczny odbiór wyłącznie zmienionej teorii i rozliczenie pokrycia DK-01.
