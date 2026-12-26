# AP-22 — druga stabilizacja nowej teorii sekcji 1–3

Data: 2026-12-15. Gałąź: ap-22-inactive-draft-2026-12-15.
Źródło: drafts/pl/commutative_algebra/22-rozniczki-kahlera-gladkosc-formalna-i-etale.tex, blob 9056bcfa587175f75a1a0d3e67db81a580462ee6 (zgodny z pierwszą stabilizacją).
Kontrola ponowna nowej teorii, ze szczególnym naciskiem na przypadki brzegowe i niezależność od ukrytych hipotez. Historyczny dowód st:kahler i konstrukcja z KAT-09 wyłączone.

| Jednostka | Kontrola drugiego przejścia | Wynik |
|---|---|---|
| ap:def:relative-derivation | działanie R przez iota nie wymaga monomorfizmu; delta(1)=0 z iota(1)=1, także w charakterystyce 2; addytywność plus zgodność ze skalarami rzeczywiście daje R-liniowość | PASS |
| ap:def:kahler-universal | dla par (Omega,d),(N,e) oba złożenia mają właściwą dziedzinę i zgadzają się z odpowiednią derywacją; jednoznaczność dotyczy izomorfizmu zgodnego z derywacjami, nie wszystkich izomorfizmów modułów; generatory pochodzą z przywołanej konstrukcji | PASS |
| ap:st:kahler-polynomial | przy nieskończonym S dowolna rodzina u_s nie musi mieć skończonego nośnika; nośnik sumy jest ograniczony przez zmienne wielomianu f. Wolny moduł jest sumą prostą, nie produktem. Formalne pochodne nie wymagają dzielenia ani charakterystyki zero. S pusty daje moduł zero | PASS |
| ap:tw:kahler-localization | jeśli element s jest dzielnikiem zera, argument przez uniwersalność lokalizacji nadal działa; pierwsza składowa rozszerzenia to id_B, ponieważ jej złożenie z lambda jest lambda. W odwrotności pary drugi składnik ma znak minus i potęgę -2. Wzór na ułamek nie zależy od reprezentanta dzięki jednoznaczności mapy B→B⊕M; nie zakłada się injektywności A→B | PASS |
| ap:tw:kahler-base-change | bilans sprawdzony dla iota(r)a⊗c oraz a⊗rho(r)c. Addytywna mapa na tensorze zeruje 1⊗R' i spełnia Leibniza przez rozdzielność na sumach tensorów prostych. D(a⊗1)=delta(a) nie wymaga, by A→B było injektywne; jeśli a⊗1=0, bilans wymusza delta(a)=0. Przykład niepłaski Z→F_p, A=Z[x]: obie strony są F_p[x] dx. Nie użyto dokładności lewostronnej | PASS |
| ap:tw:kahler-conormal | I² jest skończoną sumą iloczynów, więc jego obraz znika; A-liniowość wynika z zerowania q(i), niezależność od reprezentanta f z ilorazu przez im części pierwszej. Dwa składniki dowodu dokładności: surjektywność pi oraz identyfikacja jego kojądra względem pierwszej strzałki poprzez własność uniwersalną. Brak hipotezy o skończoności generowania I i brak wniosku o injektywności. Dla I=0 otrzymujemy izomorfizm, dla I=P wszystkie moduły są zerowe | PASS |
| ap:ex:kahler-conormal-not-injective | dla p>0, w tym p=2, mnożenie przez x^p daje A-liniowy izomorfizm A→I/I², bo x^p jest niezerowy w dziedzinie P. Zanik pochodnej p x^(p−1) nie oznacza zaniku samego generatora w I/I². Źródło niezerowe, cel A dx, pierwsza strzałka zerowa; kontrprzykład także dla regularnego jednoelementowego generatora | PASS |

Wynik: 7/7 jednostek, 4/4 nowe dowody w środowiskach proof, 1/1 przykład, dodatkowy argument jednoznaczności w sekcji 1. Brak koniecznych poprawek. Sekcje 1–3: stabilizacja 2/2; sekcje 4–5: nadal 1/2. Nie nadawano odbioru zewnętrznym zależnościom, nie uruchamiano resolvera, kompilacji, E3/DG-01 ani aktywacji; nie zmieniano źródła matematycznego. Następnie druga stabilizacja nowej teorii sekcji 4–5, bez historycznego dowodu ga:st:jacobian-lifting.
