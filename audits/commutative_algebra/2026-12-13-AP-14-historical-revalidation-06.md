# AP-14 — uzgodnienie pokrycia historycznego i lokalna rewalidacja sekcji 1–3, partia 06

AP-owner; gałąź ap-14-inactive-draft-2026-12-13. Odczyt AGENTS.md (763afaeca98643e8f8aed77158cfb218cd010b2c), §5.1. Przypięta migawka odbioru historycznego 2597db61dca70e406802aeb9b8a0b94daad46850. ALG-17 odebrany blob 99497485480622f6a5ba2af3eb9146d916bb6eb6 (2026-12-05-ALG-17-e3-dg01-skeptical-confirmation.md i 2026-12-07-ALG-00-24-material-formal-reconciliation.md, 70 dowodów, 16 przykładów). ALG-18 odebrany blob 974c9e0b9f9134f498789319f0b907cd36e4335d (2026-12-07-ALG-12-14-18-19-formal-acceptance.md, 34 dowody, 13 przykładów). Odczyt obu rzeczywistych historycznych źródeł i porównanie pełnych 16 etykietowanych bloków (z bezpośrednimi proof) z donorami 197bf51d9babaae776fc688360c9be7131b655f4 i 5d156c4eefe8e6a74e3d9a3ed57e175801623ffb. 13/16 identycznych znakowo, 3/16 różnią się wyłącznie odsyłaczem: local-graded-surjection (lokalny ref → AP-09), local-graded-localization (ALG-04 → AP-06), family-extended-rees-fibers (lokalny ref → AP-06). Tezy zależności AP-09 i AP-06 zachowane. 16/16 historycznych jednostek ma podstawę zachowania odbioru. Nie jest to przeniesienie statusów technicznych ani automatyczny DK-01.

## Lokalny odczyt naprawionych historycznych jednostek sekcji 1–3

Stary blob AP-14 eb6a93a9b750b83d5206c1294c29dacff0b56c4e. W odczycie wykryto: niewskazaną konwencję J(0) (AP-04 definiuje J tylko dla niezerowego pierścienia); definicję topologii adycznej umieszczoną dopiero w dowodzie wniosku; nieprecyzyjny opis addytywności mnożenia i stopnia zero I w ilorazach Reesa; zdanie o liczbach dualnych wymagało doprecyzowania zmiennej formalnej. Poprawiono te miejsca w b4778bb213762ff975ccef2748a82be5207fc1b7, blob 8cd0d8359d7af5abfa8d8a4205bf11b3764311ad. Odczyt poprawionych fragmentów: konwencja J(0)=0 jest zgodna z pustym przecięciem ideałów w pierścieniu zerowym, przypadek M=0 wyodrębniony przed użyciem Nakayamy; definicja topologii i jej aksjomaty poprzedzają wniosek, bez założenia Hausdorffa; addytywność w obu argumentach odpowiada działaniom na ilorazach; I jest podzbiorem składowej A stopnia zero przed przejściem do ilorazu; typ epsilon i jego klasy jawny.

| Jednostka historyczna | R3 | S3 | Lokalna rewalidacja |
|---|---|---|---|
| ga:def:local-associated-graded (część pierścieniowa) | PASS | PASS | Iloczyn reprezentantów ma stopień r+s, różnica w I^(r+s+1); jedynka i A/I, I=0 oraz I=A. Nową część modułową rozliczać osobno w 2+1. |
| ga:thm:local-graded-surjection | PASS | PASS | AP-09 dostarcza generowania ideału, własność uniwersalna i gradacja, przypadek e=0 oraz składowe 0 i 1 zgodne. |
| ga:lem:local-graded-localization | PASS | PASS | Lokalizacja dokładna, iloraz anihilowany przez n; odwrotność mnożenia przez klasę mianownika, zgodność z mnożeniem. |
| ga:ex:local-node-and-dual-numbers | PASS | PASS | Jawne ciało, maksymalność, noetherowskość i regularność z AP-09, gradacja standardowa, identyfikacja ilorazów, gr dla liczb dualnych. Zachowano obliczenia bez powtarzania. |
| ga:def:local-rees | PASS | PASS | A-podalgebra, M[t] i działanie na skończonych sumach, t należy iff I=A, przypadki brzegowe. |
| ga:lem:local-rees-finite | PASS | PASS | Skończone generatory, homomorfizm wielomianowy, noetherowskość, izomorfizmy składowych z jądrami i zgodnością działania. |
| ga:thm:local-artin-rees | PASS | PASS | Generatory jednorodne, przypadek L=0, c=max d_j, porównanie składowych i oba zawierania. |
| ga:cor:local-adic-submodule | PASS | PASS | Topologia adyczna zdefiniowana przed użyciem; dwa warunki współkońcowości wynikają z t=r i s=r+c; nie wymaga rozdzieloności. |
| ga:ex:local-artin-rees-shift | PASS | PASS | A lokalna dziedzina, indeksy i typy jawne; historyczne rachunki oraz minimalność c zachowane. |
| ga:thm:local-krull-intersection | PASS | PASS | J(0)=0 jawnie, zero ring oddzielony; N fg, N=IN, Nakayama na niezerowym A. |
| ga:cor:local-finite-order | PASS | PASS | Rząd i forma początkowa określone przed zastosowaniem, właściwy odcinek początkowy N_0, nierówność i przypadek ab=0. |
| ga:cor:local-graded-domain | PASS | PASS | Niezerowość form i skończony rząd iloczynu, jawne kwantyfikatory. |
| ga:ex:local-krull-jacobson | PASS | PASS | M=A cykliczny, dwa ideały maksymalne o przecięciu zero, historyczne potęgi I zachowane. |

13/16 jednostek historycznych rozliczonych lokalnie w sekcjach 1–3 (w tym 8 dowodów, 3 przykłady; część nowa przy gr_I M nie jest odebrana). Nie powtarzano historycznego 2+1/1+1 ani obliczeń. Sekcja 4 pozostaje do jednorazowego odczytu trzech historycznych jednostek; źródło sekcji nie zmieniło się względem audytu naprawczego. Nowa definicja filtracji i konstrukcja gr_I M wymagają odrębnego 2+1. Nie nadawano formalnych statusów ani nie uruchamiano CI/PDF. Statycznie 4/4 lokalne ref, 15/15 atlasref, 18 etykiet i środowiska poprawne. Bloby zależności:
- AP-03: fab27aff85f00ad8f51f064afce1b47192234ec9
- AP-04: 2b155a23e66525c6cdf9781efb5522801e7d97f2
- AP-06: c3a50bae96c11f80748e707f8355b1b5c55ea2ce
- AP-09: a847a44ab9910c24b241e67ec9a9db5634cd5c11
- AP-13: 6f94b4be566c2eaeb61267d2771c7e36b4518936

Następnie: AP-14 — sekcja 4, lokalna rewalidacja rozszerzonej Reesa (3 jednostki, 2 dowody), potem stabilizacja nowej teorii. Bez ponawiania sekcji 1–3 i AP-13.
