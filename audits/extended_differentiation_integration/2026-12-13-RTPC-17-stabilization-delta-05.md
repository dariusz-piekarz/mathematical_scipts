# RTPC-17 — stabilizacja delty 5 (13.12.2026)

Przydział RTPC-17; baza 5286620e223886eeac556eee2662b81cff97d607; źródło 72208e8feab3dc4efc91b63307376c4ea37b93b6, bez zmian. AGENTS, standardy DG-01, DK-01, E3, CI, terminologia, plan globalny, pilotaż i rejestry odczytane. Porównanie 47 środowisk z poprzednim blobem 5d0f92c23cfc2664075eaa38dba145e85887e53c: różne wyłącznie jednostki 32,33,40,41, pozostałe 43 identyczne. Aktualne bloby siedmiu zależności zgodne z deltą 4. Bez ponawiania obliczeń AM2 i odebranych przykładów.

## Cztery poprawki — czysty odczyt po zmianie

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| def:gradient14 | PASS | PASS | Zespolona H w rzeczywistej strukturze Hilberta, otwarte U i x, D_R do R, reprezentacja Riesza w tej strukturze i niezmieniona norma. |
| ex:quadratic-energy14 | PASS | PASS | Wspólne ciało K, konwencja pierwszego argumentu, jawna samosprzężoność, J rzeczywiste, reszta z ograniczonego A, koercja daje domknięty i gęsty obraz; również H=0. |
| prop:weak-to-strong-derivative14 | PASS | PASS | w(t) w Y', ciągłość normowa, zupełność Y', ewaluacje rozdzielają punkty, odwrócone granice całki dla ujemnych przyrostów; bez założenia normowej ciągłości krzywej. |
| ex:weak-not-norm-derivative14 | PASS | PASS | Sufit daje dodatni całkowity indeks, e_n mają normę 1, x'(e_n) dąży do zera przez Riesza i sumowalność kwadratów, norma ilorazu nie dąży do zera. |

4/4 lokalnych czystych odczytów, nie pełne 2+1. Dwa przykłady przygotowane do sceptycznego potwierdzenia.

## Odrębny sceptyczny odbiór po dwóch odczytach lub po 1+1

| Jednostka | R3 | S3 | Próba podważenia hipotez/wniosku |
|---|---|---|---|
| prop:complex-real14 | PASS | PASS | R-liniowość nie wystarcza: konieczna komutacja z mnożeniem przez i; obie struktury normowe identyczne, jedyność rzeczywistej pochodnej wyklucza innego kandydata. |
| def:weak-curve-derivative14 | PASS | PASS | Zbieżność wszystkich skalaryzacji nie gwarantuje elementu X; definicja żąda v w X, a słaba-* żąda w w Y'. Wymóg granicy dwustronnej jest wspólny dla obu ciał. |
| prop:bastiani-linear14 | PASS | PASS | Nie użyto całki w niezupełnej F; wypukłe otoczenie kontroluje cały odcinek przy obu znakach t, ciągłość df w (x,k) daje jednostajną granicę skalarną; rozdzielanie przez ciągłe funkcjonały wymaga lokalnej wypukłości i Hausdorffa, oba założenia obecne. |
| ex:integral-functional14 | PASS | PASS | Dowód nie używa skończoności miary, u-g i h należą do L2, funkcjonał ograniczony, reszta o normie kwadratowej, reprezentacja niezależna od klas; dla H=0 brak problemu z granicą. |
| ex:scalar-not-weak-derivative14 | PASS | PASS | Dwa znaki t dają ten sam iloraz v_n; granica wszystkich testów l1 odpowiada elementowi l∞, nie c0; rozróżnienie topologii i normy poprawne. |
| rtpc:ex:bastiani-not-frechet | PASS | PASS | Jednostajność w t dla ustalonego h wynika z ogona h, lecz nie jednostajność po h; a_j→0 gwarantuje f w c0 i rzeczywisty ciąg przyrostów do zera, D_G(0)=I_E jest jedynym kandydatem. |

