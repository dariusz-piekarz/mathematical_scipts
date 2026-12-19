# LIE-17 — pierwszy czysty odczyt zmienionych jednostek (09.12.2026)

Migawka 8e88e97ba34f38cb01906c1947412fb9924e5862, źródło e568b6d885c1c6ec65603f7f79d3b70ffd549618. Poprzedni blob 02c558c6f468eb4b15291f7868cfd64b7b8b5bed, raport naprawczy f8ad996d0cbee6e7b800ab5f042fc086feb0103f. Odczyt ręczny API, nie P2. Wszystkie 8 przypiętych źródeł LIE-05/06/10/12/13/14/15/16 mają bloby zgodne z raportem naprawczym. Skrypt KMF 182ed4998ef59dce8c422b072a4652f7b7b7564f niezmieniony. Nie powtarzano historycznych regresji.

## Odczyt lokalny

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Kontekst i wysokość | PASS | PASS | hipotezy LIE-12/14/15 zgodne; korzenie należą do P, baza E daje jednoznaczne całkowite współrzędne w Q, rho w P; zakres lokalnych oznaczeń jawny |
| Funkcja partycji | PASS | PASS | dziedzina P, rodziny na skończonym zbiorze, poza Q_+ zbiór pusty, w zerze jedyna rodzina zerowa |
| Skończoność | PASS | PASS | dodatnia całkowita wysokość ogranicza każdą krotność, jawny zakres sumy |
| P_j | PASS | PASS | zera dopisane według uporządkowania dają injekcję do rodzin P; j=0 jedyna pusta krotka; j=N identyfikacja z P |
| Rekurencja | PASS | PASS | dla j>=1 i gamma w P obie bijekcje są odwrotne, także dla pustych zbiorów; dowód historyczny niezmieniony, potwierdzono tylko stosowalność przy jawnej definicji P_j |
| Nieodwracalność | PASS | PASS | augmentacja jest unitalnym homomorfizmem do Z, obraz 1-e^(-alpha) to 0; jednostka nie może mieć takiego obrazu; alpha niezerowy daje różne wielokrotności w kracie |
| Moduł funkcji | PASS | PASS | skończone nośniki H,G, dwie skończone sumy; działanie na funkcjach o skończonym nośniku jest splotem pierścieniowym; delta e^0 oraz rozdzielność poprawne |
| Funkcja tworząca | PASS | PASS | ((1-e^(-beta_j))B_j)(nu)=P_j(-nu)-P_j(-nu-beta_j)=B_(j-1)(nu); j=0 działa jedynka; wszystkie argumenty w P, współczynniki skończone, brak mnożenia dowolnych funkcji |
| Wzór Kostanta | PASS | PASS | LIE-14 daje A_rho=e^rho C, LIE-15 A_rho F=A_(lambda+rho); e^(-rho) jednostką, CF działa na B, F(CB) to F jako funkcja; właściwy znak w argumencie P, wszystkie wagi w P |
| Klasa modulo Q | PASS | PASS | odbicia zachowują P, nu(h_i) całkowite, iterowanie zachowuje klasę; w(lambda+rho)-(mu+rho) należy do klasy lambda-mu; brak składników poza Q |
| Algorytm tablicowy | PASS | PASS | I_n skończony, b_j niezerowy i nieujemny, u-b_j pozostaje w skrzynce jeśli wszystkie współrzędne nieujemne; inaczej P_j=0; porządek po wysokości dobrze ufundowany, dwie tablice wystarczają; koszt tylko liczby dodawań |
| Algorytm orbity | PASS | PASS | rho+lambda regularna przez LIE-14; trywialny stabilizator zapewnia jednoznaczność w; znak iloczynu odbić to wyznacznik; kolejka skończona i domknięta na generatory, argument nu-(mu+rho) w P |
| A1 | PASS | PASS | lokalny wybór układu, P=Z omega, alpha=2 omega, rho=omega; wzór i przypadki parzystości zgodne z wcześniejszym rachunkiem i LIE-12; poza zakresem oba wkłady znoszą się lub oba znikają |
| A2 | PASS | PASS | prostota daje nieprzywiedlność modułu dołączonego, najwyższy korzeń to rho; jawne odbicia s1(x,y)=(y-x,y), s2(x,y)=(x,x-y) dają wskazane przyporządkowanie sześciu elementów; jedyny dodatni wkład dla m_rho(0) ma znak +; w module trywialnym trzy niezerowe wkłady 2-1-1; uzupełnione typy k_i i mu zgodne z dotychczasowym rachunkiem |

Wynik: teoria 12/12, 4/4 dowodów w zmienionym zakresie; przykłady 2/2 w pierwszym czystym odczycie; R3 i S3 14/14. Brak nowych usterek wymagających edycji. Nie wykonywano od nowa historycznych rachunków KMF-01/02 ani niezależnego A2. Zachowano ich udokumentowane wyniki i potwierdzono zgodność zmienionych fragmentów z wcześniejszymi rachunkami. E0 i DG-01 pending nie są wcześniejszym formalnym E3/DG-01; nie nadano brakujących statusów. Dalszy odbiór ograniczyć do brakującego pokrycia według AGENTS §5.1, bez powtarzania odebranych jednostek tylko dla uzyskania licznika.

TeX bez zmian. Manifest, formalne statusy, nowe CI/PDF i wykonawczy P2 otwarte; uzgodnienie metadanych M/E i inwentaryzacji na aktualnym blobie. Szkic 18 wstrzymany.
