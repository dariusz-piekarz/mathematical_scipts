# AP-05 — mapa źródeł, odbiorów i konstrukcji, partia 1

AP-owner; kandydat 7c1358c9cc4a2d760ade0fa2369abf1d86aa0059; ITER6 sprawdzony 511843a106fe50f49a5a41fdeac7b478fafdd4bb; AGENTS c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1. Przydział nadal ograniczony do AP-01–04; AP-05 wyłącznie przygotowanie, bez edycji źródeł. Odczyt standardów DG-01, DK-01, E3, CI, terminologii, pilotażu, planów i czterech rejestrów.

## Zgodność jednostek z historycznymi odbiorami

Porównano pełne środowiska wraz z bezpośrednio następującymi dowodami na aktualnych źródłach i blobach historycznie odebranych, nie tylko tytuły. 10 jednostek: 2 identyczne, 8 z różnicami.

| Jednostka | Wynik porównania | Właściciel / dalsza kontrola |
|---|---|---|
| aa:tw:noether-finite-presentation | Teza identyczna, w dowodzie tylko ref zastąpiony atlasref do AP-03 | Kandydat migracji AP-05; sprawdzić aktualną zależność i zachować dowód |
| aa:prz:noether-finite-presentation-z6 | Dopisano znaczenie dokładności i argument, że Z/6Z nie jest wolny rangi 1 | Kandydat AP-05; wcześniejszy rachunek zachować, lokalnie potwierdzić uzupełnienie |
| aa:def:modules-free | Jawny zbiór S i typ standardowego e_s | AA-16, odsyłacz |
| aa:tw:modules-free-universal | Identyczna teza i dowód | AA-16, odsyłacz |
| aa:def:modules-presentation | Jawne S,T, dziedziny, przeciwdziedziny, zero i typy wektorów | AA-16, odsyłacz |
| aa:tw:modules-presentation-exists | Identyczna teza i dowód | AA-16, odsyłacz |
| aa:def:modules-exact | Jawne typy A,B,C oraz odwzorowań i modułów zerowych | AA-16, odsyłacz |
| aa:wn:pid-finite-presentation | Jawne m,n, homomorfizmy i macierz n razy m; dowód identyczny | AA-17, przypadek specjalny z wolnym jądrem i m<=n |
| aa:def:determinantal-ideals | Doprecyzowano indeksy i wybór wierszy/kolumn | AA-17: PID; AP-05 ogólny przypadek wymaga nowego odbioru |
| aa:lem:minor-invariant | Doprecyzowano całkowitość indeksów; dowód identyczny | AA-17: PID; uogólnienie na pierścienie przemienne to nowy wynik |

AA-13: aktualny ca00bd4408ffab1bc6a388b72d408a49b68c25e4, historyczny b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76, M in_progress/E2. AA-16: a814f9d6e56f33f7d7f580702c134fde3919cf07 wobec c0ccd6903a604d28fa98c2e536dae5643c2561ef, M verified/E3 na historycznym blobie. AA-17: 23424638c09ec72769121d685ce96903039d85da wobec b15987f20c458a3c1ac64ba62edd548f10af2563, M in_progress/E0, wcześniejsze 2+1 udokumentowane. Raporty: audits/abstract_algebra/2026-12-05-AA-10-13-skeptical-and-technical-acceptance.md, 2026-12-05-AA-14-17-skeptical-and-technical-acceptance.md, 2026-12-06-AA-16-final-supplement-acceptance.md oraz 2026-12-09-AA-R3-S3-technical-preflight.md (w tym samym katalogu). Nie przypisywać dawnemu CI/PDF aktualnych blobów. Nie powtarzać niezmienionych dowodów. To porównanie jednostek, nie nowy pełny odbiór ani rozliczenie wszystkich zależności.

GKT-18, blob 748027deb833426e2dfd7ee2a52c3a0b0a7a2a66, w.1129–1136: zerowy ideał Fittinga modułu Alexandera generowany przez det(tV-V^T), niezależność od bazy i powierzchni. Ogólny dowód niezależności prezentacji nie występuje w tym fragmencie. M pending/E0; nie nadawać odbioru GKT. W przyszłości odsyłacz do AP-05, bez przenoszenia topologii i bez ingerencji w źródło bez uzgodnienia.

## Projekt minimalnego rdzenia dowodowego AP-05

