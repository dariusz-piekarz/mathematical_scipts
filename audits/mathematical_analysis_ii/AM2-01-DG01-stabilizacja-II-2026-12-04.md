# AM2-01 — druga czysta stabilizacja DG-01 (04.12.2026)

Aktualny blob 49f21b748fe650e4df659601e251e245fd9b34f0 zgodny z pierwszym czystym audytem AM2-01-DG01-stabilizacja-I-2026-12-04.md. Ponowny odczyt definicji, wszystkich dziewięciu dowodów, przykładów i rysunków bez koniecznych korekt.

- ma2:thm:metric: symetria z jednorodności dla -1, nierówność odwrotna, ciągłość mnożenia także przy zerowym skalarze i wektorze, zbieżność produktowa.
- ma2:thm:equiv: promienie r/b i ar mają właściwy kierunek; stałe dodatnie umożliwiają oba przejścia Cauchy'ego; granica pozostaje w tej samej przestrzeni.
- ma2:thm:finite: d=0 wydzielony; niepustość sfery maksimum, zwartość w R^d lub R^{2d}, minimum dodatnie przez iniektywność T; ilorazy c'/C i C'/c poprawne; skończona liczba współrzędnych.
- prop:operator-norm12: kula domknięta niepusta także dla E=0, skalowanie tylko niezerowych wektorów; jednorodność osobno dla alfa=0; granica punktowa nie zakłada z góry ograniczoności T; oszacowanie dla n=N dowodzi ciągłości granicy przed wzięciem supremum.
- ma2:thm:closed: zupełność podprzestrzeni nie wymaga zupełności otoczenia; przeciwny kierunek korzysta z obu założeń; kryterium ciągowe stosowane w metryce indukowanej.
- lem:holder-seq12: q=p/(p-1)>1, minimum Younga dla b>0, przypadek b=0 i zerowe normy osobno; sumy częściowe niemalejące i ograniczone; p=1 nie korzysta z wyrażenia z nieskończonym wykładnikiem.
- thm:seq-banach12: dla p>1 domknięcie na dodawanie przed Hölderem; wypukłość rozszerzona na zero; w należy do l^q i wykładnik p-1 właściwy; dzielenie tylko gdy norma z dodatnia; granica po m przy ustalonym J, następnie J do nieskończoności; p=infinity supremum po granicach punktowych; c0 domknięte przez epsilon/2; ogony i ciąg stały 1 uzasadniają gęstość i jej brak.
- ma2:thm:bounded: S niepusty potrzebny w implikacji odwrotnej; granica punktowa z zupełności E, ograniczoność f przed normą supremum, stałe funkcje dają granicę w E.
- ma2:thm:continuous: zwartość i niepustość K umożliwiają zastosowanie Weierstrassa; podprzestrzeń B(K,E); dowód epsilon/3 nie wymaga jednostajnej ciągłości f_n.

Przykłady: normy współrzędnych, nierówność Cauchy'ego–Schwarza nad R i C, ciąg obcięć 1/j z dokładną normą ogona i jednoznacznością granicy. Rysunki: romb, koło, kwadrat w R^2; powierzchnie ośmiościanu, sfery i sześcianu w R^3; listing zawiera 8 trójkątów ośmiościanu i 12 trójkątów sześcianu, po 12 rzeczywistych krawędzi, normalizację sferyczną. Oceniono źródło, nie render.

Porównanie drzewa z raportem stabilizacji I: 11/11 zapisanych blobów zależności identycznych (AM1-06,07,09,15,18,20,21,25; GT-07; LA-09,12). Parser nadal przypisuje AM1, GT, LA do właściwych katalogów. 13 unikatowych etykiet, 7/7 lokalnych ref rozwiązywalnych, 10 atlasref zgodnych z poprzednią kontrolą i niezmienionymi celami, stos środowisk PASS. Brak zmian TeX. Druga czysta stabilizacja 2/2, audyt sceptyczny 0/1. Nie uruchomiono pełnego CI, indeksu, PDF ani WebGL. E3 oddzielnie: rejestr przykładów nadal wskazuje starszy blob; przed odbiorem technicznym wymaga uzgodnienia wersji, bez ponownego automatycznego zaliczenia.
