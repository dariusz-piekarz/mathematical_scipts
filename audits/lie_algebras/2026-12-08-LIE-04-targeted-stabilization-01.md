# LIE-04 — pierwsza stabilizacja celowana (08.12.2026)

Odczyt źródła chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex, blob 3e2a5f60f2b4a3abffeff8e221013125df8563a9, ref de5d62a3f94c27458dea146bbe9ac6a748ba4e91. TeX niezmieniony. Poprzedni raport: 2026-12-08-LIE-04-repair-and-historical-coverage.md.

- Dowód 2 — rozkład Jordana: rozszczepienie wielomianu charakterystycznego i minimalnego, wspólny wykładnik nilpotentności, derywacyjność S i N, jednoznaczność z obu inkluzji, przeniesienie komutowania przez wierną reprezentację dołączoną — PASS.
- Dowód 3 — rozkład wagowy: niezmienniczość składowych, podzielność wielomianów minimalnych i kryterium LA-19, przypadki t=0 i g=0, Jacobi i niezmienniczość Killinga — PASS.
- Dowód 4 — maksymalna toralna: niezdegenerowanie ograniczenia formy całej g, maksymalność, n należące do centralizatora, nilpotentność ograniczenia ad_n, Engel dla c i Lie dla reprezentacji c na g, ślad iloczynu i argument normalizatora — PASS.
- Hipoteza lematu o derywacji i definicja korzenia: właściwe odsyłacze, rozkład z lematu wagowego i równości g_0=h — 2/2 PASS.
- Przykład sl3: trace(X E_ji)=X_ij, H=E_ii-E_jj ma ślad zero i różnicę 2, funkcjonały są niezerowe; normalizacja i pozostałe rachunki niezmienione — pierwszy odbiór 1/1 PASS.

Porównanie sześciu bloków proof z historycznym blobem 80070ac0fa8356846c254e0bc9e5b3478c1f5fe1: identyczne 1, 5, 6, zmienione 2, 3, 4. Raport AA-59 VI potwierdza historyczne czyste audyty V–VI (2/2). Nie powtarzano regresji.
Porównano historyczne jednostki AA-57 (5f1fe64e17ffb3133857890d8552cdf840ac6ff4) i AA-58 (ff0d654bc9da4a4561fbcbff9ff33e16ebc832e4) z LIE-02/03 po normalizacji białych znaków: 10/10 sformułowań identycznych (lie-derivation, lie-derivations, engel, lie-series, lie-flag, heisenberg-sl2, killing-properties, cartan-semisimple, semisimple-derivations, classical-killing). Nie jest to ponowny audyt dowodów zależności.
Pięć blobów zależności identycznych z raportem naprawczym: LIE-01 b7c0d58b4fd43c8f4153a76b6f66a038e907389a, LIE-02 fcf00aa41c4eb011088e651b45d6ccfa54215125, LIE-03 334c2d2d6a020b6157a8b7b0a584ccf5becfe49e, LA-19 f69eea630279c7d78d4b85dea9e5fe9293f66d22, LA-20 5c175e72b264b00124b370fb703c6626f6e80abf.
Zachowano historyczne 2/2 dla trzech dowodów; odrębne sceptyczne uzgodnienie integracji otwarte.

Zmieniona teoria 1/2+1; przykład 1/1+1. Formalne E3/DG-01, manifest i odbiór techniczny otwarte. Nie zlecano dodatkowego CI ani nie odbierano PDF. Następnie druga stabilizacja zmienionej teorii, sceptyczny odbiór przykładu i uzgodnienie integracji zachowanych dowodów.
