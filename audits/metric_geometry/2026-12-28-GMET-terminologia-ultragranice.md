# GMET — korekta terminologiczna 28 XII 2026

Na polecenie autora: „ultragranica”, nie „ultralimit”.
Zmiana dotyczy 41 wystąpień w GMET-13, 15, 20, 21, 23 i 24 oraz jednego w planie.
Uwzględniono tytuły, odmianę, zgodność rodzaju i zaimki.
Identyfikatory techniczne, etykiety, ścieżki i odsyłacze pozostawiono bez zmian.

Kontrola różnic: wszystkie wyrażenia matematyczne w delimitowanych fragmentach oraz etykiety i odsyłacze identyczne; w źródłach rozdziałów nie pozostały stare wystąpienia poza identyfikatorami. Manifest GMET: pierwszy lokalny --check czytał stary HEAD (generator korzysta z git show HEAD), więc nie był dowodem zgodności nowych źródeł. CI 52314851261 zatrzymał się na nieaktualnym manifeście. Po zatwierdzeniu źródeł wygenerowano manifest ponownie, teraz dla nowych blobów; --check PASS.
Regresje lokalne: 195/195 rozdziałowe i 35/35 integracyjne PASS.
Nie ponawiano zamkniętych audytów matematycznych; produkcyjny CI/PDF dla zmienionych źródeł oczekuje na osobny odbiór.

| Plik | Blob przed | Blob po |
|---|---|---|
| `chapters/pl/metric_geometry/13-przestrzenie-aleksandrowa-cbb.tex` | `7d1ac2e9a871eaabee07df0a91b67eb42e490c2c` | `e65afae3f530ed20a8f4c5fa559e277118f79009` |
| `chapters/pl/metric_geometry/15-kierunki-stozki-styczne-i-pierwsza-wariacja.tex` | `bf49f2ff3f19c923da457abac21afb4688ed8acc` | `f76e2c4885582664d57d07062aef4ca3173cbeae` |
| `chapters/pl/metric_geometry/20-ultralimity-i-stozki-asymptotyczne.tex` | `9353939f50c60644b24cb7cb82ea24b94e9283a9` | `5e8ffbacc69184ae15774e627bdf7d9283eff703` |
| `chapters/pl/metric_geometry/21-stabilnosc-krzywizny-i-zapadanie.tex` | `afed76fc95b6690416bfd0f41bff939689e4cc31` | `821cab927e15d647e44f3211de267c4430504188` |
| `chapters/pl/metric_geometry/23-drzewa-rzeczywiste-i-ultrametryki.tex` | `afc3c0bd40014c78e670dec8eb13f298baf42a77` | `4737bddd1e5d4152998f9b5ec13d6be74f2e49f0` |
| `chapters/pl/metric_geometry/24-hiperbolicznosc-gromowa-i-brzeg.tex` | `a946493943ed0174babdb554210df7ce4e62316b` | `1ba5918707c3ea26e3866c22e8fdac161ef3cd2d` |
| `docs/pl/plan_geometrii_metrycznej.md` | `0e3114f1817841bff967abdcb33c2aafb88e029e` | `523dfd6da583776ab17969a891d5eaacbf0bddcd` |

## Odbiór produkcyjny korekty

Commit z manifestem dla nowych źródeł: `c61ef9c0dfd510c3b795f719807eb9300123b1e1`.
- GMET CI 52316648032: success; artefakt GMET-PDF 18059896035, head zgodny. ZIP SHA-256 `f81a0c4770623e420ae397080b01d5659ab295b1b9f89ddc11e0624c6dbb2bcf`.
- PDF 338 stron, SHA-256 pliku z artefaktu `8ae3cc4cfbf3a1d9d4f00aaeb678caebb0f2b3de56c6f7e8642ad5da334b27d0`. Brak pustych stron, nierozwiązanych odsyłaczy i błędnych celów wewnętrznych; log bez Overfull/undefined/warnings. Tekst PDF: 48 wystąpień rdzenia „ultragranic” łącznie z tytułami i nagłówkami, 0 starego rdzenia „ultralimit”.
- Pozostałe bramki dla commitu korekty źródeł: kanoniczny indeks/odsyłacze oraz 5 bramek terminologii: success.
- Dostarczony wcześniej pełny tom zaktualizowany do wersji 2, po zapisie potwierdzono 338 stron, nowe nazewnictwo w rozdz. 20 i spisie treści, brak starego rdzenia.

Korekta odebrana bez ponawiania zamkniętych audytów matematycznych.
