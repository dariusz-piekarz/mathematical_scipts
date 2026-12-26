# RTPC-01–29 — globalny S, etap 08: graf przechodni

Data: 2026-12-17. Baza odczytu: `0cec6c3794c3f5a92c8a67ee519bdb9d3de48b87` (ITER6).
Punkt odniesienia odbiorów: `b1718bc71ce3376b95ba094679c52d8df65b04cc`.
Wynik: **PASS zakresowy — graf jawny i sprawdzone rozszerzenie niejawne; globalny S pozostaje OPEN do końcowego rozliczenia archiwum i kompletności semantycznej.**

## Zakres i metoda

- 29/29 aktywnych rozdziałów RTPC; wszystkie ich bloby zgodne z wcześniejszą inwentaryzacją źródeł. Delta od punktu odniesienia do bazy audytu nie zmienia tych źródeł.
- 142 aktywne pliki źródłowe (29 RTPC + 113 pozostałych), w tym 54 źródła pierwszego przejścia i 59 dalszych; dodatkowo oddzielnie LST-26 (Zorn).
- Inwentaryzacja środowisk, etykiet, odsyłaczy i przypisania dowodów do jednostek; ręczne rozliczenie wykrytych SCC oraz istotnych relacji w obie strony. Nie jest to dowód kompletności wszystkich zależności niejawnych na podstawie samego skanera.
- RTPC: 678 jednostek formalnych, 434 środowiska dowodów, 692 różne lokalne etykiety, 1772 wystąpienia odsyłaczy (1772/1772 z rozpoznanym celem w badanym zakresie). 345 wystąpień zewnętrznych (315 atlasref, 30 ref/eqref), 147 różnych kluczy celów zewnętrznych. Bez niedomkniętych środowisk.
- Alias AM1-20::ma1:thm:linear-approximation prowadzi do AM1-21. Odsyłacz ma1:thm:riemann-uniform-limit z RTPC-11 (w. 157, 903) prowadzi przez alias dla tego źródła do AM1-30, a nie do drugiej etykiety AM2-10. Konfiguracja aliasów: blob `bbbb3240db8f02331219ff5a782ffb79cb3115d5`.
- Domknięcie kandydatów jawnych na poziomie jednostek formalnych: 981 węzłów (679 RTPC, 302 zewnętrzne; wśród RTPC specjalnie ujęta sekcja 1 RTPC-02 jako nośnik wyniku). Brak nierozpoznanego celu w osiągalnym grafie formalnym. Po dodaniu RN dla miar zespolonych oraz nierówności Bessela: 983 węzły. LST-26 sprawdzony oddzielnie.
- Znormalizowany graf kandydatów: 1729 różnych nietrywialnych krawędzi w tym zakresie; po odjęciu czterech niżej opisanych krawędzi niebędących przesłankami oraz dodaniu zweryfikowanych relacji z wcześniejszego rejestru niejawnego nie wykryto cyklu. Liczba ta oznacza krawędzie modelu audytowego, nie liczbę udowodnionych niezależnych twierdzeń.

## Rozliczenie SCC

| SCC i wiersze bazowe | Rozstrzygnięcie |
|---|---|
| RTPC-22 def. całki Bochnera na dowolnej przestrzeni miary (709–746) → tw. o istnieniu (747 i nast.) | Definicja zapowiada istnienie; dowód istnienia używa wcześniejszej silnej mierzalności, funkcji prostych, reprezentanta i aproksymacji, zupełności przestrzeni docelowej. Nie przyjmuje istnienia całki jako przesłanki. Usunięta krawędź zapowiedzi 709→747 (w. 744). |
| RTPC-24 def. Dunforda (30–57) → RTPC-25 def. Pettisa (30 i nast.) | Odsyłacz w. 56 wskazuje późniejszy warunek silniejszy, nie przesłankę definicji Dunforda; definicja Pettisa korzysta z reprezentacji Dunforda, nie odwrotnie. Usunięta krawędź 24:30→25:30. |
| RTPC-26 def. Gelfanda (35–61) → tw. o istnieniu (88–210) → przykład (454 i nast.) | Istnienie oraz addytywność w topologii słabej z gwiazdką są wykazane przed przykładem negatywnym. Przykład posługuje się jawnym reprezentantem w dualu (funkcją charakterystyczną zbioru), nie zakłada dowodzonego wniosku. Usunięta krawędź zapowiedzi 35→88 (w. 59). |
| FA-13 rozkład ortogonalny (162–190) → operator sprzężony (675–705) → reprezentacja Riesza w przestrzeni Hilberta (243–274) → rozkład ortogonalny | Równanie samosprzężoności rzutu jest wykazane bezpośrednio przez tożsamość iloczynów skalarnych; późniejsze twierdzenie o sprzężeniu służy wyłącznie notacji. Usunięta krawędź 162→675 (w. 186). |

