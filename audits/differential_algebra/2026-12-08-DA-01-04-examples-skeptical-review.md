# DA-01–04 — rewalidacja i sceptyczny odbiór przykładów

Stan odczytu f995d014a60d0763052a8ceda4091be4d001a5de; poprawka fbe4389a347801ef5760bb7683e1f118e57b14f8; gałąź da-r3-s3-01-04-repair-20261208. Bloby po poprawce: 01: dfeac4c82e94cd144174d2f59a5c6f4cdd378ff0; 02: d6e54d234be6b40d971b64cdc09662ce69fe6ed6; 03: 7ae679557e4b38f993ba443919fd6323139b2aef; 04: 4159c952c5c3e11969e6ac1cd67a26ebc74a2f56. Odczytano AGENTS, DK-01, standardy, plan, rejestry i poprzedni raport 2026-12-08-DA-01-04-examples-first-review.md. ITER6 b958ceb0fafae465385a3a94e01e952edc4b776f: wszystkie 4 źródła DA zachowują bloby wyjściowe, AA-09/11/12/21 i TG-01/04 zgodne z poprzednimi dowodami. Nie powtarzano historycznych obliczeń.

## Pierwszy odczyt ośmiu zmienionych przykładów

Odczytano pełne środowiska na aktualnych źródłach: algebraic-new-constants, differential-quadratic-trace-norm, new-constant-obstruction, exponential-extension, elementary-automorphisms (DA-01), liouville-exp-step (DA-03), hyperexp-positive-controls, li-ei-definitions (DA-04). Poprawki wcześniejsze: właściwe podrozszerzenie stopnia 2, dokładne stałe Q(i), przestępność t-x, zerowa pochodna logarytmiczna, automorfizmy i komutacja, typy u oraz zarodków, niezależne stałe całkowania. Siedem jednostek bez usterek. W przykładzie śladu i normy doprecyzowano jeszcze bezpośredniość sprawdzenia pierwszej tożsamości (dotychczasowe zdanie powoływało się na sprawdzaną tożsamość). Nie zaliczamy dla tej jednostki czystego odczytu po nowej korekcie.

## Odrębny sceptyczny odczyt przykładów (pełne środowiska)

