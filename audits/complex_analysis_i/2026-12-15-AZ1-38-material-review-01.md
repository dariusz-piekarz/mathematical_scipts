# AZ1-38 — rozpoznanie materiałowe i szkic pierwszej partii

15.12.2026. Baza ITER6 0256964bf466e8b37a37d0587e60423d4d2783da. Przydział właściciela AZ I wyłącznie drafts/pl/complex_analysis_i/38-funkcje-calkowite.tex, lokalny plan i raporty na az1-38-material-review-2026-12-15. Brak istniejącej gałęzi AZ1-38 i ścieżki szkicu w sprawdzonym drzewie przed utworzeniem. AZ1-37 S 37/37, bez ponawiania.

## Właściciele i kontrakty
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559: az1:def:zero-multiplicity, az1:cor:zero-multiplicity-characterization, az1:cor:isolated-zeros.
- AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c: az1:def:entire-function, az1:thm:maximum-modulus. Definicji funkcji całkowitej nie powielamy jako jednostki.
- AZ1-15 3069de24d94968db4b7f016c192c1badbea7f516: az1:thm:entire-infinity-classification i rząd meromorficzny w punkcie, odrębny od rzędu wzrostu.
- AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf: az1:cor:harmonic-log-modulus (otwarty zbiór, funkcja bez zer), az1:thm:harmonic-mean-value.
- AZ1-20 1393eb8b87ef2386463e5034baa3a3abf2ec9288: az1:thm:disk-poisson-representation (harmoniczność w kole, ciągłość na domknięciu, unormowana miara kątowa).
- AZ1-21 7def7627e7a79fdd258e4a1ad5fe892fb37046a1: az1:thm:subharmonic-log-modulus; nie powtarzać teorii subharmonicznych.
- AZ1-26 39f3eac7553a2c262bbd8e58e89503203e320c42: az1:thm:borel-caratheodory (skończone supremum części rzeczywistej na większym dysku, mniejszy dysk); do kontroli wielomianowości wykładnika.
- AZ1-36 1e646c4b27adfb1de2d23f45969f8b704c361a0d: az1:def:weierstrass-primary-factor, az1:lem:weierstrass-primary-estimate, az1:thm:canonical-product-convergence, az1:thm:weierstrass-factorization. Dopuszczalność stałego rodzaju wymaga sumowalności |a_n|^{-(p+1)}; Hadamard ma wzmocnić wniosek o wykładniku, nie powtórzyć Weierstrassa.
- AM2-05 a1569fa962b101008294c753851b3e89e5e78db9: ogólna teoria iloczynów, bez dublowania.
- Niejawne: zwartość domkniętych kół, własności logarytmu rzeczywistego, lokalna faktoryzacja i ciągłość, całka Riemanna. Szczegółowe przypisania otwarte do preflight.

Kwerenda 9 aktywnych źródeł powyżej i wszystkie 11 plików archive/pl na przypiętej bazie: brak konkurencyjnego wyniku o Jensenie/Poissonie–Jensenie, rzędzie i typie funkcji całkowitej, wykładniku zbieżności lub faktoryzacji Hadamarda w sprawdzonym zakresie. Trafienia Cauchy–Hadamard w AZ1-09 dotyczą promienia zbieżności, inny wynik. Pełna historia Git, inne gałęzie i duplikaty semantyczne w pozostałych aktywnych źródłach nie są rozliczone.

## Zakres
1. Wzory Poissona–Jensena i Jensena, zero w środku, funkcja zliczająca niezerowe zera, dopuszczenie zer brzegowych z uzasadnieniem całkowalności logarytmu.
2. Maksimum modułu, rząd i typ, konwencja dla wielomianów i stałych niezerowych, jawne założenia przy log log. Związki oszacowań wzrostu z definicją rzędu.
3. Wykładnik zbieżności zer z krotnościami, związek z funkcją zliczającą i rzędem; stały rodzaj iloczynu, oszacowania wzrostu iloczynu kanonicznego.
4. Hadamard dla skończonego rzędu: ograniczenie stopnia wielomianu wykładnika, dowód z kontrolą dolnych oszacowań iloczynu na dobranych okręgach; skończony/pusty zbiór zer. Nie przenosić Picarda i Phragmén–Lindelöfa z AZ1-39.

## Szkic
Partia 1 sekcji 1: trzy jednostki i trzy dowody — Poisson–Jensen bez zer brzegowych, Jensen z f(0)≠0, Jensen przy zerze w środku. Wprowadzono wszystkie niestandardowe oznaczenia, jawne typy i zakresy. Dowód używa skończonego iloczynu czynników B_{a,R}; mianowniki nie znikają na domknięciu, iloraz przedłuża się holomorficznie, logarytm modułu jest harmoniczny na otoczeniu domknięcia. Brak samodzielnych przykładów. Statyka: 4 etykiety, 7 atlasref (6 różnych celów), poprawne zagnieżdżenie środowisk. Kontrola celów przez odczyt właścicieli, nie wykonawczy resolver. Nie ukończono sekcji 1 (zera brzegowe i funkcja zliczająca otwarte). Bez aktywacji, formalnych audytów, stabilizacji, kompilacji, zmian mastera i rejestrów ITER6.
