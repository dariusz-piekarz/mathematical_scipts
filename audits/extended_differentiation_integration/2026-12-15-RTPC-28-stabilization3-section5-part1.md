# RTPC-28 — trzeci przebieg stabilizacji, sekcja 5, partia 1 (15.12.2026)

Kontynuacja po sekcji 4. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: def:bochner-sobolev15b i thm:bochner-sobolev15b; dwie jednostki i jeden dowód.

- Definicja — PASS: klasy Bochnera na skończonym przedziale, wszystkie 1≤p≤∞, rzeczywiste funkcje testowe wystarczają również nad C. Włączenie Lp w L1 z uwzględnieniem obu krańców p, ograniczoność testów i ich pochodnych, silna mierzalność iloczynów, niezależność całek od reprezentantów. Pochodna dystrybucyjna nie jest utożsamiana z punktową pochodną słabą.
- Reprezentacja implikuje tożsamość dystrybucyjną — PASS: przedłużenie g zerem na końcach, pierwotna Bochnera G jest normowo bezwzględnie ciągła, G'=g prawie wszędzie. Skalaryzacja i całkowanie przez części z testami znikającymi przy końcach, całkowalność obu iloczynów i rozdzielanie punktów przez dual dają równość w X. Stały składnik nie wnosi wkładu.
- Implikacja odwrotna — PASS: w=f−G jest całkowalna, zerowanie całek z pochodnymi testów. Wybór testu psi_0 o całce 1 oraz c jako całki w psi_0, pierwotna testu o całce zero ma zwarty nośnik, zatem całki z (w−c) razy dowolny test są zerowe. Dla każdej skalaryzacji argument z jądrem wygładzającym o nośniku wewnątrz przedziału i punktami Lebesgue'a daje zerowanie prawie wszędzie. Silna mierzalność zapewnia wspólną domkniętą ośrodkową podprzestrzeń poza N_0, przeliczalna rodzina normująca z Hahn–Banacha pozwala usunąć sumę zbiorów wyjątkowych i otrzymać w=c jako równość w X prawie wszędzie. Przypadek podprzestrzeni zerowej uwzględniony.
- Jednoznaczność i regularność — PASS: dwa ciągłe reprezentanty równe prawie wszędzie są równe również na końcach; pochodna normowa reprezentanta istnieje prawie wszędzie, więc dwa reprezentanty pochodnej są równe prawie wszędzie. Nie wykorzystano RNP.

Potwierdzono trzy jawne cele odsyłaczy: RTPC-22 def:bochner-lp15b i thm:pettis-meas15b (blob 0fd7a8e40ecd2149f495e405b1580a33b9b29aff; także rzeczywistą konstrukcję funkcjonałów normujących o normie 1 w dowodzie), lokalny thm:bochner-lebesgue-differentiation15b. Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan po partii 1: 30/36 jednostek, 23/27 dowodów, 5/5 przykładów. Czyste stabilizacje globalne 1/2, DG-01 in_progress, E0. Partia 2 objęta tym samym krokiem wykonawczym.
