# AZ2-03 — audyt naprawczy (28.12.2026)

Właściciel: AZ2-owner. Baza odczytu `4d8b316a45138be2dac982515f3dfd9f1e893350`, rodzic zapisu `87b150b7c852783d0979ab351a381326b83b3e9c`. Pracowano wyłącznie w `drafts/pl/complex_analysis_ii/03-nakrycia-monodromia-i-powierzchnie-funkcji-wielowartosciowych.tex`, tym raporcie i planie lokalnym. Wejście `e7a8145cd1d5666b7b4c62f9a0bbddb8851297f2` zgodne z przygotowaniem na `0ac99f445d71cf96cb308f8b1379bd37b72d75ea`, wyjście `b00ceafc4ca624dc2372da7d854b106717f9f954` (1168 wierszy). Jeden pełny odczyt naprawczy zgodnie z AGENTS.md §5, bez formalnego nadania E3, DG-01 ani DK-01.

## Pokrycie i naprawy

Odczytano całość 5 sekcji, 6 definicji, 5 twierdzeń, 4 stwierdzenia, 1 wniosek (10 dowodów), 3 przykłady i także tekst ciągły. Brak zmiany zakresu, żadnej nowej jednostki, etykiety, przykładu lub ilustracji. Poniżej zakres sprawdzony i zmieniony — nie ostateczny odbiór.

