# AZ1-46 — rozpoznanie materiałowe i przygotowanie, partia 1 (21.12.2026)

Baza `2b27aff13801c5737b9b28a6705e92f7af2ce15d`, rodzic `4bd7adb2f5b11b41d978c04bd88fe3f0f7c73640`. Przydział właściciela AZ I wyłącznie do `drafts/pl/complex_analysis_i/46-zaawansowana-teoria-h-infinity.tex`, lokalnego planu i raportów AZ1-46. Brak aktywnego rozdziału AZ1-46 i wcześniejszego szkicu w aktualnym drzewie; 49/50 rozdziałów aktywnych. Zakres zgodny z decyzją o 50 rozdziałach. W delcie od bazy dwa niezwiązane commity HA-23 DK-01 i DG4-15 odbiór techniczny; zachowano wszystkie ich zmiany, nie modyfikowano rejestrów. Żadne źródło AZ I ani bezpośrednio wykorzystywane źródło ME-12 niezmienione. Statusy M/E w poniższej tabeli z przypiętej bazy; ponowny kompletny odczyt dwóch dużych rejestrów na rodzicu nie zakończył się, więc bez awansu i bez deklaracji tożsamości całych wpisów na rodzicu.

## Rozpoznanie

- Aktualne drzewo, katalog i plany, nazwy plików aktywnych i archiwalnych; odczytano m.in. AZ1-42–45, AZ1-20/21/26/27, OP-21/25/27 i kandydatów archiwalnych OP-21/25/27, HA-03/09/20/21. Indeksowane wyszukiwanie tekstowe Carleson/koronie/corona: HA-05 dotyczy twierdzenia Carlesona–Hunta o szeregach Fouriera; nie jest właścicielem miar Carlesona na dysku. W archiwalnych kandydatach OP nie znaleziono odrębnego dowodu miar Carlesona, nieskończonego kryterium interpolacji ani korony. Nie traktować indeksowanego wyszukiwania jako dowodu kompletnego przeszukania każdej historycznej gałęzi.
- AZ1-42: definicja H^p oraz funkcja maksymalna i nierówność Fatou/Hardy'ego–Littlewooda dla każdego p>0, wraz z granicami niestycznymi. AZ1-43: warunek i iloczyny Blaschkego, faktoryzacja wewnętrzna/zewnętrzna; AZ1-44: jądro Szegő, AZ1-45: skończona interpolacja i minimalna norma H-infinity. OP-21/25/27 pozostają właścicielami metod operatorowych/ogólnych jąder i wielowymiarowego warunku Aglera. Nie powtarzać tych dowodów; nowe kryteria dyskowe należą do AZ1-46.

## Przygotowana partia

Szkic `a0e8932731d425518c40b297a62c97e6c0005a91`, SHA256 `5968904feb49483440788f864ef1d9da4ced124e5b49596cd30cbe44e0a7abbf`, 276 wierszy, 11058 bajtów. Wprowadzenie i §1: jedna definicja, jedno twierdzenie z pełnym dowodem oraz tekst objaśniający.
- Okna Carlesona z unormowaną długością łuku, przypadek całego okręgu i masa w zerze, nieujemna miara borelowska, stała C_mu.
- Równoważność geometrycznego warunku, nierówności H^p → L^p(mu) dla wszystkich lub jednego p>0 oraz warunku testowego Q_mu. Dowód dostateczności przez otwarte łuki przypisane zbiorowi nadpoziomowemu, rozkład składowych, funkcję maksymalną niestyczną oraz Tonellego. Konieczność przez holomorficzne potęgi jądra o jednostkowej normie H^p; dolne oszacowanie na każdym oknie, również całej tarczy. Zachowano przypadki p<1 i miary zerowej, odróżniono ograniczoność naturalnego odwzorowania od różnowartościowości i p=infinity.
- Nie dodano nieuzgodnionych opcjonalnych wyników ani nowych samodzielnych przykładów. Rachunki w dowodzie podlegają dalszemu E3/DG-01.

## Właściciele i zależności

Bezpośrednie odsyłacze partii:

| ID | Źródło | Blob | M/E w bazie |
|---|---|---|---|
| AZ1-42 | `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex` | `4211c95875af495a0bc03592668b238388a3c468` | verified/E3 |
| AZ1-44 | `chapters/pl/complex_analysis_i/44-przestrzenie-bergmana-i-jadra.tex` | `5e64d88f902c9bd5b13d2cebc3d66b8cf47e1865` | verified/E3 |
| ME-12 | `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex` | `f19810777ce1c0780a1ccb53636b76199a9ffa0f` | pending/E0 |

