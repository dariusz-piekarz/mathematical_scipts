# DA-15 — odczyt zmienionych kontekstów, drugi odczyt odpowiedniości i sceptyczny odbiór przykładów

2026-12-09. Właściciel DA. Wejście d5ac89c0d6227970994c9a3de6ff0462aacecfb3, blob 68f4a565ea99e467941d753903d0d2c4e0a5c01f; wyjście 932515bc0019567055168ece9f5fe474a9c1759e, blob e23f444d28c6ed9d90f05a902e1a615f4c69bfd8. Cztery lokalne zamiany: rozróżnienie macierzy B po zmianie bazy i A_N w module docelowym (teza i dowód), typ morfizmów reprezentacji oraz korekta gramatyczna przy automorfizmie funktora. Dwie jednostki wymagały doprecyzowania S3, następnie odczytano te miejsca po zapisie. Korekta gramatyczna w odpowiedniości nie zmienia treści dowodu. Zachowano wszystkie wcześniej zaliczone odczyty niezmienionych dowodów.

## Pierwszy czysty odczyt kontekstów po naprawach

| Jednostka | R3 | S3 | Uzasadnienie odczytu |
|---|---|---|---|
| da:def:differential-module | PASS | PASS | M,N nad K, H K-liniowy, W niezmienniczy, ograniczenie operatora spełnia Leibniza; trywialność przez izomorfizm różniczkowy, n=0 dopuszczone. |
| da:st:differential-module-matrix | PASS | PASS po naprawie | A_N ma rozmiar m×m, H m×n, x∈K^n; nie utożsamia się A_N z B po zmianie bazy M. Równanie D(Hx)-A_NHx=H(Dx-Ax) zachowuje kierunek i rozmiary. Pierwszy odczyt lokalny po zapisie, dalsza stabilizacja tego sformułowania otwarta. |
| da:st:differential-modules-abelian | PASS | PASS | W⊂M jako podmoduł, iloraz M/W, a zastosowanie do N/im H używa stabilności obrazu w N. |
| da:st:differential-modules-tensor | PASS | PASS | Blok identyczny; zachowano dowód 2+1, jawne C-liniowe tensorowanie oraz kanoniczne End(1). |
| da:lem:horizontal-independence | PASS | PASS | V nad E, dowolny M nad K przy oszacowaniu wymiaru, C_E odróżnione od E; zależność ma skończony nośnik. |
| da:lem:trivial-subquotients | PASS | PASS | Zachowano poprzedni czysty odczyt, d=0,n, projekcja współrzędnych. |
| da:thm:solution-functor | PASS | PASS | Ustalone E/K bez nowych stałych, M dowolny w T_E, baza nad E, restrykcja 1⊗H na poziomych wektorach; zgodne typy i skończony wymiar. |
| da:thm:pv-solution-equivariance | PASS | PASS po naprawie | N w najmniejszej pełnej podkategorii, działanie na N_E, ustalone K,E,C i baza M. Dopisano typ morfizmów Rep_C(G); zgodność na C-punktach wystarcza dzięki różnowartościowości ewaluacji. Odczyt po zapisie; dalsza stabilizacja sformułowania otwarta. |
| da:def:neutral-tannakian | PASS | PASS | Ogólne C, kanoniczny izomorfizm C→End(1), istotna małość, typy ω i ω_S, warunki monoidalne i zmiana S jawne. |
| da:thm:tannakian-reconstruction | PASS | PASS | Wynik zewnętrzny z zachowanym cytowaniem, zakres ogólnego C jawny; bez odtwarzania dowodu. |
| da:thm:pv-tannakian-equivalence | PASS | PASS | Hipotezy PV i kontekst wracają do K,D,C, G jako schemat; drugi czysty odczyt matematyczny poniżej. |

Tekst ciągły: globalne ustalenia K,D,C z lokalnym zakresem ogólnego C; rozszerzenie skalarów z a∈E, m∈M i M dowolnym; oznaczenia C_E i ω_E; baza M w części PV, najmniejsza podkategoria z zerem, B i jego funktor punktów; ogólny funktor ω_S na obiektach i morfizmach, naturalna zmiana skalarów. Pierwszy odczyt zmienionego zakresu po ostatnich naprawach domknięty; nie oznacza 2+1 wszystkich zmienionych jednostek. Dalsze odczyty tylko zmienionych kontekstów, nie pełne powtarzanie dowodów.

