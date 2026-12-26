# AP-09 — porównanie historyczne i audyt naprawczy, partia 02

Wejście cae47f4f2d085eed7f228b869db3c31633920c3a, blob cb7bf7bacb494fd3eb56afe22210fc92a7265b8a; AGENTS.md i plan lokalny ponownie odczytane. Przydział AP-owner wyłącznie do nieaktywnego szkicu. Bez edycji aktywnych AA/ALG/AP.

## Dowody źródłowe

| Źródło | Blob historyczny M/E | Blob aktywny w bazie | Porównanie |
|---|---|---|---|
| AA-23 | 79c95c573b2abd7c75f2fc24011fa1b24451c5d8 | d3e5481c2d059a98050ce6865a054faabd25100a | 10 zmienionych bloków w zachowanym zakresie: 3 sformułowania, 3 dowody (2 przepięcia do AP-02, 1 uzupełnienie R3/S3 dowodu K[U,V]), 3 przykłady, uwaga. Pozostałe porównane bloki identyczne. |
| AA-24 | 5966b50b98f2de8ae8c857f15af6707a38968f8a | d9f26b95f60a0a8e125294b6eb556af98bb65d2d | 7/8 bloków zachowanego zakresu zmienionych: 2 sformułowania, 3 dowody, 2 przykłady. Zmiany odsyłaczy i kompletności, nie resetować odebranych rachunków. |
| ALG-04 | ae439f8c70f08db07b339bf94118b71202a7ca52 | 2accb34ffbb834f8f90eef03e2d175fbd770ed77 | Tw:dim-trdeg identyczna teza; w dowodzie tylko przepięcie nieporównywalności do AP-07. Szkic rozszerza zakres na dowolne ciało i zachowuje argument; wymaga odbioru adaptacji. |
| ALG-17 | 6def4b4e114f9f66318fe819943bca4063ad07af | 9e568749c68127c0e39826ea2139b253609eec09 | Pierwsze 5 bloków identycznych w aktywnym i historycznym źródle. Szkic rozdziela definicję algebraiczną i geometryczną, aktualizuje odsyłacz Nakayamy. |

Rejestry M/E nie są zgodne z bieżącymi blobami (E2 dla wszystkich czterech źródeł); nie nadano E3/DG-01. Zachować wcześniejszy udokumentowany odbiór zgodnych jednostek; nie wykonywano ponownego pełnego audytu rachunkowego. Porównanie strukturalne jest dowodem tożsamości bloków, nie pełnym potwierdzeniem kontekstu.

Drzewo Git recursive bez obcięcia: zidentyfikowano i odczytano 5 bezpośrednio związanych źródeł archiwalnych/roboczych: AA-23 c9487f8, AA-24 dbdd098, ALG-04 ae439f8, ALG-04 pre-AP08 0297e50, szkic ALG-17 9949748. Etykieta aa:tw:krull-localization-primes pozostaje w archiwum AA-23 i jest rozliczana w AP-02. Nie wykonano pełnego semantycznego skanu pozostałych archiwów i importerów.

## Audyt naprawczy zmienionego zakresu

- S3-01: pusty zbiór długości
- S3-02: aktualny cel konstrukcji wielomianów
- S3-03: oznaczenia przed użyciem
- S3-04: zakres zapowiedzi
- S3-05: konstrukcja wielomianów
- R3-01/S3-06: przeniesienie ideału i redukcja moniczna
- R3-02: całkowitość D w C
- S3-07: zakres etykiety historycznej
- S3-08: usunięcie etykiety twierdzenia z nagłówka
- S3-09/R3-03: ścisły spadek stopnia transcendencji
- S3-10: d dla A poza lokalnym argumentem
- R3-04: zastosowanie oszacowania do B
- S3-11: V(I) jawny odsyłacz
- R3-05/S3-12: monotoniczność wysokości
- S3-13: kwantyfikacja wzoru lokalnego
- S3-14: działanie ciała reszt
- S3-15: typ i indeksy generatorów
- R3-06: dokładne użycie Nakayamy
- S3-16: typ generatorów ideału

Najistotniejsze: rozróżnienie wielomianu i jego obrazu po zmianie zmiennych, jawna moniczna redukcja i całkowitość; maksymalna algebraicznie niezależna podrodzina i przejście do ciał ułamków; d zdefiniowane dla A, jawne zastosowanie oszacowania do B; minimalność wysokości, działanie ciała reszt i zastosowanie Nakayamy. Etykietę tw:dim-trdeg przeniesiono z nagłówka do mocniejszego wyniku AA-24, docelowy alias i semantyka importerów do sprawdzenia przy migracji. Pełny dowód twierdzenia o wysokości pozostaje w ALG-17/AP-16. Konwencja dim(0)=-infty lokalnie jawna.

17/17 pierwotnych różnych celów atlasref znalezionych dokładnie raz w 9 źródłach; dodatkowe cele z odczytanych AP-03, AA-11, AA-21, AP-07 i AP-01 do sprawdzenia na nowym blobie. 29 różnych etykiet, 15/15 lokalnych ref, poprawne zagnieżdżenie środowisk, 23 różnych atlasref, 15 dowodów, 9 historycznych przykładów. Brak nowych przykładów i formalnych statusów. Audyt naprawczy nie jest czystym odczytem. Następnie lokalny odczyt zmienionych jednostek i wszystkich nowych celów atlasref, rozliczenie niezmienionych historycznych dowodów, potem brakujące odczyty stabilizacyjne dla nowej/adaptowanej teorii. Nie uruchamiano CI/PDF/resolvera.
