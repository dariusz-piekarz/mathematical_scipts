# Ciągi i szeregi funkcyjne — drugi czysty odczyt stabilizacyjny

05.12.2026. Projekt 61b585fe2af4a3753679e4d8f7e4445cf19a7034, połączenia 441f8ba4cf89708e339df3a0a53f8eb346383627. Migawka zależności c2ec9064fe3a0d5796c1927a379750e7d6720936. Porównanie z pierwszym odczytem (8d182261b563c49c055fce88471ee1a183df10af): wyłącznie raport AT i rejestr kontekstowych rozstrzygnięć terminologicznych; aktywne AM1 i oba projekty niezmienione. Odrębny pełny odczyt, kontrola od strony konkluzji i koniecznych przesłanek.

## Dowody (14/14)
1. uniform-supremum: jeżeli kres jest nieskończony dla nieskończenie wielu n, zbieżność niemożliwa; dla skończonych kresów nierówność ≤, nie = przy maksimum nieosiąganym. Oba kierunki i dobór epsilon/2 poprawne.
2. uniform-cauchy: nie wolno zakładać ograniczoności samych f_n. Dowód działa również np. po dodaniu dowolnej wspólnej funkcji nieograniczonej. Punktowe istnienie granicy z zupełności R/C; poprzednie ma1:thm:bounded-functions-complete dotyczy węższego zakresu, więc tu dowód nie zakłada tego wyniku ani nie powiela jego twierdzenia.
3. uniform-continuity-limit: kwantyfikatory jednostajnej ciągłości zgodne z AM1-16; wspólny indeks N przed wyborem delta. Wszystkie trzy składniki oszacowania <epsilon/3; w przypadku x0 izolowanego wniosek także zachodzi.
4. local-compact-uniform: nie wymaga lokalnej zwartości ogólnej przestrzeni; dowód pierwszej implikacji przez ciąg punktów i n_j≥j. W dowodzie zachowania ciągłości każdy ciąg wraz z granicą daje zbiór ciągowo zwarty również przy powtórzeniach. Odwrotność lokalna ograniczona do otwartego X w R/C; każda kula domknięta zawarta w X jest ciągowo zwarta (BW i granica modułów).
5. dini: monotoniczność rosnąca względem n daje f_n≤f przez granicę; różnice f−f_n maleją. Argument podciągowy dotyczy dowolnego ustalonego m, nie wymaga wspólnego progu w m; zmiana znaku pokrywa wariant malejący.
6. function-series-cauchy: warunek wszystkich p≤q, p−1 oraz zamiana kolejności m,n; p=q konieczne, ale nie wystarczające do zbieżności.
7. weierstrass-test: majoranty nieujemne sumowalne, oszacowanie ogona niezależne od x i górnego indeksu q. Także szereg modułów spełnia Cauchy'ego; dla pustej dziedziny zbieżność automatyczna, definicja normalnej zbieżności ograniczona do niepustej.
8. continuous-function-series: ciągłość skończonych sum, potem granica jednostajna na X lub na każdym ciągowo zwartym K; nie założono globalnej jednostajnej zbieżności dla tej drugiej wersji.
9. summation-parts: rozwinięcie a_n=A_n−A_(n−1), skrajne wyrazy i p=q; rzeczywisty mnożnik i zespolony a_n są zgodne.
10. uniform-dirichlet: odjęcie dwóch sum początkowych daje 2M, nierosnące b_n≥0 umożliwia znak różnic; dla M=0 wszystkie a_n=0. Oszacowanie nieskończonego ogona po ustaleniu x i p, q→∞.
11. uniform-abel: monotoniczność może mieć inny kierunek dla każdego x, suma modułów różnic nadal równa modułowi różnicy końców; 3B·epsilon/(6B)≤epsilon/2, bez dzielenia przez B=0.
12. cauchy-hadamard: R wyznaczone przez limsup, w środku i przy R=0 nie stosuje się mnożenia 0·∞; dodatni rho, skalowanie kresów w rozszerzonej prostej, kryterium pierwiastkowe w obu kierunkach. Na r<R dokładny dobór majorant, normalność i jednostajność, r=0 osobno, skończony r także przy R=∞. Nie rozstrzyga brzegu ogólnie.
13. power-ratio: zbieżność i rozbieżność dla promieni po przeciwnych stronach 1/ell wymuszają równość promieni z poprzednim twierdzeniem. Dla ell=0 wyklucza każdy skończony R, dla ell=∞ wyklucza każdy R>0; niezerowość od pewnego indeksu zgodna z AM1-09.
14. power-abel-boundary: warunek 0<R<∞, zbieżność w konkretnym punkcie brzegu, po podstawieniu c_n i t^n wszystkie hipotezy Abela spełnione, ciągłość granicy na [0,1] i wartość końcowa S*. Nie twierdzi pełnej granicy po dowolnych drogach.

