# DA-03–04 — rewalidacja pierwszego odczytu stabilizacyjnego

Stan odczytu e213a2761ab863f355c7d9016cfdcfe5326bd81d, naprawy c7746526baba7c24278aae8979fefc0e532fc90f, gałąź da-r3-s3-01-04-repair-20261208. Bloby po naprawach: 01: d6c67347c7ab493655822caf1e7cd093828d1b2e; 02: 2d158d76aa3a9805ba57cb8143b8fefa3232db3b; 03: 20275565c6532d9861c3b3e092364566506fe3b5; 04: b5079b888914b4526208b5773de6aba908306255. Odczytano AGENTS, DK-01, plan i rejestry. Nie przyznano formalnego PASS.

## DA-03 — cztery jednostki

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| tekst o lokalnych logarytmach | PASS lokalny | PASS lokalny | wspólne otoczenie reprezentantów, dysk bez zer i biegunów, lokalne gałęzie |
| wstęp schodzenia | PASS lokalny | PASS lokalny | ograniczenie do skończonego algebraicznego i dwóch kroków bez nowych stałych |
| aa:tw:liouville-elementary-integration | PASS lokalny | PASS lokalny | jawny wybór w_j również przy trywialnym kroku, E_j=E_{j-1}(w_j); n=0 i r=0 |
| aa:prz:liouville-new-constants | PASS lokalny | PASS lokalny | P=t-x nie należy do K, a DP=0 |

4/4 lokalnie czyste. DA-03 bez zmiany źródła; razem z poprzednimi 8/12 pokrycie lokalnej pierwszej stabilizacji dodatkowej partii 12/12, z zastrzeżeniem rewalidacji zależności.

## DA-04 — 15 jednostek

| Jednostka | R3 | S3 | Ustalenie |
|---|---|---|---|
| wstęp | PASS lokalny | PASS lokalny | f∈K, char 0, stałe |
| lokalna interpretacja | defekt szczegółowości | defekt | jawnie wybór punktu regularnego dla wzoru oraz powiązanie kolejnych zarodków z definicją rozszerzenia elementarnego |
| aa:def:hyperexponential | PASS lokalny | PASS lokalny | t∈L×, F⊂L różniczkowe, Dt/t∈F |
| aa:lem:exp-polynomial-constant-field | PASS lokalny | PASS lokalny | K_0 w zarodkach, p niestały, rozkład funkcji wymiernej, norma i stopień d, N=0 |
| aa:tw:laurent-hyperexp-criterion | defekt szczegółowości | PASS lokalny | dostateczność: jawnie postać Liouville'a w K_0(t) po dodaniu części dokładnej, nie samo stwierdzenie elementarności s_0 nad K_0 |
| aa:prz:hyperexp-positive-controls | PASS lokalny | PASS lokalny | lokalne wykładnicze, stała całkowania i domena bez zera |
| aa:lem:simple-pole-obstruction | PASS lokalny | PASS lokalny | typy r,h,s,a,c; rozdzielenie regularności i bieguna |
| aa:lem:polynomial-degree-obstruction | PASS lokalny | PASS lokalny | h niestały, s≠0 przy drugim wniosku, r=0 wykluczone |
| aa:uw:pole-obstruction-edge | PASS lokalny | PASS lokalny | warunek regularności h konieczny, rachunek zachowany |
| aa:tw:sine-integral-nonelementary | PASS lokalny | defekt | wybór punktu x_0 na przedziale hipotetycznej funkcji pierwotnej, zamiast dowolnego punktu |
| aa:tw:logarithmic-integral-nonelementary | PASS lokalny | defekt | analogicznie jawny przedział i punkt regularny; log I nie zawiera zera |
| aa:lem:elliptic-no-poles | PASS lokalny | PASS lokalny | inwolucja obu kart i ciała, ord_P, B przy rozgałęzieniu oraz nieskończoności |
| aa:tw:elliptic-integral-nonelementary | defekt szczegółowości | defekt | punkt regularny wzoru, jawne zanurzenie K przez nierozkładalny wielomian; eliminacja części dokładnej i logarytmicznej pozostaje bez zmian |
| aa:uw:elliptic-residue-warning | PASS lokalny | PASS lokalny | niezależność bazy, a nie dowolnych współczynników |
| aa:prz:rational-primitive | PASS lokalny | defekt | wspólny dysk bez biegunów dla gałęzi logarytmów |

9/15 czysty odczyt lokalny; 6/15 z koniecznymi poprawkami (7 zamian w źródle). Zachowano wszystkie etykiety, środowiska oraz dotychczasowe cele odsyłaczy. Dodano odsyłacze do istniejących definicji i lematu. Nie powtarzano historycznych rachunków. Kolejny odczyt sześciu jednostek oraz rewalidacja zależności pozostają otwarte. Druga zbiorcza stabilizacja nie została jeszcze wykonana, nie nadano formalnego DK-01/E3/DG-01. Bez CI/PDF, aktualizacji manifestu, rejestrów i scalenia. DA-13 pozostaje odroczony.
