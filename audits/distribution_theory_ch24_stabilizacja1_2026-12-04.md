# DT-24 — pierwsza czysta stabilizacja ogólna, 04.12.2026

Ponowny pełny odczyt 1958 linii źródła chapters/pl/distribution_theory/24-transformacja-laplacea.tex, blob 4ca5266db90c42893873bc17bd14dc7890e701c5, po korekcie b1f354f264c03d8c9679fc779bc61052117acfc8. Bez zmian źródłowych.

## Kontrola matematyczna i redakcyjna
- Obszary zbieżności: właściwe rozróżnienie całkowalności aż do zera od lokalnej całkowalności na otwartej półprostej, wszystkie przypadki końców skończonych i nieskończonych.
- Holomorficzność i rozwinięcie: majoranty na obu półprostych mają właściwe znaki; iloraz różnicowy z całką po [0,1] uzasadnia zespoloną pochodną; ciągłość względna obejmuje dołączony brzeg i singleton.
- Fourier: czynnik sqrt(2*pi), różnowartościowość i lemat Riemanna–Lebesgue'a; jednostajny zanik przez zwarty obraz w L¹ i skończoną sieć. Poprawiona zgodność gramatyczna zachowana.
- Reguły rachunkowe: przesunięcie s-z, czynnik exp(-hs), skalowanie r^-1 oraz odbicie; pochodne i funkcje pierwotne mają właściwe warunki wagowe i składniki brzegowe. W dwustronnym przypadku pierwotnej a<0 znak minus jest konieczny i obecny.
- Splot: Tonelli przed Fubinim, niezależność od reprezentantów, dopuszczona ścisła inkluzja obszarów zbieżności. Okresowość prawie wszędzie i szereg geometryczny.
- Granice: twierdzenia początkowe i końcowe dla rzeczywistego a; brak bezwarunkowej odwrotności Abelowskiego. Zastosowania do ODE i Volterry oddzielają formalny rachunek od weryfikacji istnienia i jednoznaczności.
- Mellin: r=exp(-t), właściwy znak w pochodnych i jakobian. Hankel: odrębne jądro, waga r i unitarne przedłużenie, bez utożsamiania z Laplace'em.

## Kontrola strukturalna
Programowo potwierdzono 24 środowiska proof, 16 przykładów, 3 diagramy TikZ, 46 unikatowych etykiet, 26 ref i 2 atlasref. Wszystkie cele odsyłaczy występują w DT-24, DT-09 lub DT-15; stos środowisk LaTeX zrównoważony. Kontrola zakazanych wariantów terminologicznych (mapa, dual, projektywny, włożenie, włóknienie) bez trafień. Diagramy odczytane źródłowo, bez odbioru wizualnego PDF.

Zależności bez zmian:
- chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex: 19604981bfd7bdb9f377169abf13b134244628d9
- chapters/pl/distribution_theory/15-transformacja-fouriera-funkcji-radialnych.tex: 08bcdd95072e05301a79e0c3056bb2846f0146bd

**Stabilizacja ogólna 1/2 — PASS.** Odrębny wcześniejszy bezpośredni odbiór przykładów zachowuje ważność na tym samym blobie; nie dopisano powtórnego audytu E3. CI i kontrola finalnego PDF nadal otwarte; CI nie uruchamiano ręcznie.
