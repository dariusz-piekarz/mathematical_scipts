# Globalne standardy terminologiczne — skrypty matematyczne (PL)

Zasady przyjęte 21 listopada 2026 r. Obowiązują przy opracowywaniu **wszystkich** polskojęzycznych skryptów matematycznych Biblioteki, przy tworzeniu nowych rozdziałów, audytach i redagowaniu dowodów. Zachowujemy istniejące stabilne \(\label\) i \(\ref\), gdyż ich zmiana mogłaby zerwać odsyłacze.

## 1. „Suma zbiorów”, nie „unia”

- Dla operacji mnogościowej oznaczanej \(A\cup B\) używamy **„suma zbiorów”** albo, jeśli trzeba odróżnić ją od sumy algebraicznej, **„suma mnogościowa”**.
- Dla rodziny zbiorów \(\bigcup_{i\in I}A_i\) piszemy „suma zbiorów z rodziny”, „suma mnogościowa rodziny” lub po prostu „suma zbiorów”.
- Unikamy słowa „unia” i jego odmian w tekście matematycznym, również w nagłówkach i podpisach. Nie zmieniamy nazw stabilnych etykiet \(\label\), nawet jeśli zawierają ciąg „unia”.
- **Ważne rozróżnienie:** \(A\cup B\) to suma *mnogościowa* zbiorów; \(U+W=\{u+w:u\in U, w\in W\}\) to suma *algebraiczna* podprzestrzeni. Nie należy utożsamiać tych konstrukcji.

## 2. „Warunek niezależności liniowej”, nie „relacja liniowa”

- W dowodach dotyczących liniowej niezależności mówimy **„warunek niezależności liniowej wektorów”**, „równość \(\sum a_iv_i=0\)”, „równanie z definicji niezależności liniowej”, „równość świadcząca o zależności” i podobnie.
- Unikamy określenia „relacja liniowa”, „relacja zależności” oraz samego słowa „relacja” w kontekście równania \(\sum a_iv_i=0\).
- Dokładnie zaznaczamy, co implikuje niezależność: z równości \(\sum_{j=1}^m a_jv_j=0\) dla skończonego podzbioru parami różnych wektorów z liniowo niezależnego zbioru albo dla parami różnych indeksów liniowo niezależnej rodziny wynika zerowanie wszystkich współczynników. Jeśli istnieje równość z niezerowym współczynnikiem, to mamy świadectwo zależności.
- Określenie „relacja” zachowuje swoje normalne znaczenie przy **relacjach teoriomnogościowych**, relacjach równoważności, porządkach itd.; niniejsza zasada dotyczy tylko języka liniowej niezależności.

## 3. „Przestrzeń dualna”, nie samodzielne angielskie „dual”

- W polskich tekstach matematycznych nie używamy samodzielnego angielskiego rzeczownika „dual”, w szczególności w tytułach twierdzeń i sekcji. Stosujemy „przestrzeń dualna”, „przestrzeń sprzężona” lub „przestrzeń funkcjonałów liniowych”.
- Dopuszczalne są polskie formy przymiotnikowe: „dualny”, „dualna”, „dualne”, np. „odwzorowanie dualne”, „baza dualna”, „przestrzeń dualna”; również „odwzorowanie sprzężone”, gdy odpowiada znaczeniu.
- Zalecane sformułowania: „przestrzeń dualna do ilorazu” i „przestrzeń dualna do sumy prostej”. Nie zmieniamy z tego powodu istniejących etykiet \verb|\label| i odsyłaczy \verb|\ref|.

## 4. „Wielomian rozkłada się na czynniki”, nie „rozszczepia się”

- O wielomianie piszemy **„rozkłada się nad \(K\) na czynniki liniowe”**, **„rozkłada się na czynniki nierozkładalne”**, **„daje się rozłożyć na czynniki liniowe nad \(K\)”** itd. Nie używamy określeń „wielomian rozszczepia się”, „wielomian rozszczepiony” ani „rozszczepienie wielomianu”.
- Zamiast „warunek rozszczepienia \(m_T\)” piszemy **„warunek rozkładu \(m_T\) na czynniki liniowe”**. Zamiast „bez rozszczepienia” — „gdy wielomian nie rozkłada się na czynniki liniowe nad danym ciałem”.
- Rozróżniamy **rozkład na czynniki liniowe nad ustalonym ciałem** od ogólnego **rozkładu na czynniki nierozkładalne**. Sama separowalność ani brak powtórzeń nie oznaczają rozkładu na czynniki liniowe nad tym ciałem.
- Właściwe zastosowania pojęcia **rozszczepienia** w innych kontekstach (np. rozszczepiona dokładna sekwencja, rozszczepienie krótkiego ciągu dokładnego, rozszczepienie morfizmu) nie podlegają tej zamianie. Nie naruszamy nazw stabilnych etykiet LaTeX.

