# AM1-01 — pierwszy czysty audyt fragmentu roboczego

Zakres: wyłącznie fragment potęg o wykładnikach naturalnych, dokument roboczy `1760a3be4f7a7d127a3494c5c5b54e1378c68e6a`; zależność AM1-01 `10e89b233c269782cb23e27ccee6aa451c85c8dd`. Ponowny pełny odczyt po audycie naprawczym, bez zmiany fragmentu.

- Definicja: rekursja ma wartość początkową w N i mnożenie przez ustalone a zachowuje N; jednoznaczność z twierdzenia o rekursji, przyjętego w AM1-01. Iloczyn pusty, a^1, interpretacja n czynników i 0^0 mają właściwy zakres.
- Prawa: trzy indukcje mają poprawne przypadki n=0 i kroki; suma wykładników wymaga łączności mnożenia, iterowanie wykorzystuje pierwszą równość, potęga iloczynu dodatkowo przemienność. Wszystkie własności dostępne w ma1:thm:nat-laws. Wniosek o zachowaniu potęg przez odwzorowanie zachowujące mnożenie i jedynkę sprawdzony indukcyjnie.
- Porządek: wartości dla 0 i 1, dodatniość, rozdzielenie a=0 i a>0, ścisły wzrost względem podstawy przy n>0 i względem wykładnika przy a>1 poprawne; mnożenie nierówności wykorzystuje ma1:thm:nat-order przy dodatnim mnożniku. Przypadki stałe nie są objęte błędnym twierdzeniem o ścisłości.
- DG-01: wszystkie trzy jednostki i uzasadnienia w tekście sprawdzone, jawne założenia, przypadki zerowe, brak konieczności nowego przykładu lub rysunku dla tego wąskiego fragmentu. E3 całego rozdziału niezaliczone.
- Statycznie: 3 nowe etykiety, bez duplikatów i kolizji z docelowym rozdziałem; 2 odsyłacze do istniejących wcześniejszych twierdzeń; środowiska zbilansowane. Nie uruchomiono pełnego CI ani kompilacji.

Wynik: pierwszy czysty audyt fragmentu, 1/3; drugi czysty audyt i oddzielny audyt potwierdzający nadal otwarte. Nie jest to odbiór całego AM1-01 ani niezależna recenzja człowieka. Nie integrowano treści z aktywnym skryptem.
