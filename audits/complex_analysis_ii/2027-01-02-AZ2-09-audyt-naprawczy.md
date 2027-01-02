# AZ2-09 — audyt naprawczy (02.01.2027)

- Właściciel: AZ2-owner — aktywny wyłączny przydział.
- Baza wznowienia: `93ae351f05a7914ee69519f230b6fbe3253b3ed1`; rodzic zapisu: `4a894b8e5ced875bd8d57772796b9252c80c2611`.
- Plik: `drafts/pl/complex_analysis_ii/09-twierdzenie-riemanna-rocha-i-zadane-czesci-glowne.tex`; przed: `ffc8f44823d0773e22f8aa89851cc35db79662d1`; po: `1bbd6d168db432d1d240b05eb08062f57228ef1f` (1042 wiersze).
- Zakres: całość szkicu po przygotowaniu; 5/5 sekcji, 4/4 definicji, 11/11 wyników i dowodów, 3/3 przykładów, 2/2 uwag oraz tekst ciągły. Jeden audyt naprawczy; nie jest formalnym E3/DG-01, S3/R3 ani odbiorem technicznym.

## Odczyt jednostek i naprawy

| Jednostka (prefiks az2:) | Wynik odczytu i naprawa |
| --- | --- |
| def:bundle-euler-characteristic | Zgodne H^q i skończoność wszystkich wymiarów, χ jako pełna suma alternująca; doprecyzowano typ q. |
| prop:euler-point-increment | Ciąg AZ2-08 ma włókno L(p)_p i ewaluację ev⁺; dopisano morfizm i jądro. Wymiar 1, znak przyrostu poprawny przez sumę alternującą. |
| cor:euler-divisor-increment | Skręcenie ujemne przez L(-p), addytywne kroki, D=0 i trywialna wiązka sprawdzone. Doprecyzowano skończoność nośnika i stopień dzielnika w tekście poprzedzającym. |
| thm:meromorphic-section-existence | Bez RR z χ i h¹≥0; n≥0, n>−χ; jawne naturalne mnożenie snopów i rząd przekroju, holomorficzność poza p. |
| cor:analytic-picard-surjective | Uzupełniono definicje grup, identyfikację przez dzielnik przekroju, izomorficzną niezmienniczość stopnia, deg L_D=deg D i pełną dziedzinę stopnia. |
| thm:riemann-roch-line-bundle | Funktorialność kohomologii, izomorfizm L≃L_D i dualność Serre'a; rozróżniono dual wiązki i przestrzeni wektorowej. Brak algebraicznego RR w dowodzie. |
| def:riemann-roch-space | Podprzestrzeń, zero, nierówność współczynnikowa i skończoność wymiaru, istnienie dzielnika kanonicznego bez uprzedniej RR. |
| cor:riemann-roch-divisor | Jawny wybór omega_0, K≃L_C, L_D^vee≃L_{-D}; iloraz dwóch różniczek i równoważność liniowa uzasadniają niezależność wyboru C. |
| cor:canonical-degree-vanishing | h⁰(K)=g, dualność i deg K=2g−2. Stopień ujemny, zerowy i >2g−2 poprawne; brak odwrotnego wnioskowania poza hipotezami. |
| def:bundle-principal-parts | Nawiasy w sumie ilorazów, osadzenie snopów w meromorficznych przekrojach, przypadek D=0, zerowe klasy; typ R_D i niezależność kontrakcji od bazy w tekście. |
| thm:compact-principal-parts | Konieczność przez sumę residuów ALG-04; rozdzielono oznaczenie liczby punktów i przekroju. Jawne rozłączne otoczenia, gładka funkcja odcinająca, przedłużenie beta, typ (0,1), d(rho q omega), przesłanki i orientacja Stokesa na zwartym pierścieniu. Znak −2πi zgodny z B_L z AZ2-08; niedegeneracja i globalny u dają meromorficzne przedłużenie; zbiór rozwiązań afiniczny. Nie utożsamiamy klasy beta z morfizmem łączącym bez korekty znaku. |
| cor:compact-mittag-leffler | Trywialna wiązka, residua parowania, pusta rodzina i jednoznaczność modulo stałe; uzasadniono skończoność lokalnie skończonego nośnika na X. |
| def:meromorphic-differential-kinds | Spójna jawna konwencja obejmująca holomorficzne oraz zerową różniczkę; biegun prosty wymaga niezerowego residuum. |
| thm:differential-principal-parts | K⊗K^vee trywialna; typ rodziny Q i przekroju omega_c, R_D=c razy suma b_j1, konieczność i wystarczalność; różnica holomorficzna. |
| cor:differentials-second-third-kind | Rząd m≥2 i zerowe residuum; co najwyżej proste bieguny z warunkiem sumy. Dopisano obie implikacje oraz rachunek dw/w−dz/z=h'/h dz; pusta rodzina. |
| ex:rr-sphere | Genus przez S², przypadki n<0, n≥0, baza wielomianów i brak przeszkód residuowych; jawny zakres n≥0. |
| ex:rr-torus | Genus przez realny iloraz R²/Z², theta tworzy bazę przez h⁰=g; RR daje l(n[p])=n dla n>0. Res(a dz/z)=a, Res(dz/z²)=0; biegun rzędu 2 i baza 1,f. |
| ex:rr-genus-two | RR przy deg D=2, deg(C−D)=0; l=1 lub 2. W modelu stopnia 5 z parametrem v przy nieskończoności równanie v²=uQ(u), Q(0)=1, pochodna po u −1. Funkcja z ma biegun rzędu 2, niezależność 1,z, kanoniczność 2[p∞]. Przy w₀≠0 funkcja z−z₀ jest mapą przez pochodną 2w₀; (a+bz)/w nie ma podwójnego zera; l(2[p])=1. |

