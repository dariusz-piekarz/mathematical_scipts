# DA-01–04 — jednorazowa rewalidacja R3/S3 po ostatniej poprawce

Data 2026-12-09. Właściciel DA-owner. Gałąź da-r3-s3-01-04-repair-20261208; punkt odczytu 02353f167ffd06d9ad96c0a8181274ac42c2dccd. Obowiązuje aktualny AGENTS.md §5.1 (blob 601eb2ded9c7e0ab844e288344be7981eaf09d8a), wyjątek dla R3/S3 uprzednio odebranego materiału: jeden lokalny odczyt, zachowanie wcześniejszych E3/DG-01 i bez resetu stabilizacji.

## Ostatnia otwarta jednostka
- DA-01, aa:prz:differential-quadratic-trace-norm.
- Blob przed ostatnią poprawką: e7463674ed42da212b3e20a2ab8ca54725dddfb1 (f995d014a60d0763052a8ceda4091be4d001a5de); po poprawce: dfeac4c82e94cd144174d2f59a5c6f4cdd378ff0 (fbe4389a347801ef5760bb7683e1f118e57b14f8).
- Dowód historyczny rachunku: 2026-12-07-DA-01-stabilization-02-examples.md, pozycja 6; wcześniejszy odbiór i niezmienność teorii dokumentuje 2026-12-08-DA-01-04-examples-skeptical-review.md.
- R3: PASS lokalny. Jawne odwołanie do przykładu algebraicznego pierwiastka zapewnia nierozkładalność T^2-(x^2+1), stopień 2 i Dα=x/α. Dwa zanurzenia dają ślad Dα przez sumę x/α oraz -x/α; nie użyto sprawdzanej konkluzji. Norma niezerowa; jej pochodna logarytmiczna ma właściwy znak, a Dα/α należy do K, więc jego ślad jest dwukrotnością. Dane i wynik zgodne z historycznym rachunkiem.
- S3: PASS lokalny. K= C(x), L=K(α) z ograniczoną derywacją, α i oba zanurzenia jednoznaczne; obie strony wskazanego twierdzenia jawnie rozpisane. Odsyłacze do przykładu pierwiastka i twierdzenia istnieją w aktualnym źródle.
- Wynik jednego odczytu: PASS, bez zmian TeX. Brak potrzeby odrębnego sceptycznego odczytu; wcześniejszych 26 przykładów i 63 jednostek teorii nie odczytywano powtórnie.

## Stan partii
Lokalna rewalidacja przykładów 27/27; teoria 63/63 na podstawie wcześniejszych raportów. Uzyskane E3/DG-01 pozostają zachowane; bez nadawania nowych statusów. Bloby DA-02 d6e54d234be6b40d971b64cdc09662ce69fe6ed6, DA-03 7ae679557e4b38f993ba443919fd6323139b2aef, DA-04 4159c952c5c3e11969e6ac1cd67a26ebc74a2f56 według poprzedniego raportu. Uzgodnienie pełnego pokrycia DK-01 (w tym tekst ciągły), aktualnych zależności, manifestu, rejestrów i aktualnego CI/PDF osobno. Gałąź rozbieżna względem ITER6; bez scalenia i bez zmiany wspólnych rejestrów. Nie uruchomiono CLI ani kompilacji.