Trzy odsyłacze w tytułach opóźnionych dowodów RTPC-16 zidentyfikowano jako przypisanie dowodu, nie samoużycie wyniku: w. 993–1012 i 1364–1390 do tw. o własnościach R* (w. 601), w. 1735–1837 do tw. Gaussa–Greena (w. 623). Osiem pozostałych samoodsyłaczy to użycie poprzednich równań z tego samego dowodu (RTPC-23 pięć razy, RTPC-27 raz, RTPC-28 dwa razy).

## Powroty i rozszerzenie niejawne

W 142 plikach zidentyfikowano 51 wystąpień jawnego odsyłacza zewnętrznego do RTPC; pięć ma źródło w osiągalnej jednostce formalnej:
- ME-17, w. 571: przykład Cantora → RTPC-05, tw. o pierwotnej Lebesgue'a. Konstrukcja miary jest niezależna; brak bezwzględnej ciągłości można rozpoznać przez sumy na przedziałach Cantora.
- ME-17, w. 734, 741, 744: przykład momentów → RTPC-09 (oscylacje i narzędzia Riemanna–Stieltjesa), RTPC-11 (miara a całka Kurzweila–Stieltjesa). Konstrukcja miary i momentów poprzedza porównanie całek; brak cyklu w tej drodze.
- GMT-02, w. 344: tw. o podstawowym twierdzeniu rachunku dla całki Lebesgue'a → RTPC-02, sekcja o pierwotnej. RTPC-02 używa odrębnego twierdzenia GMT-02 o różniczkowaniu miar/całek (thm:lebesgue-diff-25), nie tw. FTC-lebesgue-25 (w. 334–345). RTPC-03/06 korzystają z FTC bez cyklu.

Pozostałych 46 powrotów nie utożsamia się automatycznie z zależnościami dowodowymi: ich źródło leży poza osiągalnymi węzłami formalnymi modelu. Nie stwierdzono dodatkowego SCC w modelu.

Rozliczenie rejestru etapu 06: zweryfikowano odwołania do Riesza–Fischera, rozkładu Lebesgue'a, RN, Fubiniego, Lagrange'a, Banacha–Steinhausa, Hahna–Banacha (rozdzielanie i normowanie), Minkowskiego, Tonellego dla uzupełnionego produktu, Fatou, Bessela, Banacha–Alaoglu i Höldera. Skorygowano kwalifikację w. 626 w RTPC-20 (funkcjonał normujący, nie odrębna przesłanka rozdzielania); stary adres RTPC-21 w. 270 zastąpiony aktualnym jawnym odwołaniem w w. 299–300, a RTPC-25 w. 312 — jawnymi odwołaniami do FA-06/08 w w. 400–402. W RTPC-28 RN dla miar zespolonych jest potrzebny dla skalarnych współrzędnych (w. 275–281, 512), nie dla dodatnich gęstości w w. 442, 1170, 1343. ME-18::thm:RN-complex-18 (w. 370) odwołuje się do RN sigma-skończonego i wariacji gęstości; oba cele są już w domknięciu. FA-13::lem:bessel13 (w. 317) wynika z ortogonalności i Pitagorasa. W przypadku RTPC-04 w. 177 i RTPC-28 w. 1066 Zorn ma właściciela LST-26::thm:choice-zorn (w. 269), którego argument korzysta z tw. o dobrym uporządkowaniu (w. 211), tw. Hartogsa (w. 122) oraz podstawowych konstrukcji ZF; brak powrotu do RTPC. Blob LST-26: `a67f45006dcf0a40cdb5d8b7b6f7b7d2947fa4d2`.

Zachowany wcześniejszy odbiór RTPC-17/19: lemat o przyroście wektorowym oparty na skalarnym Lagrange'u i Hahnie–Banachu, nie na późniejszym twierdzeniu o przyroście RTPC-17.

## Granice odbioru

Nie zmieniono źródeł, statusów E3/DG-01/R3/S3 ani kanonicznych rejestrów; nie uruchamiano ponownie CI/PDF ani resolvera produkcyjnego. Nie deklaruje się globalnego S PASS jedynie na podstawie domkniętego grafu jawnego. Do końcowego odbioru pozostaje porównanie semantyczne nierozliczonych fragmentów archiwalnego AF-15B oraz wykaz rzeczywistych luk rachunku Banacha względem uzgodnionego zakresu (oddzielnie od ewentualnego rozszerzenia programu). Nie należy ponawiać odebranych 29 rozdziałów.

