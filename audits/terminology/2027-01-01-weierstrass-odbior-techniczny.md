# Odbiór techniczny korekty terminologii Weierstrassa

Kandydat b8433286f7a3b013aeb2bc1a8c6cbdcb3ed45031.
15/15 automatycznie uruchomionych przebiegów CI SUCCESS:
ANI1 53132871440; ANI3 53132871410; RGA 53132871413;
GOM 53132871422; ALG-manifests 53132871418;
canonical 53132871409; notation 53132871492; Polish 53132871414;
router 53132871493 i 53132871517; structural 53132871400;
sequential 53132871430; chart 53132871398; grading 53132871404;
linear/control manifest 53132871469. Nie uruchamiano oddzielnie
niezwiązanych książek. ALG-09 lokalne 18/18 regresji PASS.

## PDF i przyrostowe porównanie

| Tom | Artefakt aktualny | Stron | Strony o zmienionym rastrze |
|---|---:|---:|---|
| ANI1 | 18398379917 | 316 | 109, 257, 260 |
| ANI3 | 18399655627 | 342 | 232, 233, 246, 247, 257 |
| RGA | 18398118561 | 236 | 2, 20, 22, 32, 45, 53, 59, 63, 65, 66, 67, 91, 122, 194 |
| GOM | 18399292090 | 192 | 106, 111–113, 148 |

Porównano 1086/1086 stron z poprzednimi odebranymi artefaktami:
1059 identycznych rastrowo i tekstowo, 27 zmienionych
(27/27 obejrzano wizualnie). W GOM cztery strony rozdziału 14
zmieniają się względem wcześniejszego PDF także z powodu
wcześniejszej korekty notacji funkcji charakterystycznych χ;
nie przypisujemy tych zmian do Weierstrassa.
Liczby stron, zbiory nazwanych celów i ich strony oraz liczby
zakładek są identyczne. Brak błędnych odsyłaczy i tekstu poza
stroną, logi bez przepełnień, niezdefiniowanych odsyłaczy,
brakujących znaków i błędów krytycznych. SHA256 i szczegóły
w 2027-01-01-weierstrass-pdf.json.

Rewalidacja przyrostowa 14 rozdziałów z aktualnym wcześniej
odbieranym blobem w czterech tomach. Nie powtarzano dowodów,
E3, S3, DG-01 ani niezależnej recenzji: matematyka, jednostki
i etykiety są bez zmiany. Zachowano poprzednie raporty; rejestry
wskazują nową rewizję jako przyrost językowy i techniczny.
ALG-09: historia odbioru e40a072… i migracja odsyłaczy AT
do 42a0f16… miały już otwarty techniczny odbiór aktualnego
bloba. Nowy blob 37594ed… przeszedł korektę nazw, globalne
bramki i lokalne 18/18 regresji. Nie deklarujemy formalnego
odbioru aktualnego PDF ALG-09 ani nie przypisujemy starego
E3/DG-01 do innego bloba bez zakończenia tamtej rewalidacji.
