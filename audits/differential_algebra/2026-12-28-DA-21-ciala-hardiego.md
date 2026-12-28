# DA-21 — ciała Hardiego

Kandydat 176b7c2f388c520d000cd237a8cd5563be6ac347, ścieżka robocza `drafts/pl/differential_algebra/21-ciala-hardiego.tex`. Zależności: DA-20 `9deafb0cc276a490d3605112b82f8e3e912ad094`; DA-01 derywacje i reguły rachunku różniczkowego. Źródła pierwotne: Rosenlicht, *The Rank of a Hardy Field*, Trans. AMS 280 (1983), 659–671; Aschenbrenner–van den Dries–van der Hoeven, *Filling gaps in Hardy fields*, J. reine angew. Math. 815 (2024), 107–172, definicja i kontekst s. 107, DOI 10.1515/crelle-2024-0046. Nie przywołujemy twierdzeń o maksymalnych ciałach jako dowodów elementarnych.

## DG-01 i odczyt naprawczy
- `da:lem:hardy-germ-ring` — domknięcie pierścienia, dobrze określone działanie na wspólnej półprostej, kierunki odwracalności, pochodna z reprezentantów, rozróżnienie C^1→C^0 od derywacji na H.
- `da:lem:hardy-eventual-smoothness` — dwie indukcje: iteracje derywacji pozostają w H oraz H w C^k z ewentualnie zmiennym progiem. Nie utożsamiamy wszystkich skończonych rzędów regularności z jednym reprezentantem C^∞.
- `da:thm:hardy-order-limits` — odwracalność wymusza brak zer od pewnego miejsca, ciągłość wymusza stały znak, porządek całkowity, reguły ciała, pochodna determinuje monotoniczność, granice rozszerzone przez supremum i przypadek nieograniczony.
- `da:cor:hardy-constants` — stałość od pewnego miejsca, oba kierunki H∩R; nie zakładać R⊆H.
- `da:thm:hardy-natural-residue` — skończona granica równoważna ograniczoności, zero równoważne nieskończenie małej wielkości, homomorfizm reszt, znak i jednoznaczność, cztery porównania dominacji. Wszystkie 5/5 nowych dowodów przejrzane, brak otwartych luk.

## E3
4/4 przykładów: R(x) (dobrze określony obraz funkcji wymiernych, różnowartościowość, różniczkowanie); sinus (niezerowy kiełek o dowolnie dalekich zerach, brak odwrotności); R(exp t,t,log t) (dominacja leksykograficzna z trzema przypadkami, niezależność, konstrukcja ułamków, derywacja, izomorfizm grupy wartości); Q(y), y=√2 tanh(√2 t), obliczenie pochodnej, brak relacji algebraicznej przez monotoniczność, ciało stałych Q przez względną pierwszość wielomianów i charakterystykę zero; ciało reszt Q(√2) przez granice ilorazów i identyczność Bézouta. Kontrole wykonywalne 3/3, jedynie skończone przypadki pomocnicze. Nie powtarzają ogólnych dowodów.

## S3/R3
Wszystkie definicje, wyniki, dowody, przykłady i tekst ciągły przejrzane: typy i przedziały funkcji, indywidualne progi, równoważność kiełków, różnica między pochodną funkcji i derywacją ciała, symbol ℓ, grupy wartości, stałe rzeczywiste, przypadki zerowe i niezerowe. Względność porządku względem +∞, ciało reszt może nie zgadzać się z ciałem stałych; nie utożsamiamy H-field z każdym H. 12 etykiet, 15/15 odsyłaczy rozwiązywalnych na dokładnych źródłach, 0 kandydatów notacji. Nieaktywny kandydat; odbiór techniczny po pełnym zakresie DA.

Finite log-dominance check: corrected initial diagnostic window which was not yet asymptotic for the chosen high logarithmic power; used log(t)=100,200,400 (source unchanged), 3/3 tests PASS.
