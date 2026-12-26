# RTPC-01 — pierwsza stabilizacja (13.12.2026)

Właściciel: RTPC-DK01-01-2026-12-13. Odczyt po naprawach: wejście 4581d3359c847349d9892ab159fba2c11b4aeb7a, korekta redakcyjna 9ae0b67089a83259b5c22765cbe69287c89229d3 (wprowadzenie gęstości przed użyciem, termin „otoczenie przekłute”, monotoniczne przejście graniczne). Odczyt z korektą nie liczony jako czysty. Następnie odrębny pełny odczyt 416 pozycji wierszowych źródła chapters/pl/extended_differentiation_integration/01-pochodne-uogolnione.tex, blob 16e4c983e4f6ecf1f1ce92730d8e907e961d178e, po ostatnim zapisie. Brak kolejnych poprawek w tym odczycie.

## Pokrycie i wynik pierwszego czystego odczytu

| Zakres wierszy | Jednostka | R3 | S3 | Uzasadnienie odbioru |
|---|---|---|---|---|
| 11–28 | rtpc:def:dini | PASS | PASS | Nieosobliwy przedział, typ H, wartości rozszerzone, granice jednostronne w końcach, cztery pochodne w środku. |
| 29–56 | rtpc:prop:dini-relations | PASS | PASS | Dwa niepuste przedziały dla małego r; min/max kresów i monotoniczne granice; równość skończonych liminf/limsup daje warunek epsilon. |
| 57–63 | przykład H=|x| | PASS | PASS | Zgodny z poprzednim rachunkiem; argumenty i znaki, rozróżnienie czterech pochodnych oraz brak zwykłej pochodnej. |
| 68–117 | rtpc:thm:dini-measurability | PASS | PASS | Otwarte U_r, ciągłość Q_r, neutralne wartości rozszerzeń dla supremum/infimum, gęstość wymiernych i niepuste zbiory dopuszczalnych przyrostów; przeliczalny indeks n w granicach; warunek równości i skończoności borelowski. |
| 122–142 | it:def:approx-derivative | PASS | PASS | Miara, typ E, punkt, przedział, wartość L, zbiory wyjątkowe borelowskie, gęstość zero. |
| 153–172 | it:lem:approx-derivative | PASS | PASS | Przecięcie dwóch zbiorów gęstości jeden, wykluczenie punktu x w ilorazach; sprzeczność trójkąta; skalary rzeczywiste, oszacowanie działa również dla obu zerowych skalarów. |
| 174–251 | it:lem:approx-derivative-calculus | PASS | PASS | Tożsamość iloczynu i trzy składniki błędu; ograniczoność F na zwartym przedziale; reszta e(y) dla złożenia również przy F(y)=F(x); wybór eta i promienia; lokalna niezerowość G, odwrotność i iloczyn. |
| 253–308 | it:ex:approx-not-ordinary | PASS | PASS | Korzystano z rachunku zapisanego w raporcie naprawczym. Sprawdzono dobre określenie sumy, rozłączność i lokalną skończoność, przypadek N=1, ciągłość w 0 i porównanie dwóch ciągów przyrostów; oszacowanie gęstości stosuje się do każdego małego rho. Bez ponownego przeliczania szeregu. |
| 311–413 | rtpc:thm:approx-measurability | PASS | PASS | Ciągłe przedłużenie, borelowska B na dwóch częściach dziedziny, Tonelli dla ograniczeń borelowskich miar i nieujemnych części; skończone średnie, translacja i gęstość, oszacowanie kwadratu, przejście z promieni dyadycznych na dowolne, wyłączenie ±pi/2, zbieżność i mierzalność granicy na C. |

Tekst ciągły 1–10,64–67,118–121,143–152 i pozostałe odstępy/struktura rozdziału objęte odczytem. Lokalność wynika z identyczności zbiorów złych ilorazów w małym otoczeniu; zwykła pochodna daje ich lokalną pustkę. Odsyłacz do Perrona jest tematyczny, nie jest przesłanką żadnego dowodu RTPC-01.

## Zależności i status

ME-04 5909ede35bd1d0a5aede12c5c994003fd69d88a2 (def:lebesgue-outer, thm:invariance-lebesgue); ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f (thm:tonelli-12); RTPC-07 6d6fdbe18898386190b1e72c17001216dc9dd665 (it:lem:perron-order); wszystkie zgodne z raportem naprawczym. Książka 0acf646a9051826925d54eade9d6fead35e1a3ac, włączenie RTPC-01 i makro atlasref sprawdzone. 9 deklaracji etykiet zachowanych, 5/5 celów ref/atlasref znalezionych, środowiska sparowane. Znany defekt słowa „dodatnie” w RTPC-07 pozostaje osobnym zgłoszeniem, bez wpływu na dowody RTPC-01; nie zmieniano RTPC-07.

Pierwsza czysta stabilizacja teorii 7/7 jednostek, 5/5 dowodów; pierwszy czysty odczyt przykładów 2/2 (ścieżka 1+1). R3 i S3 na tym odczycie 9/9 osobno. Nie nadano formalnego DG-01/E3 ani końcowego DK-01. Następnie drugi czysty odczyt teorii 7 jednostek i 5 dowodów bez ponawiania przykładowych rachunków ani dodatkowej drugiej stabilizacji przykładów, potem sceptyczny odbiór obu zakresów. CI/PDF i formalne rejestry otwarte. Nie uruchomiono CI; nie zmieniano pozostałych źródeł i wspólnych rejestrów.
