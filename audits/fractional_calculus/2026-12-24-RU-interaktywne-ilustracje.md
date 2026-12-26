# RU — osiem zatwierdzonych ilustracji Plotly
Inwentaryzacja ITER6 po rewizji TS-02: 12/12 źródeł RU zgodnych z produkcyjnym manifestem, sześć istniejących rysunków TikZ (RU-01/02/05/07/08/10) i brak zarejestrowanych ilustracji interaktywnych. Użytkownik przedtem zatwierdził osiem projektów, a 24 XII o 09:00 CET polecił dodać wszystkie, niezależnie od wcześniejszego limitu 12. Docelowo 6 statycznych + 8 interaktywnych = 14.

| Rozdział | Plik | Kotwica |
|---|---|---|
| RU-01 | ru_01_rl_kernel.html | rtpc:def:fractional-left |
| RU-02 | ru_02_rl_caputo.html | rtpc:ex:rl-caputo-affine |
| RU-03 | ru_03_gl_weights.html | rtpc:lem:gl-weights |
| RU-04 | ru_04_fractional_laplacian.html | rtpc:ex:fractional-laplacian-gaussian |
| RU-05 | ru_05_fractional_oscillator.html | rtpc:thm:mittag-linear-caputo |
| RU-07 | ru_07_mittag_leffler.html | rtpc:thm:mittag-asymptotic |
| RU-11 | ru_11_subdiffusion.html | rtpc:thm:time-subordination |
| RU-12 | ru_12_gl_convergence.html | rtpc:thm:CQ-convergence |

RU-04 zamiast roboczego RU-10, ponieważ symbol w całej przestrzeni i przykład funkcji Gaussa są rzeczywiście w RU-04. RU-02 jest świadomym, wcześniej zaakceptowanym rozszerzeniem rysunku statycznego; pozostałe nie powielają istniejących rysunków.
- Wykresy korzystają z istniejącego lokalnego pliku Plotly 3.3.1; nie pobierają zasobów z sieci. Parametry i legendy są opisane, punkt osobliwy t=0 nieudawany. Dyfuzja czasowa porównuje dokładne drugie momenty, nie przypisuje dyfuzji ułamkowej błędnego gaussowskiego kształtu rozkładu.
- Wykres Gaussa używa całki po półosi z unitarnej transformaty Fouriera; podstawienie ξ=v² i złożona metoda Simpsona z obcięciem ξ≤14, sprawdzenie wobec niezależnego jawnego wzoru hipergeometrycznego. Wskazany błąd maksymalny bezwzględny wynosi 2,20e-7.
- Uruchomiono rzeczywiste funkcje JavaScript z HTML przy 1233 konfiguracjach parametrów i dwóch szerokościach modelu (test Node z atrapą renderera). Wszystkie serie są skończone, wartości aktualizują się. Niezależne 1626 porównań z scipy/mpmath: maks. błędy gamma 1,60e-14, wagi GL 9,33e-15, funkcja Mittag-Lefflera 3,06e-12, dokładna pochodna GL 2,89e-15, laplasjan 2,20e-7. Zbieżność maksymalnego błędu GL dla siatek 8/32/128 potwierdzona dla pięciu rzędów. Test składni JavaScript preview.js PASS.
- 8/8 kotwic jednorazowych sprawdzono w rzeczywistych źródłach oraz przez wykonanie istniejącej funkcji appendAtlasChapterPlots z atrapą DOM: wszystkie wstawione przy odpowiednim obiekcie, bez fallbacku na koniec rozdziału. Rejestr tytułów i rejestr kotwic zawierają po jednym wpisie.
- Rzeczywisty przeglądarkowy test lokalny zablokowany: na komputerze chmurowym brak wykonywalnego Chromium zarówno domyślnego, jak i systemowego; usługa przeglądarkowa nie osiągnęła lokalnego serwera. Nie deklarujemy lokalnego renderowania PASS. Dodano jawny test browser smoke dla 8 plików na 390px/1024px i zmian suwaków do istniejącego workflow testów czytnika, wynik hostowany wymaga odbioru.
- Brak zmian w rozdziałach TeX RU i ich manifestach; brak zbędnej kompilacji PDF.

## Odbiór hostowany
Workflow Mathematical library application checks 51542577536, job reader-ui 159295119270: krok Verify fractional-calculus Plotly controls and placement keys zakończony sukcesem, wszystkie 16 przebiegów (8 wykresów na 390px i 1024px) PASS, wraz ze zmianami suwaków i potwierdzonymi kotwicami. Cały workflow ma niezależne zastane błędy: test statusu ramek Reader, bramka archiwalnej terminologii chart, testy rejestracji RRZ i niespójne preambuły TG/TR w Windows; nie są regresjami ośmiu wykresów RU. Brak zmian w źródłach RU.
