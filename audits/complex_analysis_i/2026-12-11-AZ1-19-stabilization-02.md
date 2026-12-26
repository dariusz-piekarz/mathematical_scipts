# AZ1-19 — druga czysta stabilizacja

11.12.2026. Pełny odrębny odczyt źródła drafts/pl/complex_analysis_i/19-funkcje-harmoniczne.tex na f5711abfca0f021152ce7e1be6aff38f6aa491d3, blob e64f9d0384b4c5d2e0fa493a7ce65878dfd1c5e5. Wiersze 1–933, 14 dowodów, wszystkie definicje, konstrukcje i tekst ciągły. Pierwszy odczyt na identycznym blobie: 2026-12-11-AZ1-19-stabilization-01.md. Drugi odczyt kontrolował zwłaszcza zgodność dziedzin, normalizacje, hipotezy zastosowań, typy i przypadki graniczne.

| Wiersze | Jednostka | R3 | S3 | Kontrola w drugim odczycie |
|---|---|---|---|---|
| 1–44 | Konwencje | PASS | PASS | Identyfikacja izometryczna, rzeczywiste zmienne i składowe, k=0, otwarty U niekoniecznie spójny. |
| 46–61 | Definicja harmoniczności | PASS | PASS | U otwarty, funkcja rzeczywista, dwie pochodne, warunek punktowy. |
| 63–78 | Składowy laplasjan i H(U) | PASS | PASS | Wspólna dziedzina, skalar rzeczywisty, podprzestrzeń z zerem, także dla pustego U. |
| 80–118 | Wirtinger | PASS | PASS | Rozwinięcie obu operatorów daje przeciwne znaki składników mieszanych przy konwencji F_xy=(F_x)_y; znikają na mocy Schwarz dla C². |
| 120–150 | Holomorficzne składowe | PASS | PASS | Istnienie i ciągłość F'', F_y=iF', drugie pochodne F_yy=-F'', F_bar z=0. |
| 152–174 | Pochodna harmonicznej | PASS | PASS | h=2u_z klasy C¹, 2 razy pochodna mieszana Wirtingera daje Delta u/2; kryterium przy rzeczywistej różniczkowalności. |
| 176–233 | Laplasjan złożenia | PASS | PASS | U,V otwarte; p,q harmoniczne i C²; Hessian u w f(z), symetria składników mieszanych. CR daje zerowy składnik mieszany i dwie równe normy kwadratowe. Wzór zachodzi też przy pochodnej zerowej i f stałej. |
| 235–254 | Operator składania | PASS | PASS | T_f oraz T_f^{-1} mają przeciwne dziedziny; jawne obie kompozycje i R-liniowość; nie wymaga spójności. |
| 259–267 | Definicja sprzężenia | PASS | PASS | Obie funkcje rzeczywiste harmoniczne na wspólnym U; kolejność u+iv ustalona. |
| 269–287 | CR i globalne sprzężenie | PASS | PASS | Klasa C¹ wystarcza do odwrotnej implikacji CR; dokładnie hipotezy PDE-03: jednospójny obszar. Stałe rzeczywiste nie zmieniają sprzężenia. |
| 289–329 | Lokalna reprezentacja | PASS | PASS | Homotopia przy dowolnym punkcie bazowym b pozostaje w otwartym dysku; domknięty dysk nie jest potrzebny. Odjęcie v(a) zachowuje holomorficzność, ustala jedyną stałą. |
| 331–364 | Logarytm modułu | PASS | PASS | Bez zer i lokalnie na dysku; nie wymaga globalnego logarytmu ani spójności U. Moduł exp L dodatni, log rzeczywisty. |
| 366–422 | Kryterium pierwotnej | PASS | PASS | W pierwszą stronę F'=u_x-iu_y, w odwrotną oba gradienty części rzeczywistej zgodne. Odcinek pozostaje w dysku; lokalna stałość plus spójność daje jedną stałą na całym U. |
| 424–487 | Charakterystyka jednospójności | PASS | PASS | Warunek 3 stosowany do log modułu każdej niezerującej się f. H ma moduł 1 i jest stała na obszarze; exp d=c istnieje; exp(G+d)=f. AZ1-28 rozlicza również C, bez założenia właściwości obszaru. |
| 489–498 | Przeszkoda globalna | PASS | PASS | Negacja kwantyfikatora uniwersalnego poprawna; lokalność sprzężenia nie oznacza globalności. |
| 503–589 | Regularność i rozwinięcie | PASS | PASS | PDE-03 daje gładkość i analityczność. Delta odległości dodatnia przy niepustym dopełnieniu; punkt radialny dobrze określony poza domkniętym dyskiem. R>r daje warunki Taylora; normalizacja c_0 usuwa urojoną stałą i jednoznaczność holomorficzna daje wszystkie współczynniki. |
| 591–610 | Rozwinięcie trygonometryczne | PASS | PASS | B_n=-Im c_n, znak zgodny z częścią rzeczywistą iloczynu; rho=0 bez 0^0, bo n>=1; granica sum częściowych. |
| 612–665 | Średnie | PASS | PASS | Normalizacja długości 2pi r i pola pi r²; parametryzacja ma szybkość r; rzeczywista część całki Riemanna zespolonej. |
| 667–777 | Charakterystyka średnich | PASS | PASS | PDE-03 wymaga ciągłości i wszystkich dopuszczalnych promieni. r0<r1<R, zatem różniczkowanie w punkcie wewnętrznym, nie na końcu. M ciągła z jednostajnej ciągłości; v przedłużona przez zero całkowalna; czynnik radialny s; dzielenie tylko dla r>0. |
| 779–795 | Wersja C² | PASS | PASS | Jeden wybrany rodzaj średniej, lecz wszystkie małe promienie dla każdego środka, dokładnie w zakresie PDE-03. |
| 800–820 | Mocna zasada | PASS | PASS | Nie zakłada ograniczoności; spójność i lokalne ekstremum wystarczają na mocy PDE-03. |
| 822–863 | Zasada brzegowa | PASS | PASS | Domknięcie zwarte, brzeg niepusty, ekstrema istnieją. Przypadek stały przenosi się na brzeg przez ciągłość; w przeciwnym przypadku żaden ekstremizer nie jest wewnątrz. |
| 865–924 | Dirichlet | PASS | PASS | Ograniczony obszar i ciągłość na domknięciu; różnica harmoniczna. Górna nierówność modułu z ekstremów, dolna z inkluzji brzegu; porównanie i jednoznaczność. |
| 926–933 | Uwaga końcowa | PASS | PASS | Istnienie nie jest wnioskiem; warunek przy nieskończoności pozostawiony AZ1-20. |