## Przykłady (8/8) i treści ilustracyjne
- function-powers: x=0, x=1, 0<x<1, r=0 i 0<r<1; oszacowanie supremum wynika z monotoniczności potęgi i ciągłości. Rysunek odpowiada granicy punktowej, nie wykresowi błędu; czerwone punkty mają poprawną interpretację.
- dini-hypotheses: mianownik dodatni, nierosnąca zależność od n, nierówność przez nx≤1+nx; przykład i oba kontrprzykłady spełniają wskazane hipotezy. Nie wymaga dodawania nowego przykładu wyłącznie dla liczby przypadków.
- function-geometric: twierdzenie AM1-09 obejmuje również indeks 0 i q=0; ogon z M_n=r^n, r=0 poprawnie z konwencją. Brak jednostajności z warunku koniecznego dla wyrazów.
- series-types: teleskopowanie działa również w x=0 i x=1 (potęga zerowa zgodnie z konwencją); v_n(k) ma dokładnie jeden niezerowy składnik; po N suma reszty 0 dla k≤N i 1/k dla k>N, maksimum przy N+1. Moduły identyczne; harmoniczny rozbieżny. Stałe naprzemienne korzystają z kryterium Leibniza, nie z dowodu wymagającego bezwzględności.
- uniform-dirichlet: wszystkie sumy początkowe 0/1, supremum 1/n, n+x≤2n dla n≥x; w każdym ustalonym x brak bezwzględności, bez twierdzenia o zbieżności normalnej.
- uniform-abel: szereg liczbowy z kryterium Leibniza, jednostajny jako stałe, x^n monotoniczne i ograniczone także w 0 i 1. Suma ciągła, bez utożsamiania z log przed konstrukcją.
- power-radii: z^n, z^n/n, z^n/n², n!z^n i z^n/n!: promienie odpowiednio 1,1,1,0,∞; przykłady brzegowe dotyczą rzeczywiście punktów brzegu, p=2 zbieżny zgodnie z AM1-09.
- abel-boundary-converse: szereg geometryczny z q=−z ma sumę 1/(1+z) wewnątrz; t→1− daje 1/2, ale w z=1 sumy 1,0 nie mają granicy.
Treści śródtekstowe: jednoznaczność granicy, p=q jako warunek konieczny, porównanie normalności z majorantami, oszacowanie reszty szeregu potęgowego i zapowiedź dalszej teorii zgodne z twierdzeniami. Rysunek oceniony źródłowo; skład i kolizje tekstu jeszcze nie.

## Powiązania i język
Projekt exp nie zmienia definicji, prawa dodawania ani dowodu Cauchy'ego; ogon od N+1 ma ilorazy R/(n+1)≤1/2 dla n≥N+1 przy N+2≥2R. Oszacowanie Lipschitza jest nadal przydatne. Projekt sin/cos korzysta z porównania podszeregów dodatnich i ciągłości sumy, nie z trygonometrii jeszcze nieustalonej. Wzór Eulera i ciągłość części rzeczywistej i urojonej pozostają prawdziwe; brak cyklu. Projekt późniejszych całek ma właściwe granice i różniczki; dalszy plan różniczkowania i aproksymacji nie jest pełnym tekstem do odbioru. Terminologia ciągowo zwarty, ciąg, ciało i notacja są zgodne z wcześniejszymi rozdziałami. Brak koniecznych poprawek. 

Wynik: stabilizacja 2/2 na niezmienionych projektach. Do wykonania osobny sceptyczny odbiór E3/DG-01 (ten sam audytor, nie niezależny człowiek). Bez integracji, CI, PDF i formalnych statusów.