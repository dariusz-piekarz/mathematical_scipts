# LIE-25 — audyt naprawczy, część 2 (10.12.2026)

Właściciel LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`. Wejście: commit 1c1e88843f4712bfdd925b9054d44d1adf2ca157, blob a64089e3c788523c644754b0572beab9d2ede43c. Wyjście: commit 9888aa4607dff80914f79ddee178cc703b12c486, blob 5e8f4c666ea9ec159e71097196771a34ef439fca. Odczyt aktualnego AGENTS.md, standardów, planu i rejestrów; zgodność 5 kontrolowanych zależności potwierdzona. Pilotaż: odczyt ręczny, bez wykonawczego checkoutu i bez deklaracji wykonania P2.

## Pokrycie i rozliczenie R3/S3

Odrębny odczyt grupy 3, 6 dowodów, tekst ciągły i definicje; na wyjściu wiersze 985–1676. Poniżej PASS oznacza lokalny wynik odczytu naprawczego, nie stabilizację ani formalną DK-01.

| Jednostka | R3 | S3 |
|---|---|---|
| Wstęp do konstrukcji ilorazu | PASS — realizacja już zanurzona, potrzeba wykazania własności sumy ideałów | PASS — A, h, Q i algebra wstępna jawnie ustalone |
| lie:lem:kac-moody-ideals-graded | PASS — skończony nośnik, niezerowe różnice funkcjonałów, wybór rozdzielającego h, projekcja wielomianowa; przypadek zerowego elementu i pojedynczej wagi | naprawiono S3 — jawna definicja p_beta(D) jako endomorfizmu, niezależność od dopisywania zerowych współczynników |
| lie:thm:kac-moody-largest-ideal | PASS — niepustość rodziny ideałów, skończone sumy, zerowa składowa stopnia zero, największość, transport przez omega | naprawiono S3 — zakres m i indeksów składników skończonej sumy |
| lie:def:kac-moody-algebra | PASS — istniejący ideał umożliwia iloraz, bez symetryzowalności | naprawiono S3 — reguła działania pi i odsyłacz do konstrukcji ilorazu |
| lie:thm:kac-moody-quotient-structure | PASS — jednorodność, gradacja ilorazowa, injektywność na h, skończone składowe, niezerowość obrazów e_i,f_i, inwolucja, przeciwobraz ideału, własność uniwersalna; dopisano jawne uzasadnienie injektywności i surjektywności ograniczenia theta | naprawiono S3 — dziedzina ograniczenia pi, rozróżnienie h i pi(h), status podalgebr n^±, jawny izomorfizm ograniczenia theta |
| Konwencja generatorów przed dowodem Serre'a | PASS — rozróżnienie obu algebr utrzymane | naprawiono S3 — konwencja obowiązuje do końca sekcji i obejmuje również h |
| lie:lem:kac-moody-serre-commutators | PASS — współczynnik -m(a_ij+m-1), przypadki k=i, k=j i k różne; m_ij=1 wykorzystuje symetrię zer; omega przenosi wynik na znak ujemny | naprawiono S3 — dziedziny operatorów dołączonych i zakres i,j w dowodzie |
| lie:thm:kac-moody-serre-relations | PASS — opis ideału dodatniego przez iterowane nawiasy, przypadek n=1, stabilność względem e,h,f, tożsamość Jacobiego, zerowe przecięcie z h i przejście do ilorazu | PASS — U, j^+, indeksy i długości złożeń określone |
| lie:def:kac-moody-serre-quotient | PASS — istniejący ideał relacji i iloraz | naprawiono S3 — kanoniczny homomorfizm q_S z dziedziną, przeciwdziedziną i wzorem |
| Własność uniwersalna po definicji ilorazu Serre'a | PASS — faktoryzacja przez jądro, jednoznaczność i zachowanie relacji | naprawiono S3 — dane H,E_i,F_i i operator ad w algebrze docelowej, jawne wartości psi na obrazach wszystkich generatorów |
| lie:cor:kac-moody-serre-surjection | PASS — j zawiera się w r, dobrze określona surjekcja, gradacja, jądro i kryterium izomorfizmu | naprawiono S3 — r/j jako konkretny ideał ilorazu |
| Uwaga końcowa | PASS — nie utożsamia konieczności relacji z wystarczalnością, bez użycia niedowiedzionego twierdzenia Gabbera–Kaca | PASS — jawnie ograniczono zakres twierdzenia i odrębnie wskazano przypadek skończony |

14 lokalnych zmian tekstu S3 (w tym doprecyzowanie tezy i uzasadnienia ograniczenia theta). Nie wykryto błędnej tezy ani błędu matematycznego w istniejących argumentach. Nie dodano przykładów ani nowych twierdzeń. Grupy 1–2 oraz 4–5 zachowane bajtowo. Nie zalicza się tego odczytu jako czystej stabilizacji. Skumulowane pokrycie naprawcze: 3/5 grup, 15/30 dowodów, wiersze 1–1676; skumulowane zmiany S3: 21.

Etykiety pokryte w tej partii: 986: \label{lie:sec:kac-moody-quotient}; 1002: \label{lie:lem:kac-moody-ideals-graded}; 1102: \label{lie:thm:kac-moody-largest-ideal}; 1167: \label{lie:def:kac-moody-algebra}; 1184: \label{lie:thm:kac-moody-quotient-structure}; 1337: \label{lie:lem:kac-moody-serre-commutators}; 1442: \label{lie:thm:kac-moody-serre-relations}; 1560: \label{lie:def:kac-moody-serre-quotient}; 1612: \label{lie:cor:kac-moody-serre-surjection}.

## Kontrole i ograniczenia

- LIE-01 00d7ba943406312085218c36b25ec1664bbd7e42
- LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- LIE-06 503dadfefe755b62e34237a834c4329ce44ce1f1
- LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd
- LIE-24 3734c30e487ae00a694d1b50faf1248debc34ab4 (szkic)

3247 wierszy, 30 dowodów, 45 etykiet, 60/60 różnych celów ref potwierdzonych w kontrolowanych źródłach, stos środowisk i lokalna unikatowość etykiet PASS. Nie wykonano pełnego resolvera, skanu archiwów, CLI pilotażu, CI ani PDF. Brak zmian rejestrów produkcyjnych i manifestów, bez aktywacji i formalnych statusów.

Następnie audyt naprawczy grupy 4 — przestrzenie korzeniowe, centrum, grupa Weyla i automorfizmy odbić; następnie grupa 5 i po pełnym odczycie dwie czyste stabilizacje i sceptyczny odbiór. Pokrycie planu materiałowego 25/27, odebranego matematycznie 24/27.