| Jednostka | Kontrola matematyczna i wynik odczytu naprawczego |
|---|---|
| `az2:sec:holomorphic-coverings` (wprowadzenie) | Ustalono znaczenie powierzchni, drogi, grupy podstawowej, porządek składania, koło współrzędnych i zwartość domknięcia; jawne odsyłacze do dotychczasowych definicji. |
| `az2:def:holomorphic-covering` | Rozróżniono spójne nakrycie oraz rozłączną sumę co najwyżej przeliczalnie wielu powierzchni; określono holomorficzność i biholomorfizm niespójnego przypadku. |
| `az2:thm:covering-complex-structure` | Sprawdzono Hausdorffa w obu przypadkach, przeliczalną bazę płatów, zgodność map. Uzupełniono dowód, że rodzina płatów jest bazą (wybór mniejszego spójnego koła); użyto twierdzeń właściciela GT-09. Rozliczono otwarte składowe, ich przeliczalność i obie strony równoważności określającej przeniesiony atlas; krotność jeden z lokalnej iniektywności. |
| `az2:thm:universal-holomorphic-covering` | Sprawdzono warunki AT-04, przeliczalność składowych przecięć i grupy podstawowej, konstrukcję włókna. Dodano jawne fragmenty \(\delta_{i-1}^{-1}*\gamma_i*\delta_i\), homotopię usuwania powrotów i argument bijekcji włókien; kryterium podnoszenia w obie strony i jednoznaczność izomorfizmu. |
| `az2:def:deck-transformation` | Zweryfikowano typ biholomorfizmu i warunek zachowania podstawy; grupa względem składania. |
| `az2:prop:deck-group` | Sprawdzono działanie przez dołączanie pętli od lewej, ciągłość przez otoczenia klas dróg, wzór składania i holomorficzność z lokalnych odwrotności. Uzupełniono rachunek działania oraz komutowanie transportu z automorfizmem na innych włóknach; jednoznaczność przez podnoszenie. |
| `az2:def:monodromy-action` | Transport od początku do końca, odwrotność pętli w definicji homomorfizmu. Konwencja zgodna z TOP-04. |
| `az2:prop:monodromy-transport` | Zweryfikowano homotopie względem końców, odwracanie drogi, bijekcje i oba kierunki przechodniości. Rozpisano kolejność składania dla \(\rho\) i zdefiniowano jawnie prawe działanie przez transport pętli wprost. |
| `az2:thm:monodromy-realization` | Doprecyzowano izomorfizm nad podstawą i równanie splatania. Uzupełniono topologię dyskretną I, działanie diagonalne, projekcję ilorazową i nasycenie zbioru otwartego, bijekcję z I×W, płaty, podniesienie pętli przez Q. Znak w transporcie \([i,g\widetilde x_0]=[\rho(g^{-1})i,\widetilde x_0]\) poprawny, stąd reprezentacja to \(\rho\), nie antyhomomorfizm. Uzupełniono wzór lokalny H i odwrotność z bijekcji odwrotnej, konieczność oraz jednoznaczność. |
| `az2:def:branched-covering`, tekst o S | Właściwe niestałe odwzorowanie, także bez wartości krytycznych. Jawna definicja krytyczności. Wyjaśniono niepustość, otwartość i spójność dopełnienia domkniętego dyskretnego zbioru przez łańcuch kół. |
| `az2:prop:branched-covering-regular-part` | Zweryfikowano domkniętość i dyskretność B oraz jego przeciwobrazu, d punktów nad regularną wartością, właściwość wykluczającą dodatkowe przeciwobrazy. Rozpisano lokalne usuwanie B i struktury zespolone dopełnień. |
| `az2:thm:branched-completion` | Uściślono zachowanie atlasu E, pętlę bazową i liczenie cykli długości 1. Sprawdzono wybór rozłącznych kół, cykliczność grupy podstawowej, składowe i orbity, liczbę pierwiastków i krotność 1, jawne splatanie cykli. Uzupełniono topologię dodanych punktów (bazę oraz homeomorfizmy), a w dowodzie jednoznaczności wspólną mapę celu, właściwość eliminującą resztę preobrazu, gęstość E w dowolnym uzupełnieniu i przypadek S pusty. Sprawdzono właściwość przez skończone pokrycie zwartego K, sumę krotności, przedłużenie h(w)=ζw przez środek. Uzasadniono niezależność od rozmiaru zadanego koła współrzędnych za pomocą sprzężenia transportów i jednoznaczności konstrukcji. |
| `az2:cor:riemann-existence` | Jawny homomorfizm na skończonym niepustym I; zgodność transportu lokalnego po zmianie punktu bazowego (wzór ze sprzężeniem i odwrotnością reprezentacji). Wartości rozgałęzienia dokładnie cykle nietrywialne, jednoznaczność z poprzednich twierdzeń; bez algebraizacji, bez Riemanna–Hurwitza. |
| `az2:ex:log-surface` | Rozłączność i kompletność włókien L+2πik, rachunek podniesienia, translacja k→k+1 (ρ: k→k−1), jednospójność źródła, globalna funkcja na grafie, przeszkoda globalnej gałęzi i pełny zbiór automorfizmów. Dodano równanie podniesienia oraz opis włókien. |
| `az2:ex:root-surface` | n≥1; n-ty pierwiastek, pochodna niezerowa na C*, rozłączne lokalne odwrotności, graf, oznaczenie klasy reszty, rachunek podniesienia, dwa kierunki transportu, niemożność globalnej gałęzi dla n>1, identyczność dla n=1 i automorfizmy. Rozpisano właściwość nad 0 (także pusty K) oraz niemożliwość przedłużenia gałęzi logarytmu przez 0. |
| `az2:def:germ-space` | Relacja równoważności, projekcja, typ funkcji, zbiory bazowe; zgodne z AZ1-32. |
| `az2:prop:germ-space-topology` | Wyjaśniono warunek bazy i oba kierunki lokalnego homeomorfizmu przez otwartość. Rozdzielanie kiełków nad jednym punktem z zasady identyczności; nieprzeliczalne dyskretne włókno stałych. |
| `az2:def:continuation-surface`, tekst o przedłużaniu | Osiągalna składowa; doprecyzowano lokalną reprezentację rodziny przy każdym czasie, warunek początkowy i równoważność z ciągłym podniesieniem (oba kierunki). |
| `az2:thm:continuation-riemann-surface` | Sprawdzono otwarto-domkniętą składową, liczenie możliwych funkcji na kole przez przeliczalne składowe przecięć, skończone łańcuchy, przeliczalną bazę, atlas i funkcję wartości. Dodano uzasadnienie maksymalności składowej, dobrego określenia wartości i jedyności podniesień przez lokalną iniektywność. Wszystkie drogi z x0: surjektywność, przedłużanie z b przez dołączenie drogi, monodromia AZ1-32 w kole, rozłączne płaty i ich wyczerpanie. |
| `az2:ex:germ-pole-obstruction`, podsumowanie | Sprawdzono zasadę identyczności dla iloczynu πa Ha, brak włókna nad 0, osiągalność każdego z≠0; rozpisano równość u f(u)=1 na kole i bijektywny lokalny biholomorfizm na C*. Wniosek nie mówi, że każda projekcja kiełków jest nakryciem. |

Nie zidentyfikowano potrzeby zmiany zakresu twierdzeń ani konwencji działania. Pierwotne skróty dowodowe i niejawne hipotezy doprecyzowano; pozostawiono odrębny pełny wspólny odczyt E3/DG-01 i DK-01. Bez nowych przykładów: w trakcie audytu zachowujemy uzgodniony zakres. Opcjonalnie przy późniejszej rozbudowie można rozważyć konkretną realizację transytywnej monodromii o różnej długości cyklach, ale nie dodano jej do źródła.

## Zależności

6/6 źródeł z przygotowania ma ten sam blob. Nowy jawny odsyłacz GT-09 tylko do dziedziczenia drugiego aksjomatu przeliczalności i implikacji Lindelöfa. Dodatkowe cele w AZ2-01/02 i TOP-04 potwierdzono w rzeczywistych deklaracjach i odczytanych kontraktach.

