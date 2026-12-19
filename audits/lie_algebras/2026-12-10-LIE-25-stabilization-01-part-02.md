# LIE-25 — pierwsza stabilizacja, część 2 (10.12.2026)

Właściciel LIE-owner. Szkic `drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex`, commit źródła 7ff43b91d81f6ede64468016d23b2332a1672565, blob ea3399199936356d087948cc7cd398e89395a12d. Odrębny odczyt po rundzie naprawczej: grupa 3, wiersze 985–1676 (692 wiersze), 6 dowodów, wszystkie definicje i tekst ciągły. Porównanie treści tego zakresu z commit 9888aa4607dff80914f79ddee178cc703b12c486, blob 5e8f4c666ea9ec159e71097196771a34ef439fca: identyczna. Nie zaliczono automatycznie raportu naprawczego.

| Jednostka / zakres | R3 | S3 |
|---|---|---|
| 985–1000, kontekst | PASS — zanurzenie realizacji już dowiedzione, suma ideałów wymaga dowodu | PASS — A, h, Q i algebra wstępna jawnie odziedziczone |
| 1001–1099, lie:lem:kac-moody-ideals-graded | PASS — skończony nośnik, rozdzielenie wag wielomianem po parametrze, interpolacja Lagrange'a zachowuje ideał; zero i pojedyncza waga uwzględnione | PASS — B, baza h, parametr t, D, p_beta(D), współczynniki i reguły działania określone |
| 1100–1164, lie:thm:kac-moody-largest-ideal | PASS — rodzina niepusta, suma skończonych składników jest ideałem; rzut P_0 znika na każdym składniku, więc przecięcie z h jest zerowe; największość, jednorodność i transport przez omega | PASS — F, m, x_s, b_s, P_0 i zakres przecięć jawne |
| 1165–1181, lie:def:kac-moody-algebra | PASS — iloraz istniejącego ideału, bez symetryzowalności | PASS — ciało, pi, dziedzina, przeciwdziedzina i wzór |
| 1182–1326, lie:thm:kac-moody-quotient-structure | PASS — injektywność, gradacja ilorazowa, rozłączność nośników rozkładu, skończoność wymiarów, niezerowość obrazów e_i,f_i z nawiasu h_i; inwolucja dobrze określona; przeciwobraz ideału i faktoryzacja theta z pełną kontrolą ograniczenia | PASS — rozróżnienie kopii h, jawne obrazy, stopnie, typ izomorfizmu i dziedzina theta |
| 1327–1335, konwencja generatorów | PASS — brak utożsamiania argumentów pi z elementami ilorazu poza wskazanymi zapisami | PASS — zakres do końca sekcji |
| 1336–1439, lie:lem:kac-moody-serre-commutators | PASS — indukcja dla k=i daje -(m+1)(a_ij+m), dla k poza i,j wszystkie nawiasy zerowe, dla k=j i m=1 konieczna i użyta symetria zer GCM, dla m>=2 alternowanie; omega daje drugi znak | PASS — i,j,k,m,m_ij, operatory na algebrze wstępnej i stopnie określone |
| 1440–1557, lie:thm:kac-moody-serre-relations | PASS — U opisuje ideał dodatni przez iterowane nawiasy, normalizator jest podalgebrą; przypadek n=1; stabilność względem h przez wagi, względem f przez Jacobiego i indukcję, względem e z konstrukcji; przecięcie z h zerowe, przejście przez pi | PASS — U, j^+, długości iteracji, indeksy i struktury macierzyste określone |
| 1558–1576, lie:def:kac-moody-serre-quotient | PASS — ideał generowany i algebra ilorazowa | PASS — q_S, dziedzina, przeciwdziedzina i reguła |
| 1577–1610, własność uniwersalna | PASS — j zawiera się w jądrze homomorfizmu do dowolnej a spełniającej relacje; faktoryzacja, jednoznaczność i odwrotna implikacja | PASS — a, H, E_i, F_i, psi oraz obrazy generatorów określone |
| 1611–1659, lie:cor:kac-moody-serre-surjection | PASS — inkluzja j w r, dobrze określona surjekcja, reprezentant jednorodny, jądro r/j i kryterium izomorfizmu | PASS — obie algebry ilorazowe, gradacje, jądro jako konkretny ideał |
| 1660–1676, uwaga końcowa | PASS — konieczność relacji odróżniona od prezentacji; twierdzenie Gabbera–Kaca nie jest przesłanką; skończony typ odroczony do właściwego porównania | PASS — zakres symetryzowalności i odsyłacz do skończonego typu |

Wynik: czysty odczyt grupy 3, 12 jednostek i fragmentów, 6 dowodów, brak nowych koniecznych poprawek R3/S3 lub DG-01 w tym zakresie. Bez zmiany źródła, przykładów i zakresu materiału.

## Zależności i kontrola

Odczytano aktualny AGENTS.md, standardy, plan, inwentaryzację i rejestry M/E/kanoniczny. Pięć kontrolowanych zależności zgodnych z poprzednim raportem:
- LIE-01 00d7ba943406312085218c36b25ec1664bbd7e42
- LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c — operator dołączony, algebra ilorazowa.
- LIE-06 503dadfefe755b62e34237a834c4329ce44ce1f1
- LIE-07 43dbbf00fe7400f236690ebd5f09f913117a61dd — metoda rachunku komutatorów, nie zastosowanie twierdzenia o module skończonego typu do ogólnej GCM.
- LIE-24 3734c30e487ae00a694d1b50faf1248debc34ab4 — jednorodny ideał i gradacja ilorazu (szkic).

16/16 różnych celów ref grupy oraz 61/61 całego rozdziału w sześciu kontrolowanych plikach. 45/45 unikatowych etykiet lokalnych, stos środowisk LaTeX bez błędu. Kontrole wykonane na treści pobranej przez GitHub, nie są produkcyjnym resolverem ani kompilacją. Brak wykonawczego checkoutu; ręczny wariant pilotażu, P2 otwarte. Pełny resolver i skan archiwów otwarte, bez CI/PDF, aktywacji, zmian rejestrów i formalnych E3/DG-01/DK-01.

Pierwsza stabilizacja 3/5 grup, 15/30 dowodów, 1676/3468 wierszy. Pełne czyste rundy 0/2. Następnie pierwsza stabilizacja grupy 4 — przestrzenie korzeniowe, centrum, grupa Weyla i automorfizmy odbić; potem grupa 5 i kontrola styków. Pokrycie planu materiałowego 25/27, odbiór matematyczny 24/27. Integracja LIE-18–24 odrębnie.
