# RTPC-01–29 — globalny S, etap 09: domknięcie pozostałości AF-15B i zakres rachunku Banacha

Data 2026-12-17. Baza odczytu `d628902532e83f7e96bbe92c27c716dd3ea8cdd8` (ITER6, porównanie z gałęzią identical). Kontynuacja etapu 08. Bez ponawiania dowodów, E3/DG-01/S3/R3, CI/PDF i resolvera.
**Wynik: PASS zakresowy dla pozostałości AF-15B; 29/29 zgodnych formalnych odbiorów. Globalny S pozostaje OPEN do realizacji już uzgodnionego rozpoznania/koniecznych rozszerzeń rachunku funkcyjnego, nie z powodu wykrytego błędu w 29 dotychczasowych rozdziałach.**

## 1. Rozliczenie AF-15B

Pełne archiwalne źródło z rodzica usunięcia `cb345d0aaac79475cd2f143b2c05dc6c2ab40305`, blob `3ce034449f7298dd37e0e328a8e2b7a5749bf3d3`. Wszystkie 118 odrębnych etykiet obecne dokładnie raz w RTPC-22–28 (18+13+4+11+6+44+22), brak kolizji w tej migracji.

Ponowiono jedynie przesiew fragmentów słabo dopasowanych, nie matematykę: akapity >=35 tokenów po usunięciu komentarzy i nazw poleceń TeX; pięciowyrazowe ciągi, udział tych występujących w co najmniej jednym z siedmiu aktualnych plików. Przy tej jawnej normalizacji 34 z 227 akapitów poniżej 35%, w poprzednim etapie 36/225 przy nieco innej normalizacji i zbiorze porównawczym. Dodatkowo rozliczono trzy najbliższe progu (35–37%). Nie interpretujemy liczników jako liczby niezależnych jednostek, ani nie zakładamy, że sam test tekstowy rozlicza wcześniejsze 36 dokładnie jeden do jednego; odczyt kontekstu tematycznego obejmuje poniższe grupy i poprzednie ustalenia etapu 06.