| Właściciel | Blob |
|---|---|
| AZ2-01 | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` |
| AZ2-02 | `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` |
| TOP-04 | `2f9c415001ae94d1a5b61d542f3aa7733f178f40` |
| AZ1-32 | `abfa9578f951373863ff1da15a8992cc4c457990` |
| AZ1-03 | `6a7235de1819226b60878f91af8cbda40b2aefe2` |
| AM1-19 | `dde8ad26b80227af2527d142bc1c42bb00f629a4` |
| GT-09 | `b045f24731d6f59e89c6bdc44f3478d3c1f7ff0a` |

Aktualne cztery rejestry ponownie odczytano na bazie:
- `catalog/audit_registry.json` — `c726182d7018e1c411e890460a36b4c923c4ea74`
- `catalog/example_detail_audit.json` — `b73d2409674f9bad4101f1f97ce74bb7d780eb7b`
- `catalog/global_detail_audit.json` — `cdb971ffb188ab5724cd54f5f6cc7f619d5c5fc7`
- `catalog/global_library_inventory.json` — `1b1df75d3afb5434be72bb2e0d4a904d203caaac`

TOP-04, AZ1-03 i AZ1-32: E3/DG-01 oraz CI/PDF na bieżących blobach; TOP-04 S in_progress/R unknown. GT-09 E3, DG-01 verified, CI/PDF/S/R pass na bieżącym blobie. AM1-19 E3/DG-01 formalnie na starszym `86d78d009448c7fd734a7bd1c85c22112aa5c95a`, CI/PDF/S na aktualnym `dde8ad26b80227af2527d142bc1c42bb00f629a4`; używany kontrakt pierwiastków potwierdzono w bieżącym źródle, jego wcześniejsza rozbieżność rejestru już rozliczona przy AZ2-02. AZ2-01/02 pozostają poza katalogiem na odebranych merytorycznie blobach, bez nadania im formalnych statusów. Brak zmian któregokolwiek rejestru i źródła zależności.

## Kontrole statyczne i punkt wznowienia

25/25 etykiet zachowanych, bez duplikatów. 12/12 lokalnych i 35/35 kwalifikowanych wystąpień (30 różnych celów) — deklaracje zweryfikowane statycznie. 59 segmentów, pełne pokrycie 52411/52411 znaków, self-test 21/21, 0 diagnostyk. Parser `5c582c0b7b16ba2f94eb6df56d98e00b826c9b13`; kontrole terminologii na kopii roboczej pod chapters/pl — po 0 naruszeń, zgodne z przypiętymi walidatorami `12e51cec5a3c92ce2e97c7751606dbd6dde02162` oraz `01add403cf2cdfbd85a7cd8e2ff2c37638a65fef`. `check_math_standards.py` `c5ad8265c6a759780b7f42447ea257a9c890bf1f`: self-test PASS, zakres izolowany (wyłącznie AZ2-03) 0 kandydatów/0 nierozstrzygniętych. Nie jest to globalny przebieg CI ani wykonawczy resolver; nie kompilowano PDF i nie nadano formalnego PASS. Katalog i rejestry bez zmian, centralne blokady techniczne AZ2 zachowane.

**Następnie:** jeden wspólny E3/DG-01 całego AZ2-03 na blobie `b00ceafc4ca624dc2372da7d854b106717f9f954` (5 sekcji, 10 dowodów, 3 przykłady); potem jeden wspólny S3/R3 (DK-01). Bez powtarzania odebranych zakresów AZ2-01/02. 

Uzgodnienie zapisu: od końca przygotowania do bazy audytu nastąpiły commity równoległe DT/RGA, w tym aktualizacja wspólnych rejestrów; ponownie odczytano wskazane rekordy. AZ2-03, plan lokalny i 6/6 bezpośrednich wejść bez zmian. Baza `4d8b316a45138be2dac982515f3dfd9f1e893350` → rodzic `87b150b7c852783d0979ab351a381326b83b3e9c`: 3 dalsze commity RGA/DG/TD4 (13 zmienionych ścieżek), bez kolizji z AZ2, jego zależnościami, planem, rejestrami i użytymi walidatorami. Zachowano wszystkie równoległe zmiany.

Dalsze uzgodnienie przed zapisem: `87b150b7c852783d0979ab351a381326b83b3e9c` → `45c16572e017b656d593193348ef1934c6ed68e5`, jeden równoległy commit RGA-13 (4 ścieżki), bez kolizji z wejściami i zakresem AZ2-03. Pierwszą aktualizację ref odrzucono; nie wymuszono zapisu. Rzeczywisty rodzic `45c16572e017b656d593193348ef1934c6ed68e5`; wszystkie zmiany zachowane.
