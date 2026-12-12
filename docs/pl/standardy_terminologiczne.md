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

## Liniowość względem ciała skalarów

- Stosujemy **$\mathbb C$-liniowy** i **$\mathbb R$-liniowy** oraz odpowiednie odmiany: $\mathbb C$-liniowa, $\mathbb C$-liniowość, $\mathbb R$-liniowa, $\mathbb R$-liniowość. W źródłach LaTeX z ustalonymi makrami zapisujemy odpowiednio `$\C$-liniowy` i `$\R$-liniowy`.
- Nie stosujemy form „zespolonoliniowy”, „rzeczywistoliniowy” ani „zespolona liniowość”, „rzeczywista liniowość” jako nazw liniowości względem tych ciał. Analogicznie zapisujemy $\mathbb R$-dwuliniowy, gdy istotne jest ciało skalarów. Nie zmieniamy odrębnych pojęć pochodnej zespolonej, różniczki rzeczywistej, różniczkowalności ani antyliniowości. Zachowujemy stabilne etykiety, odsyłacze i historyczne raporty.

## Notacja metryk

- Metrykę na przestrzeni lub zbiorze $X$ zapisujemy jako $d_X$, np. $d_U$ na obszarze $U$, $d_{\mathbb C}$ na płaszczyźnie zespolonej i $d_{\widehat{\mathbb C}}$ na sferze Riemanna. W źródłach LaTeX stosujemy jawny indeks. Przy pierwszym użyciu podajemy przestrzeń, metrykę i (jeśli nie wynika to z odsyłacza) jej wzór.
- Jeżeli w całym rozdziale stosujemy tę samą metrykę $d_X$, wolno używać skrótu $d$ **wyłącznie po jawnym wcześniejszym ustaleniu**, że w tym rozdziale $d$ oznacza $d_X$. Gdy występuje więcej niż jedna metryka, stosujemy jawne indeksy, także w dowodach i przykładach.
- Jeśli na tej samej przestrzeni rozpatrujemy różne metryki, odróżniamy je dodatkowymi oznaczeniami, np. $d_X^{(1)}$, $d_X^{(2)}$ lub $d_X^{\mathrm{eukl}}$ i $d_X^{\mathrm{hip}}$, i definiujemy każde z nich. Nie utożsamiamy metryk tylko dlatego, że mają tę samą dziedzinę. Ograniczenie metryki do podzbioru wskazujemy jawnie, np. $d_U=d_X|_{U\times U}$, jeżeli taka jest przyjęta metryka.
- Zasada dotyczy nowego materiału oraz kontekstowych korekt istniejącego materiału; nie zastępujemy mechanicznie symbolu $d$ w innych znaczeniach (różniczki, wymiar, parametr). Zachowujemy stabilne etykiety, odsyłacze oraz znaczenie matematyczne.

## Metryka sferyczna w analizie zespolonej

- Dla metryki na sferze Riemanna wyznaczonej przez połowę euklidesowej długości cięciwy między obrazami stereograficznymi na sferze jednostkowej stosujemy nazwę **metryka sferyczna** oraz oznaczenie $d_{\widehat{\mathbb C}}$. Jawnie określamy normalizację (średnica $1$ w AZ I) i odróżniamy ją od odległości geodezyjnej na sferze. Nie zamieniamy nazwy w kontekstach geometrycznych, w których oznaczałaby inną metrykę. Historyczne etykiety, w tym zawierające angielskie "chordal", pozostają bez zmian.

## Audyty

W każdym audycie sprawdzamy konsekwentnie te terminy w treści, twierdzeniach, przykładach, podpisach rysunków i komentarzach LaTeX, bez naruszania historycznych etykiet odsyłaczy. Terminologia nie może zmieniać poprawnego znaczenia matematycznego.


## Notacja miar na okręgach (AZ)

- Miara Lebesgue'a na prostej i płaszczyźnie: odpowiednio $\lambda_1$ i $\lambda_2$, zgodnie z regułą globalną. W całkach Lebesgue'a używamy $\mathrm d\lambda_j$; różniczki Riemanna zachowujemy tylko tam, gdzie całka jest rzeczywiście całką Riemanna.
- Na okręgu $C=\partial D(a,r)$, $r>0$, znormalizowaną miarę długości oznaczamy $\mu_C$; jest to dopełnienie obrazu $\frac1{2\pi}\lambda_1|_{[0,2\pi)}$ przez $t\mapsto a+re^{it}$. Nieznormalizowana miara długości na $C$ jest równa $2\pi r\,\mu_C$. W szczególności na okręgu jednostkowym $\mathbb T$ piszemy $\mu_{\mathbb T}$.
- Nie używamy w AZ samodzielnych $m$ ani $\sigma$ na oznaczenie tych miar. Nie utożsamiamy $\mu_C$ z miarą Lebesgue'a na prostej ani z $\lambda_2$. Każdy symbol miary wprowadzamy jawnie przed pierwszym użyciem; przy zmianie rozdziału przywołujemy definicję. Inne znaczenia $m$ i $\sigma$ pozostają bez zmian.


## Regularyzacja

- Zgodnie z decyzją użytkownika z 12.12.2026 stosujemy nazwę **regularyzacja** (regularyzować, regularyzowany) dla matematycznej operacji regularization, zamiast formy „regularizacja” i jej odmian. Dotyczy m.in. splotów, aproksymacji i obwiedni półciągłych. Nie zmieniamy odrębnego pojęcia regularności ani poprawnego terminu „wygładzanie”, gdy opisuje konkretną operację. Zachowujemy stabilne etykiety, ścieżki i historyczne raporty.
