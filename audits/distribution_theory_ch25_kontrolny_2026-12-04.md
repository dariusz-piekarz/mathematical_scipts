# DT-25 — końcowy audyt kontrolny (+1), 04.12.2026

Kontrola po dwóch czystych stabilizacjach: distribution_theory_ch25_stabilizacja1_2026-12-04.md i distribution_theory_ch25_stabilizacja2_2026-12-04.md. Oba raporty i rejestr przykładów odnoszą się do aktualnego bloba cc6cd37bfc047d52917768d55132c699ae19d21d i identycznych zależności.

## Kontrola spójności rozumowań
- Definicja symetrycznej całki Bromwicha poprzedza wszystkie jej zastosowania; parametryzacja pionowego odcinka zachowuje orientację i czynnik 1/(2*pi). Wzór bezwzględnie zbieżny wykorzystuje oba warunki L¹; niezależność prostej wynika z ciągłości reprezentantów.
- W kryterium Diniego tożsamość z jądrem sin(Ru)/u wynika z samej całkowalności g, a nie z warunku Diniego, więc jej ponowne wykorzystanie w twierdzeniu Dirichleta–Jordana jest uprawnione. Stała w jądrze i średnia granic jednostronnych są zgodne z całką Dirichleta. Lemat monotoniczny nie wymaga ciągłości h; całkowanie Riemanna–Stieltjesa z ciągłą funkcją K_R oraz monotoniczną h jest poprawne.
- W L² równość normy błędu wynika z unitarności i obcięcia widma; a należy do A(f), więc przesłanka L¹ jest zachowana. Wniosek o podciągu nie zakłada zbieżności punktowej całej rodziny.
- Przesunięcie prostej wewnątrz pasa wykorzystuje holomorficzność i jednostajny zanik z DT-24. Przesunięcie przez bieguny odróżnia pełną granicę od granicy po ciągu. Orientacja prostokąta i znaki residuów są spójne z orientacją pionowego odcinka.
- Przy domykaniu z zanikiem O(R^(-1-eta)) obie strony dopuszczają t=0; przy O(1/R) wymagany jest ścisły znak t. Wartość C/2 dla różnicy stopni 1 ma osobny dowód przez odjęcie C/(s+p), także gdy reszta jest identycznie zerowa. Przykład opóźnienia zachowuje jawny warunek a>-p i wykorzystuje parametr t-h. Nie utożsamia się przedłużenia meromorficznego z transformatą na każdym pasie.
- Nie znaleziono potrzeby dalszej korekty matematycznej lub redakcyjnej. Zachowano wcześniejszy bezpośredni odbiór 9 przykładów; nie powtarzano odrębnego E3.

## Integralność
Programowo potwierdzono 15 wyników z bezpośrednio następującymi dowodami, 27 unikatowych etykiet, 29 ref i 6 atlasref z poprawnymi celami w odpowiednich rozdziałach, zero lokalnych odsyłaczy w przód, 79 poleceń int z obszarem, poprawne zagnieżdżenie środowisk, 9 przykładów i 3 diagramy. Zależności:
- chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex: 19604981bfd7bdb9f377169abf13b134244628d9
- chapters/pl/distribution_theory/11-plancherel-i-zgodnosc-transformat.tex: f98dda3812c594d9ed423cae9899c85c06e1c9f1
- chapters/pl/distribution_theory/24-transformacja-laplacea.tex: 4ca5266db90c42893873bc17bd14dc7890e701c5

**Matematyczne 2+1 PASS.** Bez zmian TeX. Formalny odbiór DG-01 i E3 wymaga jeszcze weryfikacji CI, globalnych bramek i wizualnego odbioru PDF. Nie uruchomiono CI ręcznie.
