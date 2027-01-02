# AZ1-48 — przygotowanie materiału i jeden audyt naprawczy

16.12.2026. Przydział AZ I, stabilny identyfikator 48 (pozycja dydaktyczna 41). Baza `4087a18e6cc89fe899b5823d84ecf6b299dbc7eb` z ukończonym merytorycznie nieaktywnym AZ1-47. Aktualny ITER6 w momencie rozpoczęcia: `91eff2d45a0bb604eec403f233ac8a6544598f80`; aktywacja 38,39,47 nadal rozliczana oddzielnie. Globalna skrócona procedura już w AGENTS.md. Bez aktywacji i powtórzeń odebranych rozdziałów.

## Rozpoznanie i zakres

AM1-35 zawiera rzeczywistą funkcję dzeta i eta oraz całkę Gaussa (rzeczywisty materiał już odbierany, rewalidacja blobu ce8f40e w consolidation_revalidation). HA-06 zawiera dokładnie tożsamość dla szeregu theta w przykładzie ex:dt-poisson-theta; E3 i DG-01 tego rozdziału przy blobie 79b9e04 mają zgodne źródłowo wpisy. Wykorzystano przypadek d=1, bez dublowania dowodu sumacyjnego Poissona i transformaty Gaussa. AZ1-11,36,15 dostarczają majorant, zbieżnych iloczynów i identyczności; AA-10 rozkład na czynniki; AZ1-47 przedłużone Gamma, F i wzory funkcyjne. Celowane wyszukiwanie gałęzi AZ1-48 i nazw zespolonego tematu w domyślnej gałęzi nie wskazało gotowego rozdziału. Poprzedni przegląd archiwalnych ścieżek AZ1-39 nie ujawnił archiwalnej AZ; nie jest to dowód przeglądu pełnej historii Git.

4/4 sekcje: szereg i iloczyn Eulera; theta i reprezentacja Mellina; przedłużenie i symetria Λ, ζ; równanie funkcyjne i zera trywialne. Wzór na całkowitą ξ jako bezpośrednia konsekwencja podany jawnie. Dalsze zagadnienia arytmetyczne, rozwinięcia eta/Dirichleta i rozkład zer poza ustalonymi półpłaszczyznami poza zakresem.

## Audyt naprawczy (jedyny)

- Szereg: zwarty K, σ>1, lokalna jednostajność i pochodne za AZ1-11. Iloczyn: bezwzględna zbieżność skończenie wielu szeregów geometrycznych, dokładnie liczby z czynnikami pierwszymi ≤N, ogon po n>N. Dla braku zer zastosowano normalny iloczyn odwrotny z AZ1-36 i jawne sprawdzenie hipotez. Dodano odsyłacz do szeregu geometrycznego.
- Theta: rzeczywisty t>0, poprawna normalizacja exp(−πn²t), zgodność z HA-06. Jawne majoranty dla t≤1 i t≥1; przy Re s>1 wykładnik przy 0 większy od −1, przy ∞ wykładniczy ogon. Zamiana sumy z całką przez zbieżność jednostajną na obcięciu i dwa jednostajne ogony, bez niejawnego Fubiniego.
- Przedłużenie: A całkowita dla dowolnego zwartego K, podział Mellina w 1, podstawienie u=1/t daje dokładny wykładnik (1−s)/2−1, składnik wymierny 1/(s−1)−1/s. Bieguny Λ w 0 i 1 z residuami −1 i 1. F(s/2) przy 0 skraca biegun, F(1/2)=1/√π daje residuum ζ równe 1. Usunięto zbędną notację asymptotyczną O, zamiast niej dokładny iloraz graniczny. Wprowadzono F jawnie dla dalszej części rozdziału.
- Równanie: poprawiono opis kroku do bezpośredniego podstawienia Λ(1−s), sprawdzono łącznie wykładniki π i 2 w odbiciu i podwojeniu Gamma. Ograniczono stwierdzenie o zerach do ścisłej lewej i prawej półpłaszczyzny; brak tez o granicznych prostych i wnętrzu pasa. ξ opisane w tekście wraz z usuwalnością i wartościami 1/2.

10 formalnych jednostek, 9 dowodów, 0 samodzielnych przykładów. Dodatkowo kontekst szeregu theta i ustalenie ξ poza środowiskami. 11 etykiet, 7 lokalnych ref bez braków, 15 atlasref do 8 właścicieli, cele sprawdzone w źródłach. Dwa lokalne draftmode przebiegi z uproszczoną preambułą i atrapą atlasref zakończyły się bez overfull i nierozwiązanych lokalnych odsyłaczy. Nie jest to produkcyjny CI/PDF/resolver.

## Zależności
- AM1-35: `chapters/pl/mathematical_analysis_i/35-funkcje-specjalne.tex` — `ce8f40ece57be8591bc63454696748098dbfe00a`
- AZ1-11: `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex` — `d65646d3192f9a5a5396e7f7d8767c84af357ffe`
- AA-10: `chapters/pl/abstract_algebra/10-podzielnosc-dziedziny-euklidesowe-i-idealy-glowne.tex` — `e7a13ad6524df53e714e6a92c4d5f7c3aa6e8690`
- AZ1-36: `chapters/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex` — `1e646c4b27adfb1de2d23f45969f8b704c361a0d`
- HA-06: `chapters/pl/harmonic_analysis/06-wielowymiarowe-szeregi-fouriera-i-dystrybucje-okresowe.tex` — `79b9e0493e4cde850a7070c0b2dda3591d7180a5`
- AZ1-47: `drafts/pl/complex_analysis_i/47-funkcje-gamma-i-beta.tex` — `2463c21cb3aed6b15874f02835dd8fb0d13cc932`
- AZ1-15: `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` — `3069de24d94968db4b7f016c192c1badbea7f516`
- AM1-09: `chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex` — `4b9c0d0e64d07e895df55dee35619bfa91183783`

SHA256 źródła: 3f4d868b9ac41a511096c92fa668430a26e03cce95a96c124c1a2e76d6870abf.
