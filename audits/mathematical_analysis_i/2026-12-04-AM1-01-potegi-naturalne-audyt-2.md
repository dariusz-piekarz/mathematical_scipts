# AM1-01 — drugi czysty audyt fragmentu roboczego

Data: 04.12.2026. Dokument roboczy: `1760a3be4f7a7d127a3494c5c5b54e1378c68e6a`. Zależność AM1-01: `10e89b233c269782cb23e27ccee6aa451c85c8dd`. Oba bloby zgodne z pierwszym audytem. Zakres: całość przygotowanego fragmentu, nie cały rozdział.

## Kontrola matematyczna i redakcyjna
- Rekursja: N zawiera 0 i 1, mnożenie jest działaniem wewnętrznym, S(n)=n+1; twierdzenie o rekursji daje dokładnie jedno odwzorowanie N w N. Sprawdzono rozróżnienie iloczynu pustego od przyszłych granic typu 0^0. Interpretacja iloczynu n czynników ma poprawną indukcję od n=1.
- Prawa: przy m=0 lub n=0 wszystkie trzy równości nadal zachodzą, także przy a=0 lub b=0, według przyjętej konwencji. W kroku dla sumy wykładników wolno zastąpić m+(n+1) przez (m+n)+1; w kroku iterowania mn+m=m(n+1); w potędze iloczynu wolno przestawić czynniki dzięki przemienności. Nie użyto prawa, które dopiero jest dowodzone, poza hipotezą indukcyjną. Zachowanie potęg przez odwzorowanie zachowujące mnożenie i jedynkę sprawdzono również dla wykładnika 0 i struktury docelowej.
- Porządek: z a>0 i a^n>0 wynika dodatniość następnej potęgi przez mnożenie nierówności przez a; przypadek a=0 w porównaniu podstaw rozpatrzono osobno, więc nie zakłada się niedopuszczalnie ścisłości po mnożeniu przez zero. Porównanie wykładników m<n opiera się na istnieniu dodatniego k z n=m+k. Warunki n>0 i a>1 są konieczne do deklarowanej ścisłości; tekst wskazuje przypadki stałe oraz wartości dla zera.
- Zależności: definicje i dowody ma1:thm:nat-laws i ma1:thm:nat-order poprzedzają miejsce integracji. Brak użycia granic, pierwiastków, liczb ujemnych jako wykładników lub funkcji wykładniczej w dowodach. Sprawdzono motywację, kwantyfikatory, język, notację, terminologię oraz wszystkie uzasadnienia w tekście; nie stwierdzono potrzeby nowego przykładu lub rysunku w tym fragmencie.
- Pomocnicza kontrola rachunkowa dokładnymi liczbami całkowitymi BigInt: 6468 asercji dla podstaw 0–5, wykładników 0–6, praw potęgowania, porządku, dodatniości i przypadków 0/1; zero niepowodzeń. Test skończony nie zastępuje dowodów.

Wynik: drugi czysty odczyt, 2/3 (stabilizacja 2/2). Bez zmian treści i bez integracji z AM1-01. Następnie osobny sceptyczny audyt potwierdzający. E3 całego rozdziału, pełne CI i PDF pozostają otwarte. Nie jest to niezależna recenzja człowieka.