## 5. Angielskie „chart” to „mapa”, nie „karta”

- **Chart (coordinate chart)** na rozmaitości tłumaczymy jako **mapa**, np. „mapa współrzędnych”, „mapa lokalna”, „mapa \((U,\varphi)\)”, „dziedzina mapy”, „odwzorowanie zmiany map”, „atlas map”. Stosujemy poprawne formy odmiany: „mapy”, „mapie”, „mapę”, „mapą”, „map”, „mapami”, „mapach”.
- W znaczeniu *chart* **nie stosujemy** „karta”, „karty”, „karcie”, „kartę”, „kartą”, „kart”, „kartami”, „kartach” itd. Jedynie zwykłe znaczenia niezwiązane z mapą współrzędnych (np. karty do gry) pozostają bez zmian.
- Angielskie **mapping** oraz **map** w znaczeniu funkcji między przestrzeniami tłumaczymy jako **odwzorowanie**. Wyraz „mapa” jest zarezerwowany dla *chart*, a nie używany jako ogólny synonim odwzorowania.
- Zmiany przeprowadzamy kontekstowo, z zachowaniem polskiej gramatyki, definicji matematycznych oraz historycznych etykiet LaTeX; w szczególności nie zmieniamy mechanicznie każdej sylaby „kart” ani nazw \(\backslash\mathrm{label}\) i \(\backslash\mathrm{ref}\).
- Bramka regresji `chart-terminology.yml` sprawdza zmienione źródła TeX, w tym szkice i archiwa. `python tools/check_chart_terminology.py --self-test` testuje odmianę i konteksty; `--paths` pozwala sprawdzić materiał przed zapisem lub integracją, `--all` uruchamia pełny audyt. Identyfikatory odsyłaczy są wyłączone; przypadki spoza kontekstów geometrycznych wymagają oceny semantycznej.
- Zasada jest **globalna**, dotyczy wszystkich polskojęzycznych skryptów Biblioteki oraz każdego kolejnego audytu i uzupełnienia.

## 6. Pierwszy i drugi aksjomat przeliczalności

- Dla przestrzeni topologicznej \(X\) piszemy **„\(X\) spełnia pierwszy aksjomat przeliczalności”** lub **„\(X\) spełnia drugi aksjomat przeliczalności”**. Dopuszczalne są również odmiany typu „przestrzeń spełniająca drugi aksjomat przeliczalności” i „niespełnianie pierwszego aksjomatu przeliczalności”.
- **Nie używamy** form „pierwszoprzeliczalna”, „pierwszo przeliczalna”, „drugoprzeliczalna”, „drugo przeliczalna” ani analogicznych odmian. W nagłówkach, treści twierdzeń, dowodach i podpisach stosujemy nazwy **„pierwszy aksjomat przeliczalności”** oraz **„drugi aksjomat przeliczalności”**, zamiast określeń „pierwsza/druga przeliczalność”.
- Reguła obowiązuje **globalnie we wszystkich polskojęzycznych skryptach matematycznych**. Zachowujemy stabilne etykiety LaTeX i odsyłacze nawet wtedy, gdy zawierają starsze słownictwo.

## 7. „Presnop” — obowiązująca nazwa presheaf

- Używamy wyłącznie polskiego terminu **presnop** oraz odmian:
  **presnopy**, **presnopu**, **presnopem**, **presnopów**,
  **presnopami**, **presnopie**.
- Różnicujemy **presnop** (dane lokalne i ograniczenia)
  oraz **snop** (dodatkowe aksjomaty jednoznaczności i sklejania).
- Zasada obowiązuje we wszystkich polskich skryptach, suplementach,
  opisach rysunków, planach i kolejnych audytach. Istniejące stabilne
  etykiety LaTeX i odsyłacze należy zachować.
- Automatyczna kontrola: `python tools/normalize_polish_terminology.py --check`
  oraz `python tools/check_terminology.py --all`.

## 8. Pełna nazwa „liczba kardynalna” — bez skrótowego „kardynał”

