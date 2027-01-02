# LIE-25 — audyt naprawczy, część 3 (10.12.2026)

Właściciel LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`. Wejście: commit 9888aa4607dff80914f79ddee178cc703b12c486, blob 5e8f4c666ea9ec159e71097196771a34ef439fca. Wyjście: commit cdc18afa816e0265048bacf84131c511290a7494, blob f5589b63835a269dea8b9bd0a8230c9f08805eb4. Odczyt aktualnego AGENTS.md, standardów, planu i rejestrów; zgodność 5 kontrolowanych zależności potwierdzona. Pilotaż: odczyt ręczny, bez wykonawczego checkoutu i bez deklaracji wykonania P2.

## Pokrycie i rozliczenie R3/S3

Odrębny odczyt grupy 4, 9 dowodów, definicje i tekst ciągły; na wyjściu wiersze 1677–2393. Poniżej PASS oznacza lokalny wynik odczytu naprawczego, nie stabilizację ani formalną DK-01.

| Jednostka | R3 | S3 |
|---|---|---|
| Kontekst i identyfikacja realizacji | PASS po naprawie — przeniesienie funkcjonałów przez izomorfizm ograniczenia pi | naprawiono S3 — rozdzielono generatory i kopie realizacji w obu algebrach |
| lie:def:kac-moody-root-space | PASS — warunek liniowy, przecięcie jąder, wyłączenie wagi zero ze zbioru korzeni | naprawiono S3 — jawnie określono Delta i uzasadniono podprzestrzeń |
| lie:thm:kac-moody-root-decomposition | naprawiono zapis rachunku w pierwszej inkluzji: nawias w algebrze wstępnej wymaga przeciwobrazu h; nie zmienia tezy ani argumentu; pozostałe kroki PASS — niezależność składowych, symetria, niezerowe generatory, skończone wymiary | naprawiono S3 — jawny wybór beta i przeciwobrazu h, oznaczenia generatorów, uzasadnienie ujemnej składowej |
| Korzenie dodatnie i ujemne | PASS — rozłączność, symetria znaku, brak założenia skończoności | PASS — korzenie proste i odróżnienie od euklidesowego układu korzeni |
| lie:thm:kac-moody-center | PASS — centralizowanie h wymusza stopień zero, generatory, niezależność funkcjonałów, rząd A^T i równość wymiarów jąder | naprawiono S3 — wymiar zespolony, typ U, kwantyfikatory i kolumny p |
| lie:def:kac-moody-weyl-group | PASS po uzupełnieniu — przed definicją grupy wykazano odwracalność s_i | naprawiono S3 — zakresy argumentów i działanie grupowe |
| lie:prop:kac-moody-simple-reflections | PASS — obie inwolucje, zgodność działania, zachowanie kraty z całkowitości wpisów | naprawiono S3 — jawny rachunek t_i^2, funkcjonał ewaluacji, baza grupy addytywnej |
| Uwaga o zakresie działania Weyla | PASS — nie założono skończoności ani dodatniej formy | PASS — działanie na całej przestrzeni funkcjonałów |
| lie:lem:kac-moody-locally-nilpotent | PASS — indukcja wzoru Leibniza, kryterium zanikania nawiasu i podalgebra wektorów lokalnie nilpotentnych | naprawiono S3 — określono potęgi D, w tym D^0 |
| lie:prop:kac-moody-local-exponential | PASS — suma skończona na każdym wektorze, liniowość, zgodność z nawiasem, odwrotność z dwumianu Newtona; bez topologii | naprawiono S3 — wybór p,q i x,y, grupowanie według potęg D, bez sugerowania liniowej niezależności D^m x |
| lie:thm:kac-moody-simple-ad-nilpotent | PASS — wszystkie generatory obu znaków oraz h, relacje Serre'a, sprzężenie przez inwolucję | naprawiono S3 — dziedziny operatorów dołączonych, zakres j |
| lie:thm:kac-moody-weyl-automorphisms | PASS — lokalna nilpotentność pozwala na eksponenty, rachunek na h_i i jądrze alfa_i, działanie na całej realizacji, obie inkluzje przestrzeni wag | naprawiono S3 — konwencja exp, status automorfizmu jako wniosek, dziedziny D,F, zakres lambda |
| lie:cor:kac-moody-weyl-invariance | PASS — izomorfizm przestrzeni wag dla każdego generatora i iteracja po słowie | PASS — nie utożsamia reprezentantów w Aut(g) dla różnych słów |
| lie:def:kac-moody-real-imaginary-roots | PASS — orbity korzeni prostych zawierają się w Delta | PASS — rozłączny podział zbioru korzeni |
| lie:cor:kac-moody-real-root-multiplicity | PASS — transport krotności, inwolucja znaku i zachowanie dopełnienia | naprawiono S3 — jawnie określone bijekcje na Delta |
| Uwaga końcowa | PASS — nie przeniesiono krotności rzeczywistych na urojone | PASS |

25 lokalnych zmian tekstu, obejmujących S3 i uzasadnienia dobrego określenia; skorygowano w szczególności niepoprawnie typowany nawias w dowodzie rozkładu korzeniowego (przeciwobraz realizacji w algebrze wstępnej). Nie stwierdzono fałszywej tezy ani błędu w zasadniczym argumencie. Nie dodano przykładów ani nowych twierdzeń. Grupy 1–3 i 5 zachowane bajtowo. Nie zalicza się tego odczytu jako czystej stabilizacji. Skumulowane pokrycie naprawcze: 4/5 grup, 24/30 dowodów, wiersze 1–2393; skumulowane lokalne zmiany: 46.

Etykiety pokryte w tej partii: 1678: \label{lie:sec:kac-moody-roots-weyl}; 1711: \label{lie:def:kac-moody-root-space}; 1742: \label{lie:thm:kac-moody-root-decomposition}; 1853: \label{lie:thm:kac-moody-center}; 1930: \label{lie:def:kac-moody-weyl-group}; 1959: \label{lie:prop:kac-moody-simple-reflections}; 2023: \label{lie:lem:kac-moody-locally-nilpotent}; 2078: \label{lie:prop:kac-moody-local-exponential}; 2151: \label{lie:thm:kac-moody-simple-ad-nilpotent}; 2200: \label{lie:thm:kac-moody-weyl-automorphisms}; 2311: \label{lie:cor:kac-moody-weyl-invariance}; 2337: \label{lie:def:kac-moody-real-imaginary-roots}; 2351: \label{lie:cor:kac-moody-real-root-multiplicity}.

## Kontrole i ograniczenia

- LIE-01 00d7ba943406312085218c36b25ec1664bbd7e42
- LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- LIE-06 503dadfefe755b62e34237a834c4329ce44ce1f1
- LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd
- LIE-24 3734c30e487ae00a694d1b50faf1248debc34ab4 (szkic)

3312 wierszy, 30 dowodów, 45 etykiet, 60/60 różnych celów ref potwierdzonych w kontrolowanych źródłach, stos środowisk i lokalna unikatowość etykiet PASS. Nie wykonano pełnego resolvera, skanu archiwów, CLI pilotażu, CI ani PDF. Brak zmian rejestrów produkcyjnych i manifestów, bez aktywacji i formalnych statusów.

Następnie audyt naprawczy grupy 5 — typ skończony, afiniczny, nieokreślony, forma niezmiennicza, kryterium skończonego wymiaru i jądro macierzy afinicznej; potem dwie czyste stabilizacje i sceptyczny odbiór. Pokrycie planu materiałowego 25/27, odebranego matematycznie 24/27.
