# DT-23 — sceptyczne potwierdzenie DG-01 i przykładów, 04.12.2026

Źródło: chapters/pl/distribution_theory/23-zbiory-falowe.tex, blob 52ebb4595399912f03b7ca47df1f9b432d143c88. Odrębny przebieg krytyczny tego samego asystenta na niezmienionym źródle (2090 linii), 16 dowodów, 9 przykładów i 3 diagramy. Nie jest to recenzja niezależnego człowieka. Oba wcześniejsze raporty stabilizacyjne i wszystkie 11 zależności zgodne.

## Próby podważenia dowodów
- Lokalizacja: chi z D(Omega) zapewnia zwarty nośnik wewnątrz Omega, także dla przedłużenia zerem. Różniczkowanie po xi w stałym D_K uzasadnione. Lemat odcięcia sprawdzony na delcie: c_d*a(p)*exp(-ip·xi). Małe przesunięcia w stożku nie dochodzą do zera, duże mają całkowalną majorantę po wykorzystaniu wykładnika N+2m+d+1. Pełny stożek, N=0, m=0 dopuszczalne.
- Odcięcie zespolone lub zmieniające znak: dzielenie tylko w otoczeniu nieznikania, wymagane chi(x0)!=0. Projekcja WF: brak jednego kierunku nie wystarcza, tekst wymaga braku wszystkich. Skończone podpokrycie sfery, wspólne odcięcie, całkowalne momenty i odwrotna transformata dają gładką reprezentację również w d=1. Lokalność i sklejanie poprawne.
- T+(-T)=0 i x*delta_0=0 potwierdzają, że odpowiednie inkluzje mogą być ścisłe. Równość przy mnożeniu wymaga nieznikania a. Pochodna nie komutuje globalnie z odcięciem, ale argument używa nośnika pochodnej testu w obszarze chi=1. Czynnik (i xi)^alpha i odbicie kowektora przy sprzężeniu poprawne; rzeczywiste odcięcie dostępne przez lokalizację.
- Faza niestacjonarna: znak w L exp(iPhi)=exp(iPhi), formalna transpozycja bez sprzężenia, jednostajne oszacowania pochodnych v rzędu R^-1 na ustalonym zwartym otoczeniu. Dyfeomorfizm: eta=(DF^t)^(-1)xi; F(x)=ax daje |a|^-1 delta przy cofnięciu delty, F(x)=-x odbija kierunki. Sprawdzono rzeczywiste definicje transpozycji Fourierowskiej w DT-10 i gęstości w DT-22. Znormalizowana para z eta poza Gamma nie może mieć zerowego gradientu nawet przy jednej zerowej składowej. Małe eta oszacowane osobno, podział E_xi i dopełnienie wyczerpuje obszar. Jakobian odwrotny znika przy podstawieniu y=F(x). Odwrotna inkluzja przez F^{-1}; reguła łańcuchowa uzasadnia zgodność kowektorów między mapami.
- Jednostajna lokalizacja: wspólne V, stałe zależne od konkretnego testu i N, pusty C uwzględniony. Rozdzielenie stożków A i -B: A=B={0} trywialne, przeciwne niezerowe wektory wykluczone. Przy |eta|>L(1+|xi|) porównywalność |xi-eta| z |eta| i wykładnik m+d+1 zapewniają wspólną całkowalną majorantę. Wzrost 2m+d dotyczy całki z modułu, co uzasadnia Tonellego i ciągłość.
- Iloczyn: zwarte zbiory kierunków z rozdzieleniem, także puste; wspólne dopuszczalne odcięcia. Wzór podwójny ma c_d i argument testu -eta-zeta. Dla dowolnych ustalonych jąder o całce 1, także zmieniających znak, majoranta zawiera iloczyn norm L¹, a parametry są niezależne. Lokalna zgodność regularyzacji wynika ze wspólnego otoczenia zwartego nośnika testu, nie z globalnej równości. Sklejanie i przemienność poprawne. Gładki czynnik: odbite jądro, wspólny nośnik testów, zbieżność wszystkich pochodnych w D_K. Kryterium nie jest warunkiem koniecznym.
- Suma stożków: domkniętość dzięki rozdzieleniu i ograniczeniu składowych, nie tylko przez ciągłość dodawania. Znormalizowane pary wymuszają dużą składową poza własnym stożkiem; wspólne q>0 i wykładnik N+m+d+1 dają szybki zanik. Malejące poszerzenia mają wspólną stałą rozdzielenia, więc podciąg graniczny pozwala wykluczyć xi0 z sumy odpowiedniej pary stożków. Nośnik Q zwarty przez nośniki regularizacji, nie przez sam wzrost h. Punktowa równość Qhat=h dzięki ciągłości, ponowne odcięcie w węższym stożku. Wszystkie 16 dowodów pozostają uzasadnione.

