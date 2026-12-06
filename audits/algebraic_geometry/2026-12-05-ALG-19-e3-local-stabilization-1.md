# ALG-19 — pierwsza czysta lokalna stabilizacja po E3/DG-01

Data: 2026-12-05. Źródło: `drafts/pl/algebraic_geometry/19-odmiany-abelowe-jakobiany-izogenie-polaryzacje.tex`. Blob: `1fd41293caa8024a513e6275efa6aa979bbc5403`. Punkt wyjścia: raport 3ebbd03 i poprawki b89abc3.

## Zakres i wynik

- `ga:ex:abelian-picard-infinitesimal`: PASS. Sprawdzono odwracalność funkcji przejścia, iloczyn na potrójnych przecięciach, zgodność znaków przy zmianie trywializacji, wyzerowanie kocyklu przez zmianę trywializacji w przypadku kobrzegu. Równoważność trywialności i zerowania klasy oparta na wcześniejszym twierdzeniu o przestrzeni stycznej Picarda; podstawa Cechowska dzięki acyklicznym przecięciom afinicznym. Argument zachodzi również w charakterystyce 2. Zależność zewnętrzna przez twierdzenie o przestrzeni stycznej: `chapters/pl/algebraic_geometry/15-dywizory-weila-i-cartiera-grupy-picarda.tex`, blob `5a42d552294d3f1057a226698d576a5c1132b152`, etykieta ga:thm:picard-cocycles.
- `ga:ex:abelian-complex-elliptic-lattice`: PASS. Sprawdzono niezależność rzeczywistą 1 i tau, klasy n-torsyjne, rozwinięcie części urojonej: ad Im(tau) - bc Im(tau), zmianę reprezentantów przez kratę, wartości na dwóch generatorach i warunek zerowego radykału. Dla n=1 grupa jest trywialna; dla n>1 oba generatory wyznaczają bazę nad Z/nZ. Doskonałość wynika z zerowego radykału i równych liczebności grupy oraz jej grupy charakterów, przy wartościach w mu_n(C). Wcześniejsze wyniki o formie Riemanna i macierzy okresów pozostają na tym samym blobie.

Oba przykłady: 1/2, bez zmian TeX. Pozostałe 15 przykładów i 53 dowody nie były ponownie audytowane; zachowują wcześniej udokumentowaną kontrolę. Statycznie: 111 unikalnych etykiet, 46 rozwiązywalnych lokalnych odsyłaczy, poprawne zagnieżdżenie środowisk.

Formalne E3 i DG-01 otwarte. Bez CI i PDF. Następnie drugi czysty odczyt tych dwóch przykładów i odrębne potwierdzenie sceptyczne.
