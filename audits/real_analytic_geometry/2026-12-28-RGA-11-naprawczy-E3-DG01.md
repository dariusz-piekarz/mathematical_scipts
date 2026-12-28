# RGA-11 — recenzja naprawcza i bezpośredni E3/DG-01
Źródło przed recenzją 6f37c2c41cd458402712c837a293190fb2da9fb3; po recenzji 0c0b348b93911ba6b21a839b4a765976d21518f6. Poprawiono termin „rozmaitość otaczająca” zamiast angielskiego wtrącenia. Nie wykryto matematycznej luki wymagającej dalszej naprawy.

1. Równoważność świadectw: przecięcie z małym otwartym semianalitycznym V i względna zwartość w pełnym iloczynie. K=π_N(domknięcia A) zwarty, skończona rodzina mniejszych otoczeń współrzędnych z domknięciami wewnątrz dziedzin map, przeniesienie świadectw dyfeomorfizmem. Ich domknięcia w pełnym M×R^m pozostają w zwartych iloczynach zawartych w dziedzinie mapy, dlatego poza dziedziną mapy kiełki są puste i semianalityczność globalna jest zachowana. Suma skończona; ewentualne zera dla różnych wymiarów.
2. Semianalityczny ⇒ subanalityczny: V o zwartym domknięciu, świadek (S∩V)×{0}; nie użyto błędnej globalnej zwartości S.
3. Operacje dodatnie: wspólne V i niezależne świadectwa; suma przez dopełnienie bloków zerami, przecięcie przez iloczyn nad wspólnym x, zwartość z rzutów domknięć, iloczyn przez permutację. Przypadki pustych rodzin.
4. Jedno świadectwo względnie zwartego S: pokrycie całego domknięcia przez skończenie wiele otoczeń lokalnych, dopełnienie wskazanych bloków zerami i suma skończona; odwrotnie zwartość rzutu domknięcia i lokalne ograniczenie świadka.
5. Domknięcie: dokładnie π(domknięcia A)=domknięcie π(A) dzięki ciągłości i zwartości domknięcia A, nie ogólna równość dla projekcji. Closure A semianalityczne z RGA10. Przecięcie z V⊂U, równoważność względnego domknięcia przy otwartej U.
6. Przeciwobraz analityczny: dobór V o zwartym domknięciu w F^{-1}(U), świadek B przez F×id; domknięcie zawarte w zwartości domknięcie V×π_t(domknięcia A). Wykres analityczny F i ograniczenie do subanalitycznego X.
7. Rzut względnie zwartego subanalitycznego B: jedno względnie zwarte semianalityczne A w większym iloczynie i potraktowanie M oraz reszty jako dwóch czynników; analogicznie drugi rzut.
8. Obrazy analityczne: wykres F|S subanalityczny, jego domknięcie jest zawarte w domknięcie S×F(domknięcie S), zwartość przez ciągłość F na całej rozmaitości. Rzut wykresu.
9. Właściwe/lokalnie ograniczone: proper na S oznacza zwartość w topologii S i przez włączenie w M; mniejsze semianalityczne V o zwartym domknięciu, S_V= S∩F^{-1}(V) względnie zwarty, F(S_V)=F(S)∩V. Wystarczający warunek lokalny słabszy od właściwości.
10. Obrazy wykresów: analityczny jest rzut, niekoniecznie samo f. Brak wymogu ciągłości f w definicji, dlatego używamy właściwego ograniczenia projekcji.
11. Złożenia i przeciwobrazy: C jako przecięcie analitycznych przeciwobrazów dwóch wykresów, właściwe ograniczenie rzutu na M×P; globalna zwartość obu świadectw grafów implikuje lokalną. Przeciwobraz przy względnie zwartym wykresie przez przecięcie z M×B i rzut. Nie zadeklarowano dowolnych złożeń/przeciwobrazów bez ograniczeń.
12. Składowe: skończone semianalityczne składowe świadka A z RGA10, każdy ich rzut spójny i subanalityczny, składowe obrazu są sumami pewnych B_j, skończoność daje względną otwartość. Dowolnie małe U przez ograniczenie świadka; globalna C∩U jako suma B_j, lokalna skończoność w pełnym M. Zwartość domknięcie S daje skończoność globalną. 

E3 – wszystkie trzy przykłady:
- A={0<t<1,x=t²}: względnie zwarty, niedomknięta projekcja, rzut domknięcia [0,1]. Nie wymagamy domknięcia świadka.
- xt=1,t>0,sin t>0: projekcja oscylacyjna sin(1/x)>0; składowe kumulują się w 0 i wykluczają subanalityczność, kontrola t→+∞.
- Osgood F(s,t)=(s,st,st e^t), dysk zwarty: subanalityczny obraz, puste wnętrze przez jednoznaczność w przy u≠0 i punkt przy u=0. Rzekoma niezerowa relacja analityczna G, jednorodny rozkład, przy każdym małym t jednoznaczność szeregu w s, równanie Σ Q_c(t)e^{ct}=0; identyczność w R, wybranie najwyższego c i granica +∞ wykluczają niezerowy Q_c. Dla ustalonego c różne potęgi t^{b+c} dają zero wszystkich współczynników G_k. Sprzeczność. Wykres F|D zwarty semianalityczny, rzut niesemianalityczny. Źródło Bierstone–Milman przykład 2.14 s.15 sprawdzone.

Wynik lokalny: 12 środowisk proof, 3 przykłady pełne; nie założono twierdzenia o dopełnieniu ani stratyfikacji subanalitycznej. Centralny odbiór jeszcze otwarty.