Zależności: 13/13 blobów identycznych z pierwszym odczytem; sprawdzono 25/25 różnych celów w ich rzeczywistych plikach, każdy dokładnie raz, 30 wystąpień kwalifikowanych, 17/17 lokalnych, 21 unikatowych etykiet, wszystkie środowiska zbilansowane. W pełnym tekście 13 bezpośrednich zależności nie występuje kwalifikowany odsyłacz zwrotny AZ1-19::. To nie zastępuje globalnego grafu zależności. Mapa blobów: AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85; AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0; AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2; AZ1-05 6222a5802e34522ed653c221130382be4ec78243; AZ1-07 0d5943891f4f73a96bde6b81d0f84c0c32684ed4; AZ1-08 364977f823fb630b0b4527625b960e003c1d8ba8; AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559; AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c; AZ1-28 cc4de72fad9ec9defb980e93293668c87c721271; PDE-03 2312e3e42efd784285c58712f17341ed886f5893; AM2-17 5507706c575403165fc160a952ad7afb9d95403a; AM2-30 41c3fdc8c4243461c7390879b9b590f94d4c3e2c; AM1-30 7e8832a7597bcdcaaddbc15163292db7c4708b11. Zgodność z ITER6 według poprzedniego audytu naprawczego, nie wykonywano nowego pełnego odczytu ITER6.

Wynik: czysty drugi odczyt, R3/S3 osobno PASS w 24 grupach, 14/14 dowodów, 933/933 wierszy. Zero zmian TeX, stabilizacja 2/2. Bez formalnego awansu DK-01/DG-01/E3, aktywacji, CI/PDF, pełnej kwerendy archiwów, centralnych zmian i produkcyjnego resolvera. Następnie odrębny sceptyczny odbiór 2+1 całego rozdziału.