| Wiersze AF-15B (początki akapitów) | Aktualny cel i wniosek semantyczny |
|---|---|
| 41 | RTPC-22 w. 37–55, mierzalna funkcja prosta, skończony mierzalny podział przez komórki przecięć; zachowane i rozszerzone typy. |
| 390 | RTPC-22 w. 386–, zupełność Bochnera dla p od 1 do nieskończoności; norma i wybór podciągu Cauchy'ego rozpisane, oddzielone przypadki końcowe. |
| 633 | RTPC-23 w. 4–9 i RTPC-27, tw. o mierze Birkhoffa oraz półnormie; przekierowanie dawnych ME-30 rozliczone w etapie 07. Brakujący dosłowny akapit jest historycznym powiązaniem, nie brakującym wynikiem. |
| 874, 944, 1198 | RTPC-23 w. 343–462, 512–, 998–1031: jednoznaczność/liniowość/restrykcja/komutacja, Bochner implikuje Birkhoffa, zbieżność zmajoryzowana z mierzalnością norm różnic i wspólną majorantą. Zachowana jednostajność po zbiorach oraz brak wymogu refleksywności/ośrodkowości. |
| 1550, 1750 | RTPC-25 w. 338–414, 695–708: kryterium ciągłości operatora skalaryzacji z topologii słabej z gwiazdką i wynik o przestrzeni sprzężonej topologii słabej FA-08; refleksywność daje Pettisa z Dunforda, nie Bochnera. |
| 2593 (blisko progu) | RTPC-27 w. 787–828: zakres domkniętych zbiorów, Baire, cylinder w produkcie, estymata ogonów; argument Orlicza–Pettisa zachowany z jawnym odsyłaczem GT-11/FA-06. |
| 2763, 2780, 2824 | RTPC-27 w. 1013–1172 i 1174–1247+, 963–1011: uogólniono estymaty p_m i półwariacji na dowolną miarę wektorową (2 w rzeczywistym, 4 w zespolonym przypadku); ciągłość z góry przez rozłączne różnice oraz jednostajna bezwzględna ciągłość. Dokładna półwariacja przykładu atomowego z sumy n^{-2}; nie utracono argumentu po wydzieleniu wspólnego twierdzenia. |
| 2936, 2960, 2977 | RTPC-27 w. 1373–1527, 1644–1685+: zbieżność skalarna jednostajna względem zbioru dla ustalonego funkcjonału/wektora, normowa przy zbieżności odpowiednich półnorm, kryterium mierzalnej całkowalnej majoranty; liniowość różnic; przykład e_n, także rozróżnienie dla Gelfanda. |
| 3407, 3424, 3442 | RTPC-27 w. 2608–, 2675–: Bochner→Birkhoff→Pettis→Dunford, zgodność wartości, redukcje przez skalaryzację, odwrotność Birkhoff/Pettis dla silnie mierzalnych lub przy ośrodkowości; komórki z małą oscylacją, wspólny zbiór zerowy. |
| 3786, 3798, 3834 | RTPC-27 w. 3305–3486: nieskończona wariacja przy skończonej półwariacji, półnorma q i iloraz, dobrze określony operator całkowania o normie <=1, jądro q przy nieośrodkowości i ośrodkowości, przeliczalna rodzina normująca. |
| 3926, 3944, 3974 | RTPC-27 w. 3740–3903 oraz 3905–3965+: ciąg Rademachera jest Cauchy'ego; dowód braku granicy silniejszy, już w klasie Dunforda (wspólne przeliczalne zbiory wyjątkowe, rozbieżność sumy 1/k); oba ilorazy niezupełne; hierarchia wraz z przypadkami skalarnym, refleksywnym i ośrodkowym, odrębny Gelfand. |
| 4111 | RTPC-27 w. 4052–4147+: kryteria czterech całek dla dodatnich mas atomowych, z bezwarunkową zbieżnością szeregu dla Pettisa i Birkhoffa; zachowana reprezentacja sumy po dowolnym podzbiorze. |
| 4156, 4168 | RTPC-27 w. 4260–4276, 4278–4406: rozdzielenie wspólnego zbioru wyjątkowego od wyjątków zależnych od skalaryzacji; Fubini Gelfanda dla dwóch kompletnych miar i ich uzupełnionego produktu, równość wartości testowanych przez każdy y, bez zbędnego wspólnego zbioru dla wszystkich y w kroku skalarnym. |
| 4326, 4350 | RTPC-27 w. 4535–4643, 4648–4724: Pettis z reprezentacji po każdym mierzalnym C i D, nie tylko po całym produkcie; przeniesienie do Birkhoffa przy ośrodkowości i całkowalności przekrojów. Dodano wariant jednostronny. |
| 4414, 4442, 4468 | RTPC-27 w. 4727–4883: wspólny zbiór wyjątkowy dla przeliczalnej gęstej rodziny testów, majoranta i mierzalność jej przekrojów, uzupełniony produkt; Gelfand przez ośrodkowość Y, Dunford przez Y=X', Pettis dodatkowo przy refleksywności. Domknięcie zakresu semantycznego, nie ponowny dowód. |
| 4532, 4590 (blisko progu) | RTPC-27 w. 5241–5385+: ten sam przykład Fubiniego w ośrodkowej przestrzeni Hilberta, dyadyczne komórki, masy 2^{-n}, rozbieżność sumy współrzędnych kwadratów. Rozbudowano bezpośrednią skalaryzację wykazującą brak Dunforda. |
| 5600, 5882, 5939 | RTPC-28 w. 2518–, 3057–3107, 3248–koniec: wyższe pochodne pod całką przy lokalnych całkowalnych majorantach, izomorfizm zerowego śladu początkowego i L^p, odróżnienie pochodnej dystrybucyjnej i punktowej słabej, uwaga o lokalnej wypukłości. |

Brak wykrytej utraty wyniku w odczytanych fragmentach. Nie przywracać archiwalnych sformułowań, nie dublować ich w AF, nie usuwać archiwum. Porównanie jest semantycznym rozliczeniem pozostałości z etapu 06 na tle istniejących odbiorów, nie nowym pełnym audytem całego AF-15B.

## 2. Bilanse istniejących odbiorów

Na podstawie aktualnego inwentarza (pole source_blob, nie historyczne blob), audit_registry, global_detail_audit, example_detail_audit i manifestu etapu 08: wszystkie 29/29 aktualnych źródeł zgodne z manifestem; 29/29 reviewed_blob DG-01 verified, 29/29 E3 accepted, CI 29/29 pass, PDF 29/29 pass, każdy reviewed_blob zgodny z source_blob. S nadal unknown 29/29; nie awansować przed dokończeniem uzgodnionych rozszerzeń. Nie zgłaszamy nowych błędów w odebranej matematyce.
- Delta AM2-26: odebrana w RTPC-18/21/22/24/25 (formalny raport 17.12, commit b1718bc), nie otwierać ponownie. 
- Aktualny RTPC-18 w. 1022 ma odsyłacz do AM2-15::ma2:thm:continuous-block-partials; ekstrema związane, metryczna regularność oraz mnożniki przy nierozszczepionej surjekcji są już obecne.
- AF-15B, CAL, AM1-36–43, ME-30/32, archiwalny szkic ekstremów i uzgodniona delta AM2 są rozliczane przez etapy 04–09. Nie sumować etykiet jako liczby różnych twierdzeń.

