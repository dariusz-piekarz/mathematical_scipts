# ALG-04/06 — dwa przykłady i ilustracje

Zakres zatwierdzony przez użytkownika: normalizacja parasola Whitneya w ALG-04, węzły powierzchni kubicznej Cayleya w ALG-06 i przypięcie odzyskanych oryginałów. Baza: `1ce7699d15ca07c208da807173c1795df320ab6b`.

| Zakres | Etykieta | Blob przed zmianą | Blob po zmianie |
|---|---|---|---|
| ALG-04, normalizacja i przekroje | `prz:ga4-whitney-normalizacja` | `36f34e42d5cb7fcb8c944e5c207b21ebb4196244` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` |
| ALG-06, węzły i stożki styczne | `prz:ga6-cayley-wezly` | `495bc938d7f13f9ef5b1906ffac7b08e26ab96da` | `6ca2a0ebab41272f9fe760022f040f85057b8af4` |

- **Odczyt naprawczy:** odróżniono zbiór punktów rzeczywistych od obrazu punktów rzeczywistych normalizacji i krotności schematowej przekroju. Odseparowano mapę afiniczną Cayleya od domknięcia rzutowego i od twierdzenia wymagającego gładkości.
- **Bezpośredni odczyt delty E3/DG-01 (direct_e3_review):** przykłady z rachunkiem 2/2; samodzielna nowa teoria/twierdzenia 0/0. Zweryfikowano jądro podstawienia przez parzystość, ułamki i całkowitość oraz trzy rodzaje przekrojów. Dla Cayleya sprawdzono gradient, przypadek w=0, rozwinięcia w czterech punktach i sygnaturę. SymPy i numeryczne sprawdzenie oryginalnych próbek potwierdziły równania warstw i stożków stycznych.
- **S3 delty:** oba przykłady mają jawne pola, dziedziny, współrzędne, interpretacje i nazwy przed pierwszym użyciem. **R3 delty:** normalizacja ma to samo ciało ułamków, a przypadek z<0 dotyczy przekroju, nie izolowanego punktu powierzchni. Sprawdzono cztery i tylko cztery węzły, brak osobliwości w nieskończoności oraz niezdegenerowanie części kwadratowej.
- **Odbiór techniczny:** dwa przebiegi pdfLaTeX dla ALG-04/06 z preambułą tomu I; obejrzano strony 7, 8, 66 i sprawdzono odsyłacz do twierdzenia o gładkiej kubice. SHA-256 PDF: `0956bd6dae663bb4463f6705642920a40da67d3b998d3209b6677fdd06e56dbf`. Projekcja nie obejmuje pozostałych rozdziałów i ich odsyłaczy. Testy zasobów/kontraktu, kotwice i wszystkie stany selektorów w Chromium zaliczone. Oryginalne dane geometryczne po dekompresji zgodne bajt w bajt z pulami archiwum; użyto lokalnej, identycznej biblioteki Plotly.
- **Granice odbioru:** nie nadano statusu całym rozdziałom i nie ponawiano odbioru niezmienionej treści ani pełnego CI/PDF Atlasu.