1. Skończona prezentacja R^s -> R^r -> M -> 0 nad przemiennym pierścieniem z jedynką: przypomnieć AA-16, wykorzystać AA-13 i AP-03. Jawne r,s>=0, macierz r razy s. Zachować przykład Z/6Z bez dodawania nowego przykładu.
2. Ideały D_k(A) generowane przez minory. Przyjąć D_k=R dla k<=0 i D_k=0 dla k>min(r,s); rozwinąć wyznacznik po wierszu, aby uzyskać D_{k+1}⊆D_k. Uogólnić argument Cauchy'ego–Bineta z AA-17 na dowolny pierścień przemienny, z osobną kontrolą hipotez. Dla iloczynu prostokątnych macierzy D_k(AB)⊆D_k(A), D_k(AB)⊆D_k(B); dowód przez rozwinięcie minorów, bez dzielenia.
3. Dla ustalonej surjekcji p:R^r->M i dwóch macierzy A,B o obrazie ker p, każda kolumna A jest kombinacją kolumn B i odwrotnie, zatem A=BC, B=AD dla odpowiednio prostokątnych C,D. Otrzymujemy D_k(A)=D_k(B). Nie wymaga PID ani noetherowskości.
4. Dodanie t generatorów obrazu pC, C macierz r razy t, daje surjekcję p'(x,y)=p(x+Cy) i macierz relacji [[A,-C],[0,I_t]]. Obraz równy jądru: (x,y) w jądrze wtedy i tylko wtedy, gdy x+Cy=Au, czyli (x,y)=(Au-Cy,y). Odwracalna operacja wierszowa sprowadza macierz do diag(A,I_t). Dla każdego całkowitego k zachodzi D_{k+t}(diag(A,I_t))=D_k(A) przy powyższych konwencjach. Dla k<=0 użyć minoru jednostkowego lub konwencji; dla k>0 dolna inkluzja z dołączenia wszystkich t wierszy i kolumn identyczności; górna z rozwinięcia blokowego i D_{k+j}⊆D_k. Jeśli k przewyższa możliwy rozmiar, obie strony zero.
5. Dwie dowolne skończone prezentacje połączyć przez wspólną listę generatorów (najpierw pierwsza, potem druga); relacje wygenerowane jak wyżej. Druga kolejność różni się tylko permutacją baz. Punkty 3–4 dają niezależność D_{r-i}(A) od prezentacji dla i>=0. Zdefiniować Fit_i(M) dopiero po wykazaniu niezależności albo wprowadzić tymczasowy zapis zależny od prezentacji. Sprawdzić M=0, r=0, s=0. Bez twierdzenia, że dowolne dwie macierze prezentacji są równoważne bez stabilizacji.
6. Proponowane własności bezpośrednio przydatne dalszemu AP: łańcuch Fit_i⊆Fit_{i+1}, Fit_i=R dla i>=r; zgodność ze zmianą pierścienia przez prawą dokładność tensora (AA-18, sprawdzić dokładny odsyłacz), lokalne kryterium liczby generatorów przez redukcję modulo maksymalny ideał i Nakayamę AP-04. Dla lokalnego R, Fit_i(M)=R iff dim_{R/m} M/mM<=i, z dowodu rangi macierzy nad ciałem. Zerowy ideał prezentacji kwadratowej generuje wyznacznik, potrzebny GKT-18. Zakres dodatkowych własności (suma prosta, anihilator, nośnik, lokalna wolność) do osobnej decyzji; nie dodano ich ani nowych przykładów.

Projekt dowodu, nie źródło rozdziału ani formalny odbiór. Terminologia do uzgodnienia: zapis D_k i Fit_i/Fitt_i zgodny globalnie, nie zmieniać etykiet AA przed uzgodnieniem właściciela. Plan v2 przewiduje AP-05, AP-06 pozostaje płaskością.

## Integracja AP-01–04

ITER6 511843a1: 11 commitów od ostatniej wspólnej bazy 0488dfc; dwa przyrosty od 6977f9b dotyczą AT-17, AM2-29, planów, raportów i rejestrów, nie plików pięciu regresji z partii poprzedniej. Brak nowych dowodów wykonawczych ich naprawy. Nie uruchomiono CI ani nie zmieniono formalnych statusów. Następnie uzgodnienie właścicieli i zakresu AP-05, przygotowanie nieaktywnego źródła zgodnie z mapą po domknięciu migracji AP-01–04.