## 3. Rzeczywiste luki względem decyzji użytkownika z 15.12

Kwerenda aktualnych RTPC-01/17–29, AM2-14–24/26/32, FSG-03/04, AF-06/11/12/13/26 i PDE-01/11/24/25/26/29/32 oraz celowanego indeksu repozytorium i istniejących raportów archiwalnych. Wskazania braku odnoszą się do badanego zakresu, nie do udowodnionej nieobecności każdego równoważnego wyniku w całej bibliotece.

| Temat | Właściciel/stan | Zalecenie |
|---|---|---|
| Pochodna Hadamarda | RTPC-01 Dini/pochodna aproksymatywna, RTPC-17 Gâteaux/Fréchet/Bastiani, AM2-14–16; nie odnaleziono definicji Hadamarda dla perturbowanego kierunku ani relacji. Cauchy–Hadamard, poprawność Hadamarda w PDE i lemat Hadamarda DG nie są tym pojęciem. | **P1: RTPC-17** — definicja kierunkowa (rozróżnić t→0 i t↓0), liniowa różniczkowalność Hadamarda, Fréchet→Hadamard→Gâteaux, jednostajność względem zwartych zbiorów kierunków, w skończonym wymiarze równoważność z Fréchetem przy liniowej pochodnej, reguła łańcuchowa przy odpowiednich hipotezach; wykorzystać istniejące przykłady, nie powielać. |
| Różniczkowanie całki zależnej od parametru w przestrzeni Banacha | RTPC-28 w. 2400–2580: parametr rzeczywisty i wartości wektorowe; AM2-32::ma2:thm:parameter-multivariate, w. 339: parametr w R^m, wartości skalarne, miara Lebesgue'a. Brak znalezionego twierdzenia z parametrem w ogólnym E i wartościami w F, z pochodnymi Frécheta. | **P1: RTPC-28** — wspólny zbiór wyjątkowy, punktowo C^m, całkowalne majoranty norm operatorowych na lokalnych kulach, jawna silna mierzalność pochodnych jako funkcji operatorowych (nie wynika automatycznie z mierzalności poszczególnych ewaluacji w nieskończonym wymiarze); dowód oszacowania reszty i indukcji. Wzmocnienie tylko przy właściwych hipotezach. |
| Operator superpozycji i funkcjonały całkowe | FSG-03::ex:fsg-integral-tangent: przykład kwadratu na C(K); PDE-25 w. 92–105, 207–215: lokalna lipschitzowskość w normie sup i kontrprzykład dla L²→L²; PDE-26 w. 589–605: konkretny funkcjonał energii C¹; AM2-19 w. 1577–: złożenie z **liniowym** zwartym operatorem, nie ogólną superpozycję nieliniową. | **P1/P2: RTPC-18** — krótki samodzielny rachunek Nemyckiego C(K;E)→C(K;F) dla otwartej dziedziny i C^m odwzorowania (ciągłość pochodnych jednostajna w odpowiednim otoczeniu zwartego obrazu konkretnej funkcji); całkowanie jako ograniczony operator i pochodne odpowiedniego funkcjonału. Warianty L^p tylko przy jawnych hipotezach wzrostu i relacjach wykładników; nie powielać całej teorii PDE/FSG. |
| Globalna odwracalność Hadamarda–Lévy'ego | AM2-21::ma2:cor:inverse-global-injective, w. 466–490, zakłada różnowartościowość i dowodzi dyfeomorfizmu na obraz; przykład eksponenty polarnej pokazuje, że lokalność nie wystarcza. RTPC-18 ma lokalne twierdzenie i oszacowania, nie znaleziono kryterium globalnej bijekcji. | **P2: RTPC-18**, jeśli potrzebne w uzgodnionym rozszerzeniu: pełna wersja z jednostajnym ograniczeniem normy odwrotności pochodnej i następnie warunkiem całkowym Hadamarda–Lévy'ego, nie utożsamiać z lokalnym twierdzeniem. Wymaga pełnego dowodu przed aktywacją. |
| Cząstkowe pochodne, stały rząd, metryczna regularność, ekstrema | AM2-15 (jawny odsyłacz RTPC-18), FSG-03::thm:fsg-split-constant-rank i cor:fsg-finite-constant-rank (w. 365–420), nowe RTPC-18 §§5–7. | **Zamknięte właścicielsko.** Nie dublować. Pochodne drugiego rzędu funkcji uwikłanej i punktowa symetria mają właścicieli AM2-22/17. |
| Ogólne KKT, metody wariacyjne, pełne L^p Nemycki | AM2-26 i FSG-04/PDE-26/29, zastosowania specyficzne. | Poza minimalnym bieżącym zakresem; nie kopiować i nie budować kolejnego kursu optymalizacji. |

