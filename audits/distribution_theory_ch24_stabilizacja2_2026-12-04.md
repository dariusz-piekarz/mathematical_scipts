# DT-24 — druga czysta stabilizacja ogólna, 04.12.2026

Odczyt po pierwszej stabilizacji (80cc514acd75b66057388649a6bebc606f423d47). Rozdział pozostaje na blobie 4ca5266db90c42893873bc17bd14dc7890e701c5. Druga kontrola skoncentrowana na hipotezach, granicach stosowalności i zależnościach wszystkich 24 twierdzeń z dowodami; pełny tekst źródłowy dostępny, bez ponownego odrębnego audytu E3.

## Kontrola krytyczna
- Zbiory A_+ i A są zbiorami rzeczywistymi; odcięte rozszerzone i przypadek singletonu nie są mylone z otwartą dziedziną holomorficzności. Warunek całkowalności na (0,R) obejmuje zachowanie przy zerze. Dowód pasa obejmuje również oba równe końce nieskończone.
- Dla s w kuli wokół s_0 zapas delta pozwala dominować wszystkie pochodne przez całkowalną funkcję z dwiema wagami. Ciągłość na dołączonym brzegu używa min i max zwartego zbioru części rzeczywistych, a nie założenia otwartości.
- Ponowny bezpośredni odczyt DT-09: thm:dt-fourier-l1-rl daje operator do C_0 i oszacowanie, a thm:dt-fourier-l1-inversion stwierdza różnowartościowość niezależnie od całkowalności transformaty. Zatem zastosowania w DT-24 mają dokładnie potrzebne hipotezy. Identyczność wymaga niepustego wspólnego otwartego pasa; jednostajny zanik działa również dla a=b.
- Reguły przesunięcia, modulacji i skalowania mają właściwe znaki i czynniki; przesunięcie jednostronne wymaga h>=0. Liniowość i splot gwarantują inkluzję, nie równość obszarów. Dla f lokalnie AC ważona funkcja i jej pochodna są w L¹, co uzasadnia zerowanie składników na nieskończonych końcach. Wyższe pochodne: hipoteza obejmuje wszystkie rzędy 0..n. Pierwotne dwustronne: oba przypadki a>0 i a<0, nie dzieli się przez s na osi a=0.
- Splot: wybór reprezentantów borelowskich, Tonelli dla modułu i dopiero potem Fubini dla całki zespolonej. Okresowość prawie wszędzie pozwala iterować równość po przesunięciach zbiorów zerowych; funkcję zerową rozpatrzono osobno.
- Wartość początkowa i końcowa: wyłącznie granice wzdłuż rzeczywistej półosi; dla wartości końcowej nie założono nieuzasadnionej implikacji odwrotnej. Zastosowania nie wymagają uprzedniego istnienia transformaty dowolnego rozwiązania w dowodach jednoznaczności.
- Mellin: zamiana r=exp(-t) ma prawidłowy moduł jakobianu, a mierzalność jest zachowana także dla funkcji Lebesgue'a dzięki lokalnie Lipschitzowskiej odwrotności. Bezpośrednio sprawdzono def:dt-hankel-transform i thm:dt-hankel-plancherel w DT-15: rząd d/2-1, przestrzeń L² z wagą r, początkowa dziedzina o zwartym nośniku oddalonym od zera i unitarne przedłużenie są zgodne.

## Integralność
46 unikatowych etykiet, 26 ref, 2 atlasref, 24 dowody, 16 przykładów, 3 diagramy. Brak brakujących celów lokalnych lub w obu zależnościach; wszystkie środowiska zrównoważone, brak znaków int bez obszaru. Brak zmian TeX. Zależności zachowują bloby:
- chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex: 19604981bfd7bdb9f377169abf13b134244628d9
- chapters/pl/distribution_theory/15-transformacja-fouriera-funkcji-radialnych.tex: 08bcdd95072e05301a79e0c3056bb2846f0146bd

**Druga czysta stabilizacja 2/2 — PASS.** Następny etap: niezależny audyt kontrolny (+1), następnie odbiór techniczny CI i finalnego PDF. Nie uruchomiono CI ręcznie ani nie powtórzono odrębnego odbioru przykładów.