## Drugi celowany odczyt końcowej odpowiedniości

PASS matematyczny. Ograniczenie dokładnego funktora na podkategorię zamkniętą na podmoduły i ilorazy jest dokładne; jednostka, przestrzenie dualne i obiekt zerowy należą do niej. Istotna małość i C-dwuliniowość mają właściwe uzasadnienie. F jest silnie symetrycznie monoidalny, gdyż naturalne izomorfizmy ω_E są G-ekwiwariantne; pełna wierność nie wystarcza do istotnej surjektywności, która pozostaje jawnym wynikiem zewnętrznym. Przy zmianie skalarów S nie zakłada się ciała ani płaskości: przenoszone odwzorowania i,i' są izomorfizmami już nad C, więc ich rozszerzenia mają odwrotności. Naturalność względem podniesionego (i')^{-1}i daje niezależność sprzężenia, a podniesienie j^{-1}qi zapewnia naturalność także dla nieodwracalnego q. Tensorowanie używa odwrotności izomorfizmu monoidalnego F, a wybór jednostki respektuje identyfikację z S. Ograniczenie i rozszerzenie są odwrotne przez naturalność, zgodne z homomorfizmami S→S', więc identyfikacja dotyczy funktorów grupowych, a nie tylko C-punktów. Dopisanie słowa „funktora” w zdaniu o automorfizmie nie zmieniło żadnego argumentu; porównano zmieniony fragment. Drugi czysty odczyt dowodu zaliczony, odrębny sceptyczny odbiór pozostaje otwarty.

## Odrębny sceptyczny odbiór przykładów 3/3

Wszystkie trzy bloki są identyczne z blobem 68f4a565ea99e467941d753903d0d2c4e0a5c01f. Wykorzystano dowody rachunkowe z raportu 2026-12-09-DA-15-context-stabilization-and-examples-01.md bez ponawiania obliczeń.

| Jednostka | R3 | S3 | Sceptyczna kontrola |
|---|---|---|---|
| da:ex:rank-one-tensor | PASS | PASS | Izomorfizmy rozumiane jako morfizmy różniczkowe; h≠0, warunek konieczny i wystarczający na bazie przenosi się przez Leibniza. Przykład w C(x) zmienia parametr bez zmiany klasy izomorfizmu, nie twierdzi, że wszystkie moduły są trywialne. |
| da:ex:nonsplit-differential-extension | PASS | PASS | Dokładność w D_K, nie tylko Vect_K; rozszczepienie wymaga różniczkowej sekcji, więc poziomego przeciwobrazu 1. Laurent funkcji wymiernej ma skończoną część główną; argument o współczynniku w pochodnej wyklucza sekcję nad K, nie nad dowolnym rozszerzeniem. |
| da:ex:determinant-tensor | PASS | PASS | Relacje alternujące zachowane, n=1 uwzględnione; warunek tr A=0 dotyczy wskazanej bazy. PV wymaga C algebraicznie domkniętego, E/K bez nowych stałych i U odwracalnej. Wniosek jedynie o zawieraniu obrazu G w SL_n(C), nie o równości. |

Przykłady merytorycznie 1+1 zakończone. Formalne E3 dopiero po integracji i odbiorze technicznym.

## Kontrole i ograniczenia

Na wejściu 6/6 blobów DA-01/05 i KAT-19–22 zgodnych z poprzednim raportem; standardy, rejestry i inwentaryzacja mają te same bloby co w poprzednim odczycie. Po zapisie potwierdzono 15/15 etykiet, 23/23 odsyłaczy, domknięte środowiska oraz identyczność dowodu tensorowego i wszystkich trzech przykładów. Bez checkoutu, wykonawczego P2/P3, CI/PDF i formalnych awansów. Szkic nadal poza skryptem. Następnie drugi odczyt pozostałych zmienionych kontekstów i sceptyczny odbiór końcowej odpowiedniości, potem uzgodnienie pokrycia DK-01 i preflight integracji.