3 jednostki teorii ukończyły 2+1 na zgodnych blobach, 3 przykłady ukończyły 1+1. Razem z wcześniejszymi odbiorami: 9/11 jawnych przykładów; pozostały ex:quadratic-energy14, ex:weak-not-norm-derivative14 po pierwszym czystym odczycie. Nie nadajemy E3 (rachunki w tekście i technika otwarte).

## Dalszy odczyt stabilizacyjny, bez otwierania już odebranych zakresów

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| prop:chain-fails14 | PASS | PASS | Drugi czysty odczyt po delcie 2; f ciągła globalnie, krzywa gładka, D_G zerowy, pochodna złożenia 1/2, brak reguły dotyczy pochodnej punktowej. |
| thm:l1-gateaux14 | PASS | PASS | Drugi czysty odczyt po delcie 3; dominujący szereg niezależny od t, suma różnic jest ilorazem normy dzięki bezwzględnej zbieżności, normę funkcjonału osiąga pierwszy wektor, h^(n)→0 niezerowe. |
| lem:ftc-banach14 | PASS | PASS | Drugi czysty odczyt po delcie 3; wspólne rozdrobnienie i jednostajna ciągłość gwarantują kryterium Cauchy'ego; skalarne twierdzenie o wartości średniej z Hahn–Banachem daje oszacowanie, sumy teleskopują. |
| thm:hilbert-norm14 | PASS | PASS | Drugi czysty odczyt po delcie 4; realna pochodna kwadratu normy, pierwiastek stosowany tylko w punkcie dodatnim, H=0 osobno. |
| def:complex-differentiability14 | PASS | PASS | Drugi czysty odczyt po delcie 4; reszta typu F, parametr zespolony, jednoznaczność z granic kierunkowych, pusty warunek graniczny dla E=0. |
| thm:scalar-curve-derivative14 | PASS | PASS | Drugi czysty odczyt po delcie 4; X' zupełna niezależnie od refleksywności X, Y Banacha, pełne granice skalarne ustalają wartości D i w, kanoniczne zanurzenie rozstrzyga reprezentację. |
| def:bastiani14 | PASS | PASS | Drugi czysty odczyt po delcie 4; ilorazy określone przez otwartość, jedyność przez Hausdorffa, wspólna ciągłość i jawna ciągłość f. |
| rtpc:prop:bastiani-comparison | PASS | PASS | Drugi czysty odczyt po delcie 4; w skończonym wymiarze funkcjonały współrzędnych są ograniczone, suma skończona kontroluje normę operatorową, punktowe twierdzenie Gâteaux nie wymaga zupełności; E=0 osobno. |
| uwaga końcowa | PASS | PASS | Drugi czysty odczyt po delcie 4; nie utożsamia obu rachunków, odsyłacz do RTPC-22 zachowany. |

9 jednostek gotowych do odrębnego sceptycznego odczytu. Nie nadawano im 2+1 w tej samej sesji.

## Rozliczenie AM2 i pozostałe delty sekcji 4–6

Porównano pełne środowiska wraz z dowodami z AM2-15/16 po normalizacji białych znaków i usunięciu wyłącznie deklaracji label. 6/17 bloków z etykietą ma2 identycznych: ma2:def:frechet, ma2:thm:frechet-gateaux, ma2:prop:frechet-uniform, ma2:ex:frechet-counterexample, ma2:prop:lipschitz-derivative, ma2:cor:lower-increment. Pierwsze cztery rozliczone w partii 1. Dwa ostatnie mają ten sam kontekst rzeczywistych przestrzeni unormowanych, otwarte U; odpowiednio lokalne otoczenie Lipschitza i niepusty wypukły V z ograniczeniem Df-A z poprzedniego twierdzenia. Zachowano ich odbiór AM2; nie ponawiano rachunków. Pozostałe 11 bloków adaptowane, nie przypisujemy im automatycznie całego odbioru.

