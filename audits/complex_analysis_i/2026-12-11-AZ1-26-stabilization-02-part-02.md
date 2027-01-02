# AZ1-26 — druga stabilizacja, partia 2/3

11.12.2026. Wejście e1d47f33c3cfc40d01e7e28c714a30d557ef923b, blob 39f3eac7553a2c262bbd8e58e89503203e320c42. Odrębny drugi odczyt wierszy 480–1007: 528 wierszy, 10 grup, 6 dowodów. Sekcja identyczna znak w znak z wersją po rewalidacji pierwszej rundy. R3 i S3 rozliczone osobno; bez nowych defektów i zmian TeX.

| Wiersze | Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|---|
| 480–542 | Przypomnienie DG | PASS | PASS | Rzeczywista dwuliniowość i symetria Re(v ū), gładkość i dodatnia określoność, współczynnik 4, norma z czynnikiem 2; długość na skończonym podziale, odległość na spójnej rozmaitości bez brzegu, K=-1 przy tej normalizacji. |
| 543–568 | Definicje metryk | PASS | PASS | Niezerowość mianownika, wartość modułu w [0,1), dziedzina artanh, nieujemność i skończoność. |
| 570–615 | Identyfikacja odległości | PASS | PASS | Tożsamość 1-r² i wzór cosh(2 artanh r), przypadek r=0, identyczność z wzorem DG-13 dla B², różnowartościowość cosh na [0,∞), zgodność topologii. |
| 617–664 | Metryka pseudohiperboliczna | PASS | PASS | Transformacja tanh(d/2) zachowuje symetrię i zerowanie, argumenty A,B nieujemne, mianownik >=1, wzmocniona i zwykła nierówność trójkąta; kule o promieniach 0<s<1 tworzą bazę. |
| 666–730 | Zupełność | PASS | PASS | Ograniczoność ciągu Cauchy'ego z uwzględnieniem N=1, promień tanh(M/2)<1, podciąg w zwartym dysku wewnętrznym, przejście od podciągu do całego ciągu; próg tanh(epsilon/2) daje zupełność drugiej metryki, logarytm rozbiega się przy brzegu. |
| 732–791 | Kontraktywność | PASS | PASS | Dwupunktowa nierówność Schwarza–Picka, ścisła monotoniczność artanh, z≠w przy równości; Df(z)v=f'(z)v, właściwe normy w różnych przestrzeniach stycznych, reguła łańcuchowa i całkowanie na podziale. |
| 793–881 | Izometrie | PASS | PASS | Sprzężenie i automorfizmy zachowują obie metryki; H=varphi_b∘I ustala zero, zachowuje moduł i odległość euklidesową; bazę uzyskano z punktów 1/2 oraz i/2 bez założenia liniowości H; współrzędne wymuszają H(z)=eta z lub eta z̄, bijektywność jako wniosek. |
| 882–915 | Geodezyjne i ich obrazy | PASS | PASS | Maksymalność i jednostkowa prędkość, warunek gamma(0)=0 w formule radialnej, gamma'(0)=eta/2 i norma 1, jednoznaczność danych początkowych, opis ortogonalnych okręgów. |
| 917–993 | Parametryzacja | PASS | PASS | Równość różniczkowa Schwarza–Picka i polaryzacja, gładka odwrotność, zachowanie koneksji i prędkości; 1-pq>0, wzór różnicy tanh, odległość |s-t| także przy s=t; a=gamma(0), eta=2v i właściwa kolejność składania. |
| 994–1007 | Odcinek minimalny | PASS | PASS | a≠b gwarantuje varphi_a(b)≠0, T dodatnie i skończone, koniec w b, długość T równa odległości, przy a=b krzywa stała. |

## Zależności i zakres

6/6 blobów na gałęzi AZ I zgodnych z poprzednimi raportami:
- AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- AZ1-04 059e3ade09bfe6f1c89a98e166491d271a61fd65
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559
- DG-11 e7bc28c89740e9e183277abbfdd16862397def6c
- DG-13 b4b63a78e859a905f7fb728a2bc930c16c8afc87
- DG-14 733cfb374101c82466412d60486491dfbe409581

6/6 lokalnych i 15/15 kwalifikowanych wystąpień (14 celów) rozpoznano na odczytanych źródłach. 8 etykiet w zakresie. Standardy i cztery rejestry zgodne blobami z poprzednim etapem. Nie ponawiano odczytów sekcji 1–3 ani globalnego audytu DG. Druga stabilizacja narastająco 31/41 grup, 11/13 dowodów, 1007/1213 wierszy, 2/3 partii. Pełne rundy nadal 1/2. Bez zmian TeX, nowych przykładów, aktywacji, awansów formalnych, CI/PDF i ITER6. Pełne archiwa, centralne rejestry i produkcyjny resolver pozostają otwarte. Następnie druga stabilizacja 3/3 — sekcja 5, dwa dowody, 10 grup i domknięcie drugiej rundy.
