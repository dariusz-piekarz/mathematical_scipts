# AM2-37–40 — odbiór techniczny PDF (04.12.2026)

CI: run 47338501694, success, commit 9628021cce8482b9a19c12383fcb96d2284bdb0d, artifact 15842668036. PDF ma 426 stron. Raport am2_reader_figures.json: 82/82, bez błędów. W logu brak dopasowań dla undefined control sequence, niezdefiniowanych odsyłaczy i cytowań, powielonych etykiet, brakujących znaków, overfull hbox oraz powielonych identyfikatorów destinations.

Porównano SHA blobów czterech źródeł i dwunastu dodatkowych zależności wskazanych w dowodach audytu: aktualna gałąź i commit CI są zgodne z audytowanymi wersjami (16/16).

| Rozdział | Strony PDF (od 1) | Strony drukowane | Rysunki statyczne | Listingi interaktywne | Układ PDF |
|---|---|---|---:|---:|---|
| AM2-37 | 365–373 | 358–366 | 1 | 4 | PASS |
| AM2-38 | 375–388 | 368–381 | 2 | 0 | PASS |
| AM2-39 | 389–405 | 382–398 | 6 | 2 | PASS |
| AM2-40 | 406–426 | 399–419 | 2 | 4 | PASS |

Wyrenderowano i obejrzano arkusze kontaktowe wszystkich 61 stron rozdziałów. Na tym poziomie oględzin nie stwierdzono nachodzenia bloków, obcięcia rysunków ani wzorów. Strona 374 jest separatorem części VII. Strony końcowe 388, 405 i 426 mają dużo wolnego miejsca, zwłaszcza 405 i 426 z pojedynczym akapitem; jest to uwaga typograficzna, nie błąd matematyczny ani blokada odbioru przykładów. Bez zmian TeX.

AM2-38: formalny E3 na podstawie istniejącego bezpośredniego audytu matematycznego, zgodności blobów, CI i odbioru PDF; nie zawiera listingów interaktywnych.

AM2-37, AM2-39, AM2-40: odbiór statyczny zakończony, pozostaje generowanie HTML i test w przeglądarce (w tym WebGL dla rysunków 3D). Dziesięć listingów: am2_37_surface_projection, am2_37_density, am2_33_spherical_cap, am2_33_torus, am2_39_flux, am2_39_circulation, am2_40_stokes, am2_40_gauss, am2_40_green, am2_40_divcurl. Nie nadawano E3 tym trzem rozdziałom.

Nie powtarzano audytu matematycznego. 
