# DA-01 — druga stabilizacja i audyt rachunkowy przykładów (2026-12-07)

Odczyt aktualnego blobu 88b323410312d10d60d9fd39bf99ce2b6f4002b7. TeX niezmieniony. Kontrola wszystkich 6 sekcji i 8 dowodów.

## Druga stabilizacja (czysta)
1. Reguła Leibniza dla 1 i odwrotności, domknięcie ciała stałych, potęgi ujemne; charakterystyka 0 zapewnia kopię Q.
2. Derywacja na K[T]/(m) jest niezależna od reprezentanta, bo m^D(alpha)+m'(alpha)Dalpha=0; rozdzielczość zapewnia mianownik. Dla dowolnych skończonych podrozszerzeń kompozyt zapewnia zgodność. Stałe algebraiczne: moniczność daje ścisły spadek stopnia m^D; implikacja odwrotna przez rozdzielczość nad C. Wniosek bez nowych stałych poprawny.
3. Derywacja K[B] -> L ma skończoną sumę, przedłużenie na K(B) jest zgodne z ilorazami; nie wymaga stabilności K(B). Derywacje E -> L wyznaczone przez element pierwotny mają zgodne wartości na każdym u poprzez jego wielomian minimalny; wspólne E wystarcza do addytywności i Leibniza. Także baza pusta lub nieskończona.
4. Zanurzenia komutują z derywacją przez wzór z sekcji 2; liczba zanurzeń to stopień, norma niezerowego elementu niezerowa. Ślad i logarytmiczna pochodna normy nie wymagają normalności.
5. Formalne szeregi o wykładnikach ograniczonych z góry: współczynnik iloczynu jest skończoną sumą. D działa współczynnikowo i przesuwa wykładniki o -1 w części a*d/dt, więc jest derywacją przedłużającą tę na K(t). Po odjęciu r_0 ponownie r_m jest stałą; m != 0, więc -r_(m-1)/(m*r_m) ma pochodną a. Kierunek odwrotny: t-b przestępny.
6. W przypadku Dt=ht operator zachowuje wykładniki; odejmowanie r_0 jest legalne, u=r_m jest niezerowy i Du/u=-mh. Dla m ujemnego reguła potęg nadal obowiązuje. Definicja elementarności zachowuje rozróżnienie między krokami logarytmicznymi, wykładniczymi i ogólnymi liouvillowskimi; końcowe C_E=C_K wymusza brak nowych stałych także na piętrach.

## Audyt przykładów 1/1 (rachunek od podstaw)
| Nr | Kontrola | Wynik |
|---|---|---|
| 1 | (P/Q)'=0 -> P'Q=PQ' -> P dzieli P'; dla P niezerowego stopień dodatni niemożliwy; Q'=0; zero osobno. | PASS |
| 2 | D(x^p)=0, x^p nie jest stałą z F_p; z alpha^p=x wynika 0=1 przy hipotetycznym przedłużeniu. D=0 ma całe K jako stałe. | PASS |
| 3 | Rząd zera x^2+1 w i i -i wynosi 1; kwadrat funkcji wymiernej ma parzyste rzędy. 2alpha Dalpha=2x, alpha !=0, Dalpha=x/alpha. | PASS |
| 4 | D(i)=0; L=Q(i)(x) i przykład 1 nad Q(i) dają dokładnie C_L=Q(i), nie tylko inkluzję. | PASS |
| 5 | D t=0: C(t)(x) z Dx=1. D t=1: s=t-x, Ds=0, C(x,t)=C(s)(x), s i x algebraicznie niezależne przez odwracalną zmianę zmiennych; stałe C(s). | PASS |
| 6 | Sprzężenia alpha i -alpha dają ślad 0 oraz normę -(x^2+1). Sprzężenia x/alpha i -x/alpha dają ślad 0. D N/N=(-2x)/(-(x^2+1))=2x/(x^2+1); ślad skalaru x/(x^2+1) jest jego dwukrotnością. | PASS |
| 7 | Pochodna składnika c/(x-a)^k to -kc/(x-a)^(k+1); brak reszt w pochodnej wymiernej, a 1/x ma resztę 1. D Tr(ell)/d=1/x przy algebraiczności, sprzeczność. | PASS |
| 8 | D(t-x)=1-1=0, t-x nie należy do K, bo t przestępny. | PASS |
| 9 | Rozkład u=c*prod(x-a)^m_a daje Du/u=sum m_a/(x-a), granica w nieskończoności 0. Norma algebraicznego e^x miałaby pochodną logarytmiczną d !=0, sprzeczność. Dla formalnego t: -m !=0, kryterium braku nowych stałych działa. | PASS |
| 10 | D(sigma(t)/t)=0 i niezerowość ilorazu, sigma(t)=ct. Składanie mnoży c, odwrotność c^-1. D(sigma(ell)-ell)=0, składanie dodaje c, odwrotność -c. Obie podstawienia są automorfizmami różniczkowymi z racji przestępności i równań D. | PASS |

Nie znaleziono błędu wymagającego zmiany TeX ani ponownego rachunku. Sceptyczny odbiór teorii i przykładów jeszcze nieprzeprowadzony; formalne E3, DG-01 oraz odbiór PDF/CI otwarte. CI kompilacji aktualnego źródła: https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/47911771349 (w ostatnim odczycie kolejka). Poprzedni PDF 58 stron dotyczył innego blobu. Zachowano wszystkie 24 etykiety, manifest bez zmian.
