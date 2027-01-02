# AT — wymierna teoria homotopii: druga stabilizacja, sekcje 6–7

08.12.2026. Blob fdafd3cf04defd36a0b08174e290b512e2773c23, identyczny z wersją odebraną w pierwszej stabilizacji. Drugi odczyt teorii, bez zmian TeX. Przykłady 1+1 odbierane osobno.

| Jednostka | Wynik drugiego odczytu |
|---|---|
| def:at-rat-dgl | PASS: homologia w dodatnich stopniach, L_0=0, stopień nawiasu i różniczki; antysymetria w obu parzystościach i znaki Jacobiego oraz Leibniza. |
| lem:at-rat-lie-homology | PASS: zmiana pierwszego reprezentanta o brzeg daje różniczkę [u,b], zmiana drugiego daje (-1)^{|a|} różniczkę [a,v]; druga zmiana zachowuje cykl. Aksjomaty i naturalność przechodzą na iloraz. |
| def:at-rat-free-lie | PASS: relacje jednorodne, własność uniwersalna; minimalność eliminuje część liniową na generatorach, nie różniczkę w całości. |
| fact:at-rat-quillen-model | PASS: kontrawariantny funktor C*, model nad Q skończonego typu; przesunięcie j→j+1, nawias Samelsona po identyfikacji z homotopią pętli; komutator stały na sumie klinowej. Nie przypisuje się konkretnego znaku Whiteheada ani integralnej normalizacji. Zachowano wcześniejszy odbiór źródłowy, bez deklarowania nowego odczytu FHT. |
| lem:at-rat-one-lie-generator | PASS: dla j parzystego wszystkie słowa długości ≥2 znikają; dla j nieparzystego Jacobi i antysymetria dają 3[u,[u,u]]=0; [v,v]=0, centralność; dwuwymiarowa algebra testowa spełnia aksjomaty i wykazuje [u,u]≠0; dodatni stopień gwarantuje niezależność u,v. |
| def:at-rat-relative | PASS: augmentacja bazy, porządek generatorów W, rozkładalność koróżniczki w ilorazie przy W^{<2}=0; monomian długości ≥2 w stopniu |w|+1 ma każdy czynnik stopnia ≤|w|−1. |
| lem:at-rat-fibre-quotient | PASS: dodatni stopień w bazie nie znika przy mnożeniu; D zachowuje ideał dzięki D|_baza=d i Leibnizowi, także gdy D(b) ma składnik liniowy w V; jądro, surjekcja i zgodność koróżniczki ilorazu. |
| fact:at-rat-fibration-model | PASS: rozdzielono minimalność bazy i włókna od minimalności algebry całkowitej; zgodność cofnięć, faktoryzacja przez augmentację; jednospójność i skończony typ. Odbiór źródłowy FHT 14.12, 15.3, 15.5 i wniosku zachowano z wcześniejszych etapów. |
| rem:at-rat-limits | PASS: ograniczenia informacji wymiernej i zakres hipotez; formalność nie oznacza zerowej koróżniczki ani zaniku nawiasu Whiteheada. |

Dodatkowa kontrola obliczeniowa: w wolnej algebrze łącznej na a,b,c stopni 2,1,1, z różniczką da=b, db=dc=0 i komutatorem z gradacją sprawdzono dokładne współczynniki słów: d² (12), antysymetria (144), Leibniz nawiasu (144), Jacobi (432). Łącznie 732 przypadki, zero rozbieżności. To test kontrolny znaków na konkretnym modelu, nie zastępuje dowodów ogólnych. Nie powtarzano odbioru przykładów ani sekcji 1–5.

Wynik: 9/9 jednostek teorii, 3/3 dowodów, 2/2 sekcji. Pierwsza i druga stabilizacja całego rozdziału 7/7 każda, 29/29 jednostek teorii i 13/13 dowodów w każdym odczycie. Zachowano 43 unikalne etykiety, 7 przykładów, poprawne zagnieżdżenie środowisk. Sceptyczny odbiór 0/7, odbiór przykładów 1+1 nie rozpoczęty. E3/DG-01 formalnie otwarte. Bez CI, PDF, integracji i pełnej kontroli archiwów. Następnie sceptyczny odbiór teorii sekcji 1–3.
