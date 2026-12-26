# AM1 — kontrola przekrojowa konstrukcji funkcji elementarnych (04.12.2026)

Migawka źródeł: 22f7d7eeb0f0a50dc67ecdce29a3da0c5643fdc5. Odczytano wszystkie 36 aktywnych rozdziałów, plik książki oraz lokalny plan docs/pl/plan_analizy_matematycznej_i.md (148d47b53ea00a85457fe3415f00146b4730c022). Jest to kontrola pokrycia i zależności, nie ponowny pełny audyt wszystkich dowodów.

## Pokrycie
AM1-01: potęgi naturalne i całkowite; AM1-03: wielomiany formalne, funkcje wymierne, pierwiastki, potęgi wymierne; AM1-07: potęgi rzeczywiste przez supremum, liczba e; AM1-09: szereg e i niewymierność; AM1-14/15: granice w nieskończoności i ciągłość wielomianów i funkcji wymiernych; AM1-16: lemat Höldera; AM1-18: exp i log, zgodność z potęgami, trygonometria i funkcje cyklometryczne, hiperboliczne, granice, postać trygonometryczna C; AM1-24/26: wykorzystanie wcześniej udowodnionej hierarchii wzrostu.
Kolejność plików książki 01–36 zgodna z aktywnym katalogiem źródeł, bez renumeracji.

## Kontrola statyczna
AM1-01–18: 390 różnych etykiet, brak duplikatów w tej części; 407 zwykłych odsyłaczy ref/eqref/cref/autoref/pageref, w tym odsyłacze do innych skryptów. Jedyny cel z prefiksem ma1: poza tą częścią: ma1:thm:bernoulli-real (AM1-06, zdanie zapowiadające późniejsze twierdzenie), potwierdzony w AM1-25. Brak odsyłaczy wprzód pomiędzy AM1-01–18. Przeszukanie jawnych makr exp/log/sin/cos/tan itd. przed AM1-18 nie ujawniło użyć tych funkcji; pi w AM1-10–12 oznacza bijekcje indeksów, a e z indeksem w AM1-06/07 wektory jednostkowe. To kontrola makr i jawnych odsyłaczy, nie dowód braku wszystkich ukrytych zależności.
AM1-19–36: 335 różnych etykiet, brak duplikatów wewnątrz tej części. Nie wykonano porównania wszystkich etykiet między obiema częściami ani pełnej globalnej kontroli odsyłaczy Atlasu.

## Plan a stan źródeł
Lokalny plan z 04.12 przewiduje również oszacowania pi i algorytm przybliżania z kontrolą reszty, reprezentacje całkowe logarytmu/e i pi, szereg Leibniza z kontrolą błędu oraz niewymierność pi metodą Nivena. W przeglądzie etykiet i przeszukaniu źródeł nie znaleziono odrębnych realizacji tych wyników. Należy zweryfikować szczegółowo AM1-29/30 przed dodawaniem, aby nie powielać ukrytych rachunków. Istnieją ma1:ex:circle-length w AM1-33 i ma1:thm:wallis w AM1-34 — wykorzystać odsyłacze.
Konstrukcje funkcji elementarnych z dotychczasowych dziewięciu pakietów zintegrowane; całego planu stałych jeszcze nie zamknięto. Następny pakiet: oszacowanie pi z szeregu cos i algorytm przybliżania z rygorystycznym błędem, następnie wyniki całkowe i niewymierność. Nowe fragmenty opracować poza aktywnym źródłem, audyty 2+1 w jednej iteracji zgodnie z decyzją użytkownika, dopiero potem integracja.
E3, formalny odbiór DG-01, pełne CI i PDF nadal otwarte. Bez zmian źródeł matematycznych, bez zmiany statusów rejestrów.