- W **każdym** polskojęzycznym skrypcie, w tekście, definicjach, twierdzeniach, podpisach i audytach piszemy wyłącznie pełne **„liczba kardynalna”**, **„liczby kardynalne”** i odpowiednio odmienione formy. **Nie używamy** samodzielnego, skróconego rzeczownika „kardynał” ani jego odmian.
- Przykłady obowiązkowe: **„liczba kardynalna Mahla”**, **„mierzalna liczba kardynalna”**, **„silnie nieosiągalna liczba kardynalna”**, **„słabo zwarta liczba kardynalna”**, **„liczby kardynalne nieosiągalne”**. Przymiotniki, zaimki, orzeczenia i imiesłowy uzgadniamy w rodzaju żeńskim.
- Zachowujemy historyczne nazwy plików i stabilne etykiety LaTeX, aby nie zrywać odsyłaczy. Nowe tytuły, odsyłacze opisowe, treść i raporty audytowe muszą już stosować pełną nazwę.

## 9. Liczby hiperrzeczywiste

- Angielskie *hyperreal numbers* tłumaczymy wyłącznie jako **liczby hiperrzeczywiste**. Stosujemy formy „liczba hiperrzeczywista”, „liczb hiperrzeczywistych”, „ciało liczb hiperrzeczywistych”, „liczbami hiperrzeczywistymi”. Nie stosujemy form „hiperrealny”, „hiperrealne” ani ich odmian.
- Zasada globalna, obowiązująca we wszystkich polskojęzycznych skryptach, planach, podpisach i audytach. Zachowujemy stabilne etykiety LaTeX i angielskie identyfikatory.


## Zwartość ciągowa

- Globalnie w całej Bibliotece: *sequential compactness* to **zwartość ciągowa**, a *sequentially compact* to **ciągowo zwarty** (z odpowiednią fleksją). Nie stosujemy „zwartość sekwencyjna”, „sekwencyjnie zwarty” ani ich odmian.
- Reguła obowiązuje we wszystkich polskojęzycznych skryptach, szkicach, nagłówkach, podpisach, planach i audytach. Zachowujemy stabilne etykiety LaTeX oraz odróżnienie zwartości od zwartości ciągowej w ogólnych przestrzeniach topologicznych.
- Bramka CI `sequential-compactness-terminology.yml`: `python tools/check_sequential_compactness.py --self-test` oraz `python tools/check_sequential_compactness.py` (pełny skan źródeł TeX).

## Notacja miary Lebesgue'a

- Zupełną miarę Lebesgue'a na $\mathbb R^n$ oznaczamy przez $\lambda_n$ (w szczególności $\lambda_1$ na prostej); indeks odpowiada przyjętemu symbolowi wymiaru, np. $\lambda_d$.
- Miarę zewnętrzną oznaczamy przez $\lambda_n^*$, miarę borelowską przez $\lambda_n^B$, a sigma-ciało zbiorów mierzalnych w sensie Lebesgue'a przez $\mathcal L_n$.
- Całki Lebesgue'a zapisujemy jako $\int_A f(x)\,\mathrm d\lambda_n(x)$ lub bezargumentowo $\int_A f\,\mathrm d\lambda_n$. Zachowujemy $\mathrm dx$ w klasycznym rachunku Riemanna i odpowiednią notację całek stochastycznych oraz form różniczkowych.
- Nie zastępujemy mechanicznie symboli $\lambda$, $m$, $\mathcal L^n$ ani różniczek: mogą oznaczać inne obiekty matematyczne.
- Kontrola: `python tools/check_lebesgue_notation.py`; testy skanera: `python tools/check_lebesgue_notation.py --self-test`. Niepewne przypadki wymagają odczytania kontekstu; wynik skanera nie jest pełnym audytem semantycznym.

## Rozwłóknienie

- Termin *fibration* zapisujemy jako **rozwłóknienie**, zamiast „włóknienie”, we wszystkich formach odmiany (rozwłóknienia, rozwłóknieniu, rozwłóknieniem, rozwłóknień, rozwłóknieniom, rozwłóknieniami, rozwłóknieniach).
- Reguła obowiązuje globalnie w aktualnej treści, nagłówkach, indeksach i opisach. Zachowujemy stabilne identyfikatory, etykiety i historyczne raporty. Nie zmieniamy odrębnych pojęć włókna i wiązki włóknistej.

## Wielomian interpolujący

- W polskojęzycznej treści matematycznej zamiast rzeczownika „interpolant” i jego odmian stosujemy **„wielomian interpolujący”** oraz odpowiednie formy fleksyjne, gdy obiekt jest wielomianem. Dla innych obiektów używamy właściwej nazwy, np. „funkcja interpolująca” lub „funkcja sklejana interpolująca”.
- Reguła obowiązuje globalnie w skryptach, tytułach, podpisach, legendach, interaktywnych wykresach, listingach i audytach. Zachowujemy stabilne etykiety, odsyłacze oraz nazwy API bibliotek zewnętrznych. Zmiany wykonujemy kontekstowo.

## Macierz stowarzyszona wielomianu