ME-12 pending/E0: aktualny tekst Tonellego odczytany (miary sigma-skończone, nieujemna mierzalna funkcja, dopuszczona wartość nieskończona), użycie dla skończonych miar i miary Lebesgue'a w pełni zgodne z hipotezami. Nie awansowano właściciela.

Rozpoznani dalsi właściciele, nie są jeszcze odsyłaczami §1:

| ID | Źródło | Blob | M/E w bazie |
|---|---|---|---|
| AZ1-43 | `chapters/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex` | `53b676f0db93df56b9e1a286131d7201f0709a43` | verified/E3 |
| AZ1-45 | `chapters/pl/complex_analysis_i/45-interpolacja-holomorficzna.tex` | `d54d87f30457db5167f630e0f0b9bee11414b60a` | verified/E3 |
| AZ1-26 | `chapters/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex` | `39f3eac7553a2c262bbd8e58e89503203e320c42` | verified/E3 |
| AZ1-27 | `chapters/pl/complex_analysis_i/27-rodziny-normalne.tex` | `36f80c73dc9607692892084528bd825f78ac022e` | verified/E3 |
| AZ1-20 | `chapters/pl/complex_analysis_i/20-problem-dirichleta-na-dysku-i-polplaszczyznie.tex` | `1393eb8b87ef2386463e5034baa3a3abf2ec9288` | verified/E3 |
| AZ1-21 | `chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex` | `7def7627e7a79fdd258e4a1ad5fe892fb37046a1` | verified/E3 |
| OP-21 | `chapters/pl/operator_theory/21-rachunek-h-infinity-i-interpolacja-nevanlinny-picka.tex` | `914b21362f0cc1b3822691baf806bf04dae1104e` | in_progress/E3 |
| OP-25 | `chapters/pl/operator_theory/25-przestrzenie-hilberta-z-jadrem-reprodukujacym.tex` | `26aac2c4549fe31d13f05c34edeacf6ce1b0498b` | in_progress/E3 |
| OP-27 | `chapters/pl/operator_theory/27-klasa-schura-aglera-i-interpolacja-na-polidysku.tex` | `65e93a6044b9e9cc12d3bd745c14f79d609b7f0f` | in_progress/E3 |

## Dalsza kolejność

2. Interpolacja na ciągach: lokalna skończoność, mapowanie do l-infinity, kryterium skończonych macierzy Picka i Montel. Charakteryzacja ciągów interpolacyjnych przez jednostajną separację iloczynową i związek z warunkiem miary Carlesona oraz macierzami Grama znormalizowanych jąder Szegő. Rozdzielić separację parami od iloczynowej; jawnie uzasadnić każdą implikację, również przejście od skończonych podzbiorów do całego ciągu i odpowiednie stałe. Zachować właścicieli AZ1-26/27/43–45.
3. Twierdzenie o koronie: zagadnienie Bézouta dla skończonego układu ograniczonych funkcji holomorficznych, dolne ograniczenie sumy modułów/kwadratów, konieczność oraz pełny dowód dostateczności. Przygotować pomocnicze oszacowania Carlesona dla pochodnych, rozliczyć równanie d z kreską i uzyskanie ograniczonych rozwiązań (w szczególności nie wystarcza formalne rozwiązanie Cauchy'ego–Pompeiu ani samo oszacowanie H²); skorzystać z AZ1-12, 42–43, §1. Wybrać i uzasadnić argument dualności/Green i granicę radialnych dylatacji; jest to plan dowodu, nie gotowe twierdzenie. Nie oznaczać PASS z powodu sformułowania tezy.
4. Dopiero po przygotowaniu całego uzgodnionego rozdziału jeden naprawczy, wspólny E3/DG-01, wspólny R3/S3, aktywacja, zakresowy CI/PDF i odbiór.

## Kontrola statyczna partii 1

50/50 lokalnych źródeł (49 aktywnych AZ I i rzeczywisty zewnętrzny ME-12) oraz parser i resolver zgodne z bazą. 4 unikatowe etykiety, brak kolizji z AZ I, 5/5 kwalifikowanych do 5 celów, brak lokalnych odsyłaczy, środowiska zbilansowane, skaner kontekstowy bezpośrednio na szkicu 0 kandydatów, self-test PASS. Użyto terminologii „niestyczna”. Brak pełnego checkoutu, bez formalizacji, pełnego resolvera i CI/PDF. Nie uruchomiono audytu naprawczego przed ukończeniem przygotowania.

**AZ1-46 — Następnie:** przygotowanie §2 — interpolacja nieskończona, macierze Picka, kryterium separacji i miara dyskretna; następnie §3 — korona.