W zakresie uzgodnionego rozpoznania z 15.12 rekomendujemy małe partie P1, potem decyzję o P2 na podstawie użyteczności; przed tworzeniem nowych przykładów i opcjonalnych rozszerzeń zachować §3 AGENTS. Nie zwiększać zakresu z powodu oczekiwania na CI. Przez P1/P2 w tej tabeli rozumiemy priorytet materiałowy, nie kryteria audytowe R3/S3.

## 4. Następny krok

RTPC-17: przygotować ograniczony blok pochodnej Hadamarda oraz relacji z Fréchetem/Gâteaux; audyt naprawczy, jeden E3/DG-01, jeden S3/R3. Kolejne partie RTPC-28 i RTPC-18; jeden wspólny zakresowy odbiór techniczny i formalizacja po uzgodnionym zakresie. Po ostatnim odbiorze zamknąć S wyłącznie na podstawie istniejących etapów i nowych delt; bez ponawiania 29 rozdziałów. Niniejszy raport nie zmienia źródeł ani rejestrów i nie uruchamia CI.

## Manifest dodatkowych wejść

| Plik | Blob SHA |
|---|---|
| `chapters/pl/functional_analysis/15B-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex` | `3ce034449f7298dd37e0e328a8e2b7a5749bf3d3` |
| `chapters/pl/extended_differentiation_integration/22-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex` | `5ce6320cc7a77d961ce59fbb95db85068c971e4a` |
| `chapters/pl/extended_differentiation_integration/23-birkhoff.tex` | `39db9c77e4311609e37f6a24a9940400621965af` |
| `chapters/pl/extended_differentiation_integration/24-dunford.tex` | `fdea30f2a18d0b41396a99baf4d2eb64b8e92fa2` |
| `chapters/pl/extended_differentiation_integration/25-pettis.tex` | `08414738f52a850b2edf4ca78fed99d9cd5b16d4` |
| `chapters/pl/extended_differentiation_integration/26-gelfand.tex` | `e1ffa1d80de8b2ad35a55ed10821a7b672377bc7` |
| `chapters/pl/extended_differentiation_integration/27-miary-i-porownanie-calek.tex` | `9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77` |
| `chapters/pl/extended_differentiation_integration/28-rozniczkowanie-calek-wektorowych.tex` | `3d30a3f4e98962fb85c78245c078327b4952cc22` |
| `chapters/pl/extended_differentiation_integration/17-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex` | `cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1` |
| `chapters/pl/extended_differentiation_integration/18-pochodne-wyzszych-rzedow-i-lokalne-twierdzenia-analizy-nieliniowej.tex` | `f5d619226eaf83139d5eae9de725d6500c5d79a3` |
| `chapters/pl/extended_differentiation_integration/19-granice-calek-i-pochodnych.tex` | `9c878afbe70cc4627ebc060a180fc1e88970bf43` |
| `chapters/pl/extended_differentiation_integration/20-funkcje-pierwotne.tex` | `a714c6d9618d9ee7cbe2677e0b4502c53abd27f0` |
| `chapters/pl/extended_differentiation_integration/21-calkowanie-funkcji-w-przestrzeniach-lokalnie-wypuklych.tex` | `cf64a482ceadb4563db927eb0dbaedfe10a66cd9` |
| `chapters/pl/extended_differentiation_integration/01-pochodne-uogolnione.tex` | `16e4c983e4f6ecf1f1ce92730d8e907e961d178e` |
| `chapters/pl/extended_differentiation_integration/29-wektorowe-calki-stieltjesa.tex` | `24ac4c70026d351b9fbe660995fd8c0d598567cc` |
| `chapters/pl/function_space_geometry/03-rozmaitosci-banacha-i-przestrzenie-styczne.tex` | `b058df6721ce9f6f6e1c0f9e8fe557e75ab5bd4e` |
| `chapters/pl/function_space_geometry/04-funkcjonaly-wypukle-i-podstawy-rachunku-wariacyjnego.tex` | `1479b6779aee0293eadb357448f4ffc1c4aac7d4` |
| `chapters/pl/mathematical_analysis_ii/14-pochodne-czastkowe-i-kierunkowe.tex` | `13da0e04fb9a148758690b6e3c945d0b5a865e47` |
| `chapters/pl/mathematical_analysis_ii/15-pochodna-frecheta-i-rozniczka-zupelna.tex` | `50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac` |
| `chapters/pl/mathematical_analysis_ii/16-twierdzenia-o-wartosci-sredniej.tex` | `8616b2a5f08b3069255c4002af7d06c8ef7041bf` |
| `chapters/pl/mathematical_analysis_ii/17-pochodne-wyzszych-rzedow.tex` | `3340f8e0ef9d7b7dc83ae4425fbc0eafa6fb34e0` |
| `chapters/pl/mathematical_analysis_ii/18-twierdzenie-taylora.tex` | `2b379ccb347a4134b74dba32e96bb8d3051a77ab` |
| `chapters/pl/mathematical_analysis_ii/19-przestrzenie-funkcji-rozniczkowalnych.tex` | `c016a7c4af92e562c6342eb07da4f1d85dc66d78` |
| `chapters/pl/mathematical_analysis_ii/20-ekstrema-swobodne-i-wypuklosc.tex` | `143531a9e67d455726f1647c4b9876e46f5cc620` |
| `chapters/pl/mathematical_analysis_ii/21-twierdzenie-o-funkcji-odwrotnej.tex` | `38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4` |
| `chapters/pl/mathematical_analysis_ii/22-twierdzenie-o-funkcji-uwiklanej.tex` | `890b2949ba6395aca7c68f1b2f55249ee5c568b5` |
| `chapters/pl/mathematical_analysis_ii/23-twierdzenia-o-rzedzie.tex` | `c82983676cfeec0996a476c4493b09f0a8194516` |
| `chapters/pl/mathematical_analysis_ii/24-funkcje-rzeczywiste-analityczne.tex` | `f3406e33f66a993c3b158ce8ccefc455e6969c13` |
| `chapters/pl/mathematical_analysis_ii/26-ekstrema-zwiazane.tex` | `e792f0da26ad9484ec2c053e6c8bc79c9a08817b` |
| `chapters/pl/mathematical_analysis_ii/32-calki-zalezne-od-parametrow.tex` | `c0920251dda43c7e5eab1a01a9dbfe200ed2c1b7` |
| `chapters/pl/functional_analysis/06-twierdzenie-hahna-banacha-i-ciagly-dual.tex` | `4979dd42f42c84bc97491a79baff40933fc080a5` |
| `chapters/pl/functional_analysis/11-przestrzenie-frecheta-twierdzenia-o-odwzorowaniu-otwartym-i-wykresie-domknietym.tex` | `cb593cb1da27f83de06925d4bd3b02a64386f88d` |
| `chapters/pl/functional_analysis/12-klasyczne-przestrzenie-banacha-i-ich-duale.tex` | `1054d3936c5cb3977bf7075087c242ea97add9e7` |
| `chapters/pl/functional_analysis/13-przestrzenie-hilberta-reprezentacja-riesza-i-formy-poltoraliniowe.tex` | `a929412e3ed8784163d6fd3101c468d518a836a3` |
| `chapters/pl/functional_analysis/26-geometria-przestrzeni-banacha-refleksywnosc-i-zwartosc-slaba.tex` | `0d8b965ae3588ef241754e087e9ef11ff96c09e9` |
| `chapters/pl/partial_differential_equations/01-wprowadzenie-do-pde.tex` | `aeea9d0a8c39cb2a2049d0cd982688dd370fc874` |
| `chapters/pl/partial_differential_equations/11-metody-wariacyjne-i-twierdzenie-laxa-milgrama.tex` | `6b84c84b4871b4d22809960736a74f6113c16a0c` |
| `chapters/pl/partial_differential_equations/24-skalarne-prawa-zachowania.tex` | `b3b0fe3c2efd22079d788eafa891ab103ec50f62` |
| `chapters/pl/partial_differential_equations/25-rownania-polliniowe-i-eksplozja.tex` | `ada8028f8fb426d4153a0081807404c0989e9cb0` |
| `chapters/pl/partial_differential_equations/26-operatory-monotoniczne-i-p-laplasjan.tex` | `ef18aebeb4107cecce40abc46bd4ab2f6119c1ef` |
| `chapters/pl/partial_differential_equations/29-nierownosci-wariacyjne-i-przeszkoda.tex` | `25a3f55751f865a4b697887b501c603db99aacdb` |
| `chapters/pl/partial_differential_equations/32-problemy-odwrotne-i-sterowanie-pde.tex` | `ab1eb44629f66afd9b04b7096a81e7f4d21ec4ed` |