## Manifest plików wejściowych (142 blobów)

| Rozdział | Blob SHA | Plik |
|---|---|---|
| AM1-01 | `cadee2dd5ee3d886cc999ce23b333b2a421e338e` | `chapters/pl/mathematical_analysis_i/01-konstrukcja-systemow-liczbowych.tex` |
| AM1-02 | `93d34f694043d01406d5ee8e000071f12e16a830` | `chapters/pl/mathematical_analysis_i/02-konstrukcja-liczb-rzeczywistych.tex` |
| AM1-03 | `baf4a74bf74bdde7fdc62cae12ca714c57b42995` | `chapters/pl/mathematical_analysis_i/03-ciala-uporzadkowane-i-zupelnosc.tex` |
| AM1-04 | `9bb784e2d71eb03180cf14c02bf3ab25039ec0be` | `chapters/pl/mathematical_analysis_i/04-rozszerzenia-systemu-liczb-rzeczywistych.tex` |
| AM1-05 | `62e8f90f134b03e710dbe4d5eb04a4962cb855c5` | `chapters/pl/mathematical_analysis_i/05-liczby-zespolone.tex` |
| AM1-06 | `75ac24ce5853af095b9d074e0860915ea283077e` | `chapters/pl/mathematical_analysis_i/06-ciagi-w-przestrzeniach-metrycznych.tex` |
| AM1-07 | `9fe0ffef4840bb26fa5191a8fd6c976ec5a6d7b8` | `chapters/pl/mathematical_analysis_i/07-podciagi-ciagi-cauchyego-i-zupelnosc.tex` |
| AM1-08 | `3f921b361fc1b9d580b980e2a923e9ecc71e03a3` | `chapters/pl/mathematical_analysis_i/08-granica-dolna-i-granica-gorna.tex` |
| AM1-09 | `4b9c0d0e64d07e895df55dee35619bfa91183783` | `chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex` |
| AM1-10 | `274abafdb8a1b9adc2d3cc48217573855d82799d` | `chapters/pl/mathematical_analysis_i/10-zbieznosc-warunkowa-i-przestawienia.tex` |
| AM1-11 | `5c7500859528b2ac28e5d931a1053d0c01dc54db` | `chapters/pl/mathematical_analysis_i/11-iloczyn-cauchyego-szeregow.tex` |
| AM1-12 | `bc09630d7e82099188dff99e6bd5fc5b8a774754` | `chapters/pl/mathematical_analysis_i/12-iloczyny-nieskonczone.tex` |
| AM1-13 | `305a1565d09c11ea46ef5de2a6d6252f54ade966` | `chapters/pl/mathematical_analysis_i/13-metody-sumowania.tex` |
| AM1-14 | `dac3e774841e2cbe40ebb0bc9ef90ac922bfba4b` | `chapters/pl/mathematical_analysis_i/14-granica-funkcji.tex` |
| AM1-15 | `157d722f4814c0f2406340842e287a1b4643c05e` | `chapters/pl/mathematical_analysis_i/15-funkcje-ciagle.tex` |
| AM1-16 | `849665a5fdb714cc1287f1995a7cf07d33c958f3` | `chapters/pl/mathematical_analysis_i/16-jednostajna-ciaglosc.tex` |
| AM1-17 | `175c8dec9253872a2618aebdac3224f957618f0a` | `chapters/pl/mathematical_analysis_i/17-funkcje-monotoniczne.tex` |
| AM1-18 | `fb727712c1894027040752ae8fe8dcfe1d577796` | `chapters/pl/mathematical_analysis_i/18-ciagi-i-szeregi-funkcyjne.tex` |
| AM1-19 | `dde8ad26b80227af2527d142bc1c42bb00f629a4` | `chapters/pl/mathematical_analysis_i/19-funkcje-elementarne.tex` |
| AM1-20 | `2839b704e2d8d2138ff56fd04b32c1c19b8597c7` | `chapters/pl/mathematical_analysis_i/20-funkcje-patologiczne.tex` |
| AM1-21 | `5a85d47fe928ff86b28419f1d9b9fd820e5c9f01` | `chapters/pl/mathematical_analysis_i/21-pochodna.tex` |
| AM1-22 | `7144941f847ae2510419857f52b5ae1d08f55477` | `chapters/pl/mathematical_analysis_i/22-twierdzenia-o-wartosci-sredniej.tex` |
| AM1-23 | `885a39e2f6698e1b258f9590b93ccdb2d410676c` | `chapters/pl/mathematical_analysis_i/23-pochodne-wyzsze.tex` |
| AM1-24 | `03c805050d997f7be0ed0976e51a13b12e5ef838` | `chapters/pl/mathematical_analysis_i/24-twierdzenie-taylora.tex` |
| AM1-25 | `261e4d39ca2955a675328569e5c256294df9b47a` | `chapters/pl/mathematical_analysis_i/25-przebieg-zmiennosci-funkcji.tex` |
| AM1-26 | `f4be2e21d3aecda1f3c0564a80a91ed0d1fa39fd` | `chapters/pl/mathematical_analysis_i/26-wypuklosc-i-wkleslosc.tex` |
| AM1-27 | `b367745d62945be0ca2a38e233bf2e8b669eedc4` | `chapters/pl/mathematical_analysis_i/27-asymptotyka.tex` |
| AM1-28 | `369ca2c553a5622786a231b8d47f1ee8db753615` | `chapters/pl/mathematical_analysis_i/28-wlasnosci-pochodnych.tex` |
| AM1-29 | `c690b2584807b5334879c991ad420415ebd14230` | `chapters/pl/mathematical_analysis_i/29-funkcje-pierwotne.tex` |
| AM1-30 | `18657333469cfc952e6b459c653db0bad836dc40` | `chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex` |
| AM2-01 | `d59f49a4be995e49ad0414898c1f0ba57d5d4f52` | `chapters/pl/mathematical_analysis_ii/01-przestrzenie-unormowane-i-banacha.tex` |
| AM2-02 | `06ffa6f3b9788710909a6a32c6e58f0911d59f55` | `chapters/pl/mathematical_analysis_ii/02-szeregi-w-przestrzeniach-banacha.tex` |
| AM2-03 | `89a54f157f46d4e72229799a66d4b5c027c5745b` | `chapters/pl/mathematical_analysis_ii/03-zbieznosc-bezwzgledna-warunkowa-i-bezwarunkowa.tex` |
| AM2-04 | `4f1ece7459dbd1748fe2a0c727cae5b220acbcf1` | `chapters/pl/mathematical_analysis_ii/04-iloczyny-cauchyego.tex` |
| AM2-05 | `a1569fa962b101008294c753851b3e89e5e78db9` | `chapters/pl/mathematical_analysis_ii/05-iloczyny-nieskonczone.tex` |
| AM2-06 | `3baea9cc8ffda56bc136d1d184a0302a7e7c85b3` | `chapters/pl/mathematical_analysis_ii/06-rodziny-sumowalne-i-szeregi-wielokrotne.tex` |
| AM2-07 | `13e140daaaa524211beae9b4283cf534bfff0951` | `chapters/pl/mathematical_analysis_ii/07-algebry-banacha-i-szereg-neumanna.tex` |
| AM2-08 | `0b4d1ddf68c094055c4987c853854ff48d0d95a8` | `chapters/pl/mathematical_analysis_ii/08-zbieznosc-punktowa-i-jednostajna.tex` |
| AM2-09 | `c2099871bd8f0ac72d3424f16ecbdee5c241a360` | `chapters/pl/mathematical_analysis_ii/09-szeregi-funkcyjne.tex` |
| AM2-10 | `4cf7afad74fe86e2e1f73027804d0535611920ad` | `chapters/pl/mathematical_analysis_ii/10-ciaglosc-rozniczkowanie-i-calkowanie-granic.tex` |
| AM2-11 | `f56c1a4531d06da2d374a634544f40f5dc2fb273` | `chapters/pl/mathematical_analysis_ii/11-szeregi-potegowe.tex` |
| AM2-12 | `4c045857c6b12f5ae86d896cf9a75e273532003b` | `chapters/pl/mathematical_analysis_ii/12-teoria-aproksymacji.tex` |
| AM2-13 | `e7a3ce5bf99aa05916e387b0bdbd2681b56dca36` | `chapters/pl/mathematical_analysis_ii/13-granice-i-ciaglosc-funkcji-wielu-zmiennych.tex` |
| AM2-14 | `13da0e04fb9a148758690b6e3c945d0b5a865e47` | `chapters/pl/mathematical_analysis_ii/14-pochodne-czastkowe-i-kierunkowe.tex` |
| AM2-15 | `50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac` | `chapters/pl/mathematical_analysis_ii/15-pochodna-frecheta-i-rozniczka-zupelna.tex` |
| AM2-16 | `8616b2a5f08b3069255c4002af7d06c8ef7041bf` | `chapters/pl/mathematical_analysis_ii/16-twierdzenia-o-wartosci-sredniej.tex` |
| AM2-18 | `2b379ccb347a4134b74dba32e96bb8d3051a77ab` | `chapters/pl/mathematical_analysis_ii/18-twierdzenie-taylora.tex` |
| AM2-21 | `38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4` | `chapters/pl/mathematical_analysis_ii/21-twierdzenie-o-funkcji-odwrotnej.tex` |
| AM2-28 | `3a0c89487cef8963a2ab2fb60c91025ce3761465` | `chapters/pl/mathematical_analysis_ii/28-calka-riemanna.tex` |
| AM2-35 | `b8c84a3e028fb7c30ce85930f621a234f9e65851` | `chapters/pl/mathematical_analysis_ii/35-krzywe-dlugosc-i-prostowalnosc.tex` |
| DG-12 | `f48e3bf423b972633da5ea1c541e955cacf11a0c` | `chapters/pl/differential_geometry_and_topology/12-koneksje-i-transport-rownolegly.tex` |
| DG-13 | `b4b63a78e859a905f7fb728a2bc930c16c8afc87` | `chapters/pl/differential_geometry_and_topology/13-geodezyjne-odwzorowanie-wykladnicze-i-zupelnosc.tex` |
| DT-01 | `4ffef9134b31be75daf4d26c07d4baf70ab90448` | `chapters/pl/distribution_theory/01-przestrzenie-funkcji-gladkich-i-schwartza.tex` |
| FA-03 | `0e579febde01c95ee8d0c2779d3d6bfb6498c414` | `chapters/pl/functional_analysis/03-sieci-struktura-jednostajna-i-zupelnosc.tex` |
| FA-05 | `f2036e58a51c604c23a2a0d144770ba030181445` | `chapters/pl/functional_analysis/05-przestrzenie-lokalnie-wypukle-i-seminormy.tex` |
| FA-06 | `4979dd42f42c84bc97491a79baff40933fc080a5` | `chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex` |
| FA-07 | `4edb200d86a8a8a65f1eca49aa64b3fcd18cdb1e` | `chapters/pl/functional_analysis/07-oddzielanie-zbiorow-wypuklych-polary-i-twierdzenie-bipolarne.tex` |
| FA-08 | `67410e35c027ac20b360fe4f11a54a8a2122ae73` | `chapters/pl/functional_analysis/08-pary-dualne-i-topologie-slabe.tex` |
| FA-09 | `2a631405cb1440018041234409f45e69b244626e` | `chapters/pl/functional_analysis/09-banach-alaoglu-krein-milman-i-topologia-mackeya.tex` |
| FA-10 | `b274553bd95a29c9ef8ee594b1460a25a1951c81` | `chapters/pl/functional_analysis/10-przestrzenie-beczkowe-i-bornologiczne-twierdzenie-banacha-steinhausa.tex` |
| FA-11 | `cb593cb1da27f83de06925d4bd3b02a64386f88d` | `chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex` |
| FA-12 | `1054d3936c5cb3977bf7075087c242ea97add9e7` | `chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex` |
| FA-13 | `a929412e3ed8784163d6fd3101c468d518a836a3` | `chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex` |
| FA-26 | `0d8b965ae3588ef241754e087e9ef11ff96c09e9` | `chapters/pl/functional_analysis/26-geometria-przestrzeni-banacha-refleksywnosc-i-zwartosc-slaba.tex` |
| GMT-01 | `dc0617f5844848512a5423e7b171c7326691ae9f` | `chapters/pl/geometric_measure_theory/01-twierdzenia-pokryciowe-vitaliego-i-besicovitcha.tex` |
| GMT-02 | `3cc5e673bc5ea8f56ccdfecd205765d024695342` | `chapters/pl/geometric_measure_theory/02-rozniczkowanie-calek-i-miar.tex` |
| GMT-03 | `71a6089d3274f84437d07ce9a27b30c133551129` | `chapters/pl/geometric_measure_theory/03-miara-hausdorffa-i-wymiar-hausdorffa.tex` |
| GMT-04 | `6729ae31540fb3fa436d28c42a14f03250c2de4c` | `chapters/pl/geometric_measure_theory/04-miary-na-rozmaitosciach-ujecie-miarowo-teoretyczne.tex` |
| GMT-05 | `bf445bdd77cf1d3951cd06b8b33250650338dfb0` | `chapters/pl/geometric_measure_theory/05-wzor-na-pole-powierzchni-krotnosci-i-koobszar.tex` |
| GMT-06 | `6f599e2d588b8eb4f5ae35d629d424528a034d63` | `chapters/pl/geometric_measure_theory/06-zbiory-prostowalne-funkcje-bv-i-zbiory-o-skonczonym-obwodzie.tex` |
| GMT-07 | `e8d2e922a4d7c094ad7fd83ac7c9f833b97b3a42` | `chapters/pl/geometric_measure_theory/07-dzety-od-geometrii-rozniczkowej-do-teorii-miary.tex` |
| GT-01 | `1e8ee853eb9915d96913e5a0a8cdb5e32f2ec5f6` | `chapters/pl/general_topology/01-przestrzenie-topologiczne.tex` |
| GT-02 | `53a8dc7e62590a9011bd5858eedb4141c5f38162` | `chapters/pl/general_topology/02-operacje-topologiczne-na-zbiorach.tex` |
| GT-03 | `0a54f9566d13b77080081455128136ff00e2b864` | `chapters/pl/general_topology/03-odwzorowania-ciagle.tex` |
| GT-04 | `412f4b1c1da6e38559acf53cf614351cc5364503` | `chapters/pl/general_topology/04-konstrukcje-przestrzeni-topologicznych.tex` |
| GT-05 | `462acd8f3e1e350478d921429118ec19ac7f4ca8` | `chapters/pl/general_topology/05-aksjomaty-oddzielania.tex` |
| GT-06 | `71d7b30abb97286b7c64ddd5e369ec9f69ea1ff5` | `chapters/pl/general_topology/06-zbieznosc-topologiczna.tex` |
| GT-07 | `68938a73015cb1857de29369f0d6939d0420fb18` | `chapters/pl/general_topology/07-zwartosc.tex` |
| GT-08 | `51b5cd2adf19a0345510bd14d5c0ac318cef3ae1` | `chapters/pl/general_topology/08-spojnosc.tex` |
| GT-09 | `f483271af93842198c094c95f73a68584e835215` | `chapters/pl/general_topology/09-aksjomaty-przeliczalnosci.tex` |
| GT-10 | `1bc0fb72953cb70bcec7c60d3c2fc222ba1851c6` | `chapters/pl/general_topology/10-metryzowalnosc.tex` |
| GT-11 | `5bffe8d4529bf64113ad4cd085daeffa6535ccdc` | `chapters/pl/general_topology/11-zupelnosc-i-twierdzenie-bairea.tex` |
| GT-12 | `13597073db07742089b82ae3fc9878733dea5e88` | `chapters/pl/general_topology/12-przestrzenie-jednostajne.tex` |
| GT-13 | `160a4cb67698525f0f5c08f56f3d8bb3cbfa0623` | `chapters/pl/general_topology/13-zupelnosc-jednostajna-i-uzupelnienia.tex` |
| GT-14 | `fc84b40531bbf07ba5348f90323e168edf2abae1` | `chapters/pl/general_topology/14-zwartosc-lokalna.tex` |
| LA-08 | `54e1301ee07faa6487020d5dc782dd4ab7f96266` | `chapters/pl/linear_algebra/08-odwzorowania-wieloliniowe.tex` |
| ME-01 | `9bf638e425995a6a6863dfc5656dd1c419e670ae` | `chapters/pl/measure_theory/01-rodziny-zbiorow-i-przestrzenie-mierzalne.tex` |
| ME-02 | `7eb4751ce38e55a5cbc8f2c796fe4ca0b1b20e7c` | `chapters/pl/measure_theory/02-miary-i-ich-podstawowe-wlasnosci.tex` |
| ME-03 | `75791ebfd0e487fded6ceb634e7ed8083f46baf7` | `chapters/pl/measure_theory/03-miary-zewnetrzne-i-konstrukcja-caratheodoryego.tex` |
| ME-04 | `5909ede35bd1d0a5aede12c5c994003fd69d88a2` | `chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex` |
| ME-05 | `f9fe12f517ce1582b122b7a0d84e2c4941f9d767` | `chapters/pl/measure_theory/05-struktura-przestrzeni-mierzalnych.tex` |
| ME-06 | `7cc4bf6e9b3bdbd04c8ec25a93e9d764ac52a696` | `chapters/pl/measure_theory/06-funkcje-mierzalne-i-ich-aproksymacja.tex` |
| ME-07 | `f839edb8fcc6d3e4d21e2cd300b8e635a50d99c6` | `chapters/pl/measure_theory/07-konstrukcja-calki-lebesguea.tex` |
| ME-08 | `f3b6b0a687891c507585dabd9738ef8acad83c7b` | `chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex` |
| ME-09 | `dbae19384665dd8f847b301b06a6515fbc4d4116` | `chapters/pl/measure_theory/09-rodzaje-zbieznosci-funkcji-mierzalnych.tex` |
| ME-10 | `834e385c83b4fbaad1ccfd9e16ccceda168f5e6d` | `chapters/pl/measure_theory/10-regularnosc-funkcji-mierzalnych-i-aproksymacja-funkcjami-ciaglymi.tex` |
| ME-11 | `f3ce219bb4573c2e8c2b21814c13c6463aa9d920` | `chapters/pl/measure_theory/11-calki-zalezne-od-parametru.tex` |
| ME-12 | `f19810777ce1c0780a1ccb53636b76199a9ffa0f` | `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex` |
| ME-13 | `29a2ddd208d01b7a28d6fb8083b9cc0426d092c4` | `chapters/pl/measure_theory/13-zamiana-zmiennych-w-calce-lebesguea.tex` |
| ME-14 | `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5` | `chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex` |
| ME-15 | `843bcc7b5252f0acaaee720f468bf2d686b39e8a` | `chapters/pl/measure_theory/15-dualnosc-wypuklosc-i-slaba-zbieznosc-w-przestrzeniach-lp.tex` |
| ME-16 | `9a5db7b53a74cc9ce4844f95cceba3ae81db3cc8` | `chapters/pl/measure_theory/16-miary-ze-znakiem-miary-zespolone-i-wariacja-calkowita.tex` |
| ME-17 | `055bac887817f29c183970646777a497e22271d9` | `chapters/pl/measure_theory/17-bezwzgledna-ciaglosc-osobliwosc-i-rozklad-lebesguea-miar.tex` |
| ME-18 | `e009b08a5d480c55402cbf29d717e9c74805d26a` | `chapters/pl/measure_theory/18-twierdzenie-radona-nikodyma-i-pochodne-miar.tex` |
| ME-19 | `e11c292e491b03218ceda5f4998a6a26109fb578` | `chapters/pl/measure_theory/19-zastosowania-twierdzenia-radona-nikodyma.tex` |
| ME-20 | `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c` | `chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex` |
| ME-21 | `87a497048f3ffde0bffb4898d00dfe6e92eb80be` | `chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex` |
| ME-22 | `a4cda3335f8ff83488f3a147a5094bb644135d38` | `chapters/pl/measure_theory/22-zbieznosc-miar-twierdzenie-portmanteau-i-zwartosc-prochorowa.tex` |
| ME-23 | `f83ad003be4d8b242756024dbeb59d978f9173a1` | `chapters/pl/measure_theory/23-miara-haara-na-grupach-lokalnie-zwartych.tex` |
| PDE-06 | `ed1b662b3f324d0efca35e7a77e9729217b125f1` | `chapters/pl/partial_differential_equations/06-metody-fouriera-i-rozdzielenie-zmiennych.tex` |
| PDE-07 | `dfd8c662d38147ae1a02d655aafdb2d69e24dc22` | `chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex` |
| PDE-08 | `f6133ce4bd38f75938f0ca00e32c91382d0fc29c` | `chapters/pl/partial_differential_equations/08-transformata-fouriera-i-dystrybucje-temperowane.tex` |
| PDE-09 | `30091fad12a19e8bc03c3067f84f30c847e43dfe` | `chapters/pl/partial_differential_equations/09-przestrzenie-sobolewa.tex` |
| RTPC-01 | `16e4c983e4f6ecf1f1ce92730d8e907e961d178e` | `chapters/pl/extended_differentiation_integration/01-pochodne-uogolnione.tex` |
| RTPC-02 | `51595165475d39d5a2afc25369abdfaa18edacc3` | `chapters/pl/extended_differentiation_integration/02-rozniczkowanie-a-teoria-miary.tex` |
| RTPC-03 | `0290f3f5869c016a050375b8bacdf0b34ce5da17` | `chapters/pl/extended_differentiation_integration/03-bv-ac-acg.tex` |
| RTPC-04 | `ef91be981648a81befd0deae32d5295afe212572` | `chapters/pl/extended_differentiation_integration/04-calka-kurzweila-henstocka.tex` |
| RTPC-05 | `b843625cd4b5f5b735ed1d266350ee0e77725531` | `chapters/pl/extended_differentiation_integration/05-calka-mcshane-a-i-przestrzenie-bv-ac.tex` |
| RTPC-06 | `4610a57dbf00d0a290d5bac41ec040ea56afb5dd` | `chapters/pl/extended_differentiation_integration/06-waska-calka-denjoya.tex` |
| RTPC-07 | `bc9003483fe4e10124ce7ce6d7caa9cd6e7de838` | `chapters/pl/extended_differentiation_integration/07-calka-perrona.tex` |
| RTPC-08 | `00fde330c5a2d3576fb07e6c570538ad2c41f43d` | `chapters/pl/extended_differentiation_integration/08-szeroka-calka-denjoya.tex` |
| RTPC-09 | `33943d9b27c9935d8aaee6d368a11a0390b95c5c` | `chapters/pl/extended_differentiation_integration/09-calka-riemanna-stieltjesa.tex` |
| RTPC-10 | `6343174887674c5f9660ba2de2bf6dab675b1309` | `chapters/pl/extended_differentiation_integration/10-calka-lebesguea-stieltjesa.tex` |
| RTPC-11 | `65dbb642a3b402bea93c00fee79c92317cfff848` | `chapters/pl/extended_differentiation_integration/11-calka-kurzweila-stieltjesa.tex` |
| RTPC-12 | `09fa84502ab33ba7ad97a7b6a9e21c7e4f0370bf` | `chapters/pl/extended_differentiation_integration/12-rachunek-calek-cechowanych.tex` |
| RTPC-13 | `c697f1676efaf34b86444113a3f96c5235169286` | `chapters/pl/extended_differentiation_integration/13-daniell-stone-i-porownanie-calek.tex` |
| RTPC-14 | `ef4ee981561165de7dae62494f95b4fcf7647d2c` | `chapters/pl/extended_differentiation_integration/14-wielowymiarowa-calka-kh.tex` |
| RTPC-15 | `989273c04cbfaffad042f941b40d993f38094999` | `chapters/pl/extended_differentiation_integration/15-calka-mawhina.tex` |
| RTPC-16 | `65d19b12b9f0118b3fb3f86281426e427ab36801` | `chapters/pl/extended_differentiation_integration/16-calki-pfeffera.tex` |
| RTPC-17 | `cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1` | `chapters/pl/extended_differentiation_integration/17-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex` |
| RTPC-18 | `f5d619226eaf83139d5eae9de725d6500c5d79a3` | `chapters/pl/extended_differentiation_integration/18-pochodne-wyzszych-rzedow-i-lokalne-twierdzenia-analizy-nieliniowej.tex` |
| RTPC-19 | `9c878afbe70cc4627ebc060a180fc1e88970bf43` | `chapters/pl/extended_differentiation_integration/19-granice-calek-i-pochodnych.tex` |
| RTPC-20 | `a714c6d9618d9ee7cbe2677e0b4502c53abd27f0` | `chapters/pl/extended_differentiation_integration/20-funkcje-pierwotne.tex` |
| RTPC-21 | `cf64a482ceadb4563db927eb0dbaedfe10a66cd9` | `chapters/pl/extended_differentiation_integration/21-calkowanie-funkcji-w-przestrzeniach-lokalnie-wypuklych.tex` |
| RTPC-22 | `5ce6320cc7a77d961ce59fbb95db85068c971e4a` | `chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex` |
| RTPC-23 | `39db9c77e4311609e37f6a24a9940400621965af` | `chapters/pl/extended_differentiation_integration/23-birkhoff.tex` |
| RTPC-24 | `fdea30f2a18d0b41396a99baf4d2eb64b8e92fa2` | `chapters/pl/extended_differentiation_integration/24-dunford.tex` |
| RTPC-25 | `08414738f52a850b2edf4ca78fed99d9cd5b16d4` | `chapters/pl/extended_differentiation_integration/25-pettis.tex` |
| RTPC-26 | `e1ffa1d80de8b2ad35a55ed10821a7b672377bc7` | `chapters/pl/extended_differentiation_integration/26-gelfand.tex` |
| RTPC-27 | `9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77` | `chapters/pl/extended_differentiation_integration/27-miary-i-porownanie-calek.tex` |
| RTPC-28 | `3d30a3f4e98962fb85c78245c078327b4952cc22` | `chapters/pl/extended_differentiation_integration/28-rozniczkowanie-calek-wektorowych.tex` |
| RTPC-29 | `24ac4c70026d351b9fbe660995fd8c0d598567cc` | `chapters/pl/extended_differentiation_integration/29-wektorowe-calki-stieltjesa.tex` |