| Jednostka | R3 | S3 | Próba sceptyczna |
|---|---|---|---|
| DA-01 aa:prz:differential-rational-field | PASS lokalny | PASS lokalny | zero, P niezerowe, Q≠0, char 0, stałe dokładne |
| aa:prz:zero-derivation-and-positive-characteristic | PASS lokalny | PASS lokalny | p pierwsze, brak przedłużenia D przy nierozdzielczości |
| aa:prz:derivative-algebraic-sqrt | PASS lokalny | PASS lokalny | α≠0, proste zera, algebraiczność i jednoznaczność D |
| aa:prz:algebraic-new-constants | PASS lokalny | PASS lokalny | algebraiczne i, D(i)=0, x przestępne nad Q(i), dokładne stałe |
| da:prz:transcendence-basis-derivation | PASS lokalny | PASS lokalny | dwa różne przedłużenia, zmiana t na t-x, dokładne stałe |
| aa:prz:differential-quadratic-trace-norm | defekt szczegółowości | PASS lokalny | bezpośrednie sprawdzenie śladu wymaga jawnego rachunku przez dwa zanurzenia, nie użycia sprawdzanej tożsamości |
| aa:prz:logarithmic-extension | PASS lokalny | PASS lokalny | brak pierwotnej w K, ślad skończonego rozszerzenia, gałęzie lokalne |
| aa:prz:new-constant-obstruction | PASS lokalny | PASS lokalny | t-x∉K, D(t-x)=0, nie jest to dozwolona wieża bez nowych stałych |
| aa:prz:exponential-extension | PASS lokalny | PASS lokalny | u stałe, suma pusta, norma niezerowa, m≠0 |
| aa:prz:elementary-automorphisms | PASS lokalny | PASS lokalny | c≠0 przy skalowaniu, c=0 przy przesunięciu, odwrotności, komutacja |
| DA-02 da:ex:polynomial-derivation | PASS lokalny | PASS lokalny | n=0, brak torsji współczynników, Z nie jest ciałem |
| da:ex:differential-ideal | PASS lokalny | PASS lokalny | dwa D, właściwy ideał i brak radykalności |
| da:ex:radical-positive-characteristic | PASS lokalny | PASS lokalny | p pierwsze, hipoteza Q-algebry nie zachodzi |
| da:ex:differential-polynomial-eval | PASS lokalny | PASS lokalny | podstawienie wszystkich iterowanych pochodnych w K |
| da:ex:separant | PASS lokalny | PASS lokalny | char 0, niezerowy formalnie, zerowy w a=0 |
| da:ex:linear-differential-equation | PASS lokalny | PASS lokalny | właściwy iloraz, mapy odwrotne, stopnie również przy stałych, lokalizacja |
| DA-03 aa:prz:liouville-rational | PASS lokalny | PASS lokalny | dysk poza ±i, lokalne gałęzie, współczynniki w C |
| aa:prz:liouville-norm-sqrt | PASS lokalny | PASS lokalny | stopień 2, norma niezerowa, znak nie wpływa na Dlog |
| aa:prz:liouville-log-step | PASS lokalny | PASS lokalny | brak nowych stałych, porównanie dodatniej potęgi w DV, nie w V |
| aa:prz:liouville-exp-step | PASS lokalny | PASS lokalny | x,t,t+1 niezerowe w ciele, unormowanie i h=1 |
| aa:prz:liouville-new-constants | PASS lokalny | PASS lokalny | świadek t-x∉K, DP=0, naruszenie hipotezy |
| aa:prz:liouville-nonclosed-constants | PASS lokalny | PASS lokalny | reszty całkowite także dla biegunów nierzeczywistych, c_j∈Q |
| DA-04 aa:prz:hyperexp-positive-controls | PASS lokalny | PASS lokalny | t przestępne, h właściwe, C rzeczywista dla pierwotnych rzeczywistych, x≠0 w trzecim wzorze |
| aa:prz:gaussian-erf-value | PASS lokalny | PASS lokalny | ciągłość, dominacja na ogonie, Tonelli i pierwsza ćwiartka, dodatni pierwiastek |
| aa:prz:sine-integral-dirichlet | PASS lokalny | PASS lokalny | dominacja dla ε≥δ, ogony także dla ε=0, granica przy nieskończoności |
| aa:prz:li-ei-definitions | PASS lokalny | PASS lokalny | lokalne normalizacje, odcinki nieprzecinające osobliwości, C niezależnie |
| aa:prz:rational-primitive | PASS lokalny | PASS lokalny | pusta suma, f=0, k=1 i k≥2, log na wspólnym dysku |

Wynik: 26/27 sceptycznie czystych, DA-01 9/10, DA-02 6/6, DA-03 6/6, DA-04 5/5. W DA-01 wprowadzono jedną lokalną zamianę w przykładzie śladu i normy. Wykorzystano rachunek nr 6 z historycznego raportu 2026-12-07-DA-01-stabilization-02-examples.md (ślad x/α i -x/α); nie przeliczano go ponownie od podstaw. Zmiana dotyczy rozpisania uzasadnienia, nie danych ani wyniku. Programowo potwierdzono identyczność tekstu poza środowiskami przykładów oraz sekwencji etykiet. Dodano odsyłacz do sprawdzanego twierdzenia. Teoria 63/63 zachowana na niezmienionych jednostkach. Przykłady w uwagach mają odbiór z teorii; zachowano dowody z poprzedniego raportu.

Pozostaje jeden przykład DA-01 po korekcie: pierwszy czysty odczyt i osobny sceptyczny odbiór. Potem uzgodnienie pokrycia DK-01, dalszych zależności, manifestu, rejestrów i aktualnego CI/PDF. Formalne DK-01/E3/DG-01 nadal otwarte. Bez scalenia i bez odbioru DA-13.