- Angielskie *companion matrix* nazywamy wyłącznie **macierzą stowarzyszoną wielomianu** (liczba mnoga: „macierze stowarzyszone”). Nie używamy nazwy „macierz towarzysząca” ani jej odmian dla tego pojęcia.
- Zasada obowiązuje globalnie w skryptach, nagłówkach, podpisach, indeksach, planach i kolejnych audytach. Zachowujemy stabilne etykiety, odsyłacze, angielskie identyfikatory oraz historyczne raporty. Inne znaczenia słowa „towarzyszący” nie podlegają zamianie.

## Audyty

W każdym audycie sprawdzamy konsekwentnie te terminy w treści, twierdzeniach, przykładach, podpisach rysunków i komentarzach LaTeX, bez naruszania historycznych etykiet odsyłaczy. Terminologia nie może zmieniać poprawnego znaczenia matematycznego.


## Regularyzacja

- Zgodnie z decyzją użytkownika z 12.12.2026 stosujemy nazwę **regularyzacja** (regularyzować, regularyzowany) dla matematycznej operacji regularization, zamiast formy „regularizacja” i jej odmian. Dotyczy m.in. splotów, aproksymacji i obwiedni półciągłych. Nie zmieniamy odrębnego pojęcia regularności ani poprawnego terminu „wygładzanie”, gdy opisuje konkretną operację. Zachowujemy stabilne etykiety, ścieżki i historyczne raporty.

## Gradacja i najwyższe wagi

- Zgodnie z decyzją użytkownika z 12.12.2026 w całej Bibliotece stosujemy „algebra z gradacją”, „algebra Liego z gradacją”, „moduł z gradacją”, „pierścień z gradacją”, „przestrzeń wektorowa z gradacją” i odpowiednie formy fleksyjne zamiast określeń „gradowany”, „gradowana”, „gradowane” i ich odmian. W pozostałych kontekstach stosujemy np. „zgodny z gradacją” lub „zachowujący gradację”, odpowiednio do znaczenia.
- W teorii reprezentacji stosujemy „najwyższa waga”, „najwyższe wagi”, „wektor najwyższej wagi”, „moduł o najwyższej wadze”, „reprezentacja o najwyższej wadze” i odpowiednie formy fleksyjne. Nie stosujemy szyku „waga najwyższa” ani konstrukcji „moduł/reprezentacja najwyższej wagi”.
- Termin „prezentacja Serre’a” pozostaje dopuszczalny; nie zastępujemy go „reprezentacją Serre’a”.
- Zmiany wykonujemy kontekstowo w treści i tytułach, bez zmiany matematyki, stabilnych etykiet, odsyłaczy i nazw plików. Historycznych raportów nie przepisujemy.


## Snopy: źdźbła, kiełki i koźdźbła

- Zgodnie z decyzją użytkownika z 13.12.2026 w całej Bibliotece `stalk` oznacza **źdźbło** snopa lub presnopa (np. $\mathcal F_x$), a `germ` — **kiełek** sekcji lub funkcji (element odpowiedniego źdźbła), również kiełek odwzorowania lub zbioru analitycznego w zwykłym sensie lokalnym.
- `costalk` oznacza **koźdźbło** (np. $i_x^!K$ w formalizmie pochodnym). Nie używamy jako nazw tych obiektów „kopiełek”, „kokiełek”, „łodyga” ani „kiełek” w znaczeniu całego źdźbła.
- Zachowujemy „włókno” dla włókien odwzorowań, wiązek, funktorów, systemów lokalnych w interpretacji włóknowej, włókien Milnora, włókien geometrycznych schematów i włókien snopów modułów nad ciałem reszt (np. $\mathcal F(x)=\mathcal F_x\otimes_{\mathcal O_{X,x}}\kappa(x)$). Zachowujemy również włókna i kowłókna homotopijne oraz iloczyny włókniste.
- Stosujemy odpowiednie formy fleksyjne: źdźbła, źdźbeł, na źdźbłach; kiełki, kiełków; koźdźbła, koźdźbeł, na koźdźbłach. Historyczny synonim „włókno snopa” dla stalk może pojawić się wyłącznie jako jawne objaśnienie terminologii literatury, nie jako konkurencyjna nazwa robocza.
- Reguła obowiązuje we wszystkich skryptach, także w szkicach i nowym materiale, niezależnie od działu. Poprawki kontekstowe zachowują stabilne etykiety, ścieżki, odsyłacze i znaczenie wyników; nie przepisujemy historycznych raportów ani nie ponawiamy odebranej matematyki tylko z powodu poprawki językowej. Zmiany uzgadniamy z właścicielami zakresów.