## Niezależny zakres przykładów
1. Delta: stały moduł c_d dla każdego dopuszczalnego odcięcia.
2. Heaviside: prawidłowy znak wyrazu brzegowego 1/(i xi); obie półproste, wartość H(0) nieistotna.
3. PV: symetryzacja także dla zespolonych testów, oszacowanie 2R sup|phi'|; rzeczywistość i niegładkość w zerze dają oba kierunki w d=1.
4. Hiperpłaszczyzna: potencjalne zerowanie całki a dla odcięcia zmieniającego znak nie obala osobliwości, ponieważ przechodzimy do mniejszego nieujemnego odcięcia; c_1 prawidłowe, zanik tangencjalny w stożku.
5. Podrozmaitość: właściwość domkniętego zanurzenia, dodatni stosunek s/h, wyższy kowymiar i anihilator przestrzeni stycznej; orientowalność zbędna dzięki gęstościom.
6. Osie: marginalne jądra o całce 1, skala epsilon^-2 znosi się z jakobianem, rozkład jedności uzasadnia dowolny test; pełne włókno WF iloczynu wyłącznie nad zerem, inkluzja ścisła globalnie.
7. H²=H mimo braku kryterium; delta² rozbieżna w tej procedurze, bez wykluczenia wszystkich renormalizacji.
8. Wartości brzegowe: -i/(epsilon-ix)=1/(x+i epsilon), część urojona -i*pi*delta, dodatni kierunek u+ z granicą -i*sqrt(2*pi), ujemny szybki zanik. U- przez odbicie.
9. Kwadraty: para odcięć dla u+ dopuszczalna z A=B=[0,infty); wspólna majoranta również dla wartości brzegowych, odbicie dla u-. Minus pochodna prawidłowy; mieszany iloczyn rozbiega się z dolnym oszacowaniem 2/epsilon*arctan(r/epsilon).
Trzy diagramy: konormalne, suma kowektorów, jednostronne promienie nad zerem bez przekroju zerowego. Źródła poprawne; wizualny PDF otwarty. Nie dodano przykładów.

## Statyczna kontrola i granice
29 etykiet, 27 odsyłaczy do 14 celów, wszystkie cele obecne; środowiska zrównoważone, całki z obszarami. Bez zmian źródłowych. W DT-22 przy sprawdzaniu definicji zauważono poza zakresem DT-23 termin „dowolna mapa” i „gładka mapa” w uwadze rem:dt-manifold-pullback-obstruction — odrębna kwestia redakcyjna, nie zmienia matematyki DT-23. Nie zmieniano DT-22. Nie uruchomiono pełnego CI ani kontroli wizualnej.

## Bloby zależności
chapters/pl/distribution_theory/01-przestrzenie-funkcji-gladkich-i-schwartza.tex: 4ffef9134b31be75daf4d26c07d4baf70ab90448
chapters/pl/distribution_theory/02-funkcje-testowe-i-scisle-granice-induktywne.tex: 641eb73f55994c6fb71fad389a2997d3c8ccc1de
chapters/pl/distribution_theory/03-przestrzen-dystrybucji-i-topologie.tex: 332c62d9eccd6b590c69242f6033b953fbb997bd
chapters/pl/distribution_theory/04-lokalnosc-nosniki-i-przedluzanie.tex: 90721ae4092ec7edfd0bc8b90232f71d176464e5
chapters/pl/distribution_theory/05-pochodne-dystrybucyjne-i-transpozycja-operatorow.tex: c6c6a4acd43aa160438236599faceab0bbe95bad
chapters/pl/distribution_theory/06-dystrybucje-o-zwartym-nosniku.tex: e3b0e34782710d3ab3c32b024c2680459382dbc4
chapters/pl/distribution_theory/07-splot-dystrybucji-i-regularyzacja.tex: 3a7c49fb086bc2ff9da2e3e8923991fc1e294087
chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex: 19604981bfd7bdb9f377169abf13b134244628d9
chapters/pl/distribution_theory/10-dystrybucje-temperowane-i-fourier.tex: c404a71c4f029968538eab07a92fd5a4ef14516e
chapters/pl/distribution_theory/16-transformata-dystrybucji-o-zwartym-nosniku.tex: d165f9fbe2b766891a19e01333d1a4c114ea65b1
chapters/pl/distribution_theory/22-dystrybucje-na-rozmaitosciach.tex: 53b560518e54d33d10a044086330201a76d402e4

**Matematyczne 2+1 PASS dla DT-23 oraz dla przykładów. E2 i in_progress do odbioru technicznego.**