| Jednostka | R3 | S3 | Lokalny czysty odczyt adaptacji/nieodebranego zakresu |
|---|---|---|---|
| uwaga po thm:l1-gateaux14 | PASS | PASS | Kontekst normy l1 i standardowych e_n, dla zerowej współrzędnej brak granicy dwustronnej; odróżnienie od przypadku wszystkich współrzędnych niezerowych. |
| prop:sum-linear14 | PASS | PASS | Typy reszt i operatorów, kombinacja liniowa, złożenie z ograniczonym T, funkcja afiniczna, żadna zupełność nie jest potrzebna. |
| thm:chain14 | PASS | PASS | k→0 w F z oszacowania, przypadek k=0, BA ograniczony, lokalne kule, zgodność dziedzin. |
| thm:bilinear14 | PASS | PASS | Norma maksimum, reszta kwadratowa i ograniczoność części liniowej, pochodna pary w punkcie p, złożenie z B. Zachowano lokalny dowód odbioru poprawionego p z partii 3. |
| def:c1-14 | PASS | PASS | Pochodna w każdym punkcie, ciągłość w normie operatorowej, dziedzina otwarta, obie przestrzenie unormowane. |
| thm:mean-value14 | PASS | PASS | Odcinek w U, ciągłość krzywej i jej pochodnej na domkniętym przedziale z jednostronnymi końcami, F Banacha, normy sum Riemanna i granice. |
| ma2:thm:mean-value-inequality | PASS | PASS | Ciągłość krzywej na odcinku, pochodna tylko we wnętrzu, niezależny lemat RTPC-19 bez zupełności, przypadek x=y osobno. |
| ma2:cor:derivative-lipschitz | PASS | PASS | Wypukłość zapewnia odcinki, ograniczenie lokalne z ciągłości Df nie wymaga zwartości kuli, druga teza niezależna od V i M. |
| ma2:thm:linear-approximation-bound | PASS | PASS | g(z)=f(z)-Az, ograniczony operator A, pochodna Df-A, zastosowanie wniosku Lipschitza. Redakcyjna drobnostka: nazwanie prop:sum-linear14 twierdzeniem zamiast stwierdzeniem; cel i znaczenie odsyłacza prawidłowe, odnotowano bez zmiany źródła. |
| ma2:cor:quadratic-remainder | PASS | PASS | F Banacha, całka z różnicy operatorów zastosowanej do h, oszacowanie Lt||h||², h=0, stała 1/2. |
| thm:continuous-gateaux14 | PASS | PASS | Istnienie pochodnych krzywej także jednostronnie daje jej ciągłość, ciągłość D_G daje ciągłość pochodnej krzywej, F Banacha, supremum kontrolowane przez ciągłość w p. |
| rtpc:thm:gateaux-point-continuity | PASS | PASS | Lokalna kula, h=0, pochodne jednostronne dają ciągłość krzywej, ograniczenie przez epsilon||h||, zastosowanie niezależnego lematu RTPC-19, bez zupełności. |

Dwanaście jednostek lokalnie czysto odczytanych; nie przypisano im automatycznie pełnej 2+1 na podstawie odbioru AM2. Raporty partii 2–4 dokumentują wcześniejsze fragmenty, ich dokładne pokrycie i ewentualny brak drugi/sceptyczny odczyt rozliczyć na poziomie jednostki, nie pełnego rozdziału. Rachunek optymalności 1/2 i podpis rysunku paraboli pozostają do formalnego rozliczenia kontekstu, bez ponawiania odebranych obliczeń.

## Technika i punkt wznowienia

Na commicie 5286620: 49120021255 FA-14 migrated i 49120021275 regresje migracji completed/success; resolver 49120021321 in_progress przy odczycie; grading terminology 49120021317 success, 49120027074 failure (przyczyna drugiego przebiegu nieustalona). Brak nowej zmiany TeX, 57 etykiet zachowanych. Brak lokalnego checkoutu i wizualnego potwierdzenia PDF. Nie nadawano formalnego E3/DG-01.

Następnie: sceptyczny odbiór 2 przykładów oraz 9 jednostek teoretycznych gotowych po dwóch odczytach, drugi odczyt dwóch jednostek teoretycznych delty 4 (gradient i słaba→normowa), rozliczenie dokładnego pokrycia dwunastu jednostek sekcji 4–6 i rachunków w tekście. Bez ponawiania zamkniętych jednostek lub zgodnych bloków AM2. Potem odbiór techniczny i PDF.