Uwagi o zakresie algebraicznym i porównaniu dowodu Mittag-Lefflera sprawdzone z dokładnymi hipotezami ALG-04. Dolbeault, Serre, Stokes, homologia sfery i torusa oraz hipereliptyczny model są stosowane na zgodnych kontraktach. Nie wprowadzono nowych przykładów ani twierdzeń; uzupełnienia to naprawa typów, jawności i przesłanek istniejącego zakresu.

## Przypięte wejścia (9/9 bez zmian względem przygotowania)

| ID | Ścieżka | Blob |
| --- | --- | --- |
| AZ2-01 | `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` |
| AZ2-04 | `drafts/pl/complex_analysis_ii/04-topologia-powierzchni-zwartych-i-wzor-riemanna-hurwitza.tex` | `ed05976fdabbfd842228586c1fa5730edad4fbf7` |
| AZ2-08 | `drafts/pl/complex_analysis_ii/08-kohomologia-dolbeaulta-i-dualnosc-serrea.tex` | `2380683cf4a70ef3147f0462c9c49e01d8389e8c` |
| AZ2-06 | `drafts/pl/complex_analysis_ii/06-dzielniki-i-holomorficzne-wiazki-liniowe.tex` | `fd09cf8c6cbfc532c3b0f8c3242b0420610b7ec6` |
| AZ2-05 | `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex` | `79e2d1f0682225ba95bc157ffcaaf84177469afc` |
| AZ2-07 | `drafts/pl/complex_analysis_ii/07-harmonicznosc-metryki-konforemne-i-rozklad-hodgea.tex` | `9a0ef185862d90db1beaf16532e38edccd06eb6c` |
| ALG-04 | `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` |
| TOP-09 | `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` | `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` |
| AZ1-37 | `chapters/pl/complex_analysis_i/37-twierdzenie-mittag-lefflera.tex` | `dec4d18fa0481201c25546b3aa5d6a9d85193087` |

Rejestry formalne i ograniczenia właścicieli pozostają jak w raporcie przygotowawczym: AZ2-01–08 odebrane lokalnie i przekazane centralnie, ALG-04 z otwartymi bramkami, AZ1-37 i TOP-09 według wcześniejszych świadectw na aktualnych źródłach. Nie nadano nowych statusów. Porównanie rodzica z bazą nie wykazało zmian żadnego wejścia; zachowano równoległy zapis DG-07.

## Diagnostyka

24/24 etykiety zachowane, 15/15 lokalnych i 43/43 kwalifikowanych wystąpień (38 celów, 9 plików) rozpoznane statycznie, parser 37 jednostek, 40440/40440 znaków, 58 odsyłaczy, 0 ostrzeżeń; zagnieżdżenie środowisk PASS, terminologia/mapy 1/1 bez naruszeń, standardy 0 kandydatów, SymPy 7/7 asercji nowych rachunków. Asercje SymPy: znak całki pierścienia dla rho(a)=1, rho(b)=0; różnica pochodnych logarytmicznych; pochodna po u równania hipereliptycznego przy zerze; cztery kolejne pochodne funkcji odcinającej. Są to pomocnicze kontrole symboliczne, nie pełny E3. Skrypty terminologii na kopii zakresowej w układzie chapters/pl. Statyczna kontrola odsyłaczy nie jest produkcyjnym resolverem. Nie kompilowano PDF i nie uruchamiano CI/globalnego resolvera. Zachowano etykiety i master AZ2-08, nie zmieniono wcześniejszych rozdziałów ani katalogu.

## Następny krok

Jeden wspólny E3/DG-01 całego AZ2-09 na blobie `1bbd6d168db432d1d240b05eb08062f57228ef1f`, ze szczególnym rozliczeniem trzech przykładów i wszystkich dowodów; nie ponawiać zgodnych wejść poprzednich rozdziałów.
