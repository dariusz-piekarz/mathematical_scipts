# LIE-11 — audyt naprawczy i uzgodnienie pokrycia (08.12.2026)

Odczyt wejściowy 1f8cb843c5cbb0d02997852ea3e64ae1e0e821a8; uzgodnienie przed zapisem 1e54faac1605431cc76355c3348f093931b883df. Aktywny przydział LIE-owner potwierdzony. Źródło chapters/pl/lie_algebras/11-twierdzenie-weyla-i-operator-casimira.tex: 078ddb483215a19e2b3881172c2318e7c3f0d470 → 0adc185690401d7e7eec23995ae731786de71232. Odczyt trzech sekcji, wszystkich czterech dowodów, dwóch definicji, dwóch przykładów, wstępu, akapitu H^1 oraz diagramu i podpisu. 43 lokalne operacje korekty tekstu; bez nowych twierdzeń, przykładów i zmiany strategii dowodowej. Zachowano wszystkie etykiety i historyczne dowody rachunkowe z AA-66 (por. raport przeglądu). Nie powtarzano regresji.

## R3/S3 — odczyt naprawczy

W poniższych jednostkach „defekt” oznacza wykrytą niekompletność wejścia, usuniętą w przygotowanym źródle; po zmianie wymagany odrębny czysty odczyt, nie nadano PASS DK-01. R3/S3 opisują wyniki tego odczytu, nie niezależne potwierdzenie poprawionego bloba.

| Jednostka | R3 | S3 | Korekta i uzasadnienie |
|---|---|---|---|
| Wstęp | defekt | defekt | Ograniczenia twierdzenia o wadze najwyższej i redukowalności: skończony wymiar, ciało, dane korzeniowe; stabilny odsyłacz zamiast AA-65, konwencja działania. |
| aa:lem:lie-faithful-trace (sformułowanie i dowód) | PASS na wejściu | defekt | Typ formy i przestrzeni, jawne jądro, hipotezy kryterium Cartana: obraz komutanta jest komutantem obrazu. Działa też dla algebry zerowej; nie wymaga dodatkowego założenia niezerowości. |
| aa:def:lie-casimir | defekt dobrego określenia | defekt | Typ endomorfizmu, istnienie i jednoznaczność bazy sprzężonej z odwracalności macierzy Grama, zakres indeksów, pusta suma, zapowiedź niezależności od bazy; nie ograniczamy wymiaru V. |
| aa:lem:lie-casimir-identity (sformułowanie i dowód) | PASS na wejściu | defekt | Jawna przestrzeń V, indeksy i typy odwzorowań; izomorfizm tensorowy przez jednostki macierzowe, dwuliniowość i własność uniwersalną. Symetria B daje B(y_j,x_k)=delta_kj. Niezmienniczość daje skasowanie składników, komutator iloczynu i homomorfizm reprezentacji dają końcową tożsamość. |
| aa:def:lie-one-cocycle | PASS na wejściu | defekt | K-liniowość, ciało modułu, jawny typ kobrzegu. |
| Akapit H^1 | defekt dobrego określenia ilorazu | defekt | Z^1 i B^1 w Hom_K, podprzestrzenie oraz inkluzja B^1 w Z^1; jawna definicja ilorazu. |
| aa:tw:lie-whitehead-one (sformułowanie i dowód) | PASS na wejściu | defekt | Jawne rho i f, ker rho, wierność ograniczenia, półprostota obu ideałów, niezerowy skalar dim(l)/dim(M), bazy i zakresy indeksów, typ odwzorowania tensorowego, indukcja dla modułu zerowego i obliczenie q(f(x)-xm). Nie użyto twierdzenia Weyla. |
| aa:tw:lie-weyl-complete-reducibility (sformułowanie i dowód) | defekt kompletności konstrukcji | defekt | Podmoduł U i jawne V=U⊕U', działanie ilorazowe, Hom(W,A) z rozpisanym komutatorem, typ i liniowość f, skończony wymiar M, korekta przekroju; rozszerzenia skalarów jawnie jako tensory, nawias, działanie, iniektywność U_Kbar→V_Kbar, zachowanie macierzy Killinga i półprostoty; typy reprezentacji w układzie liniowym, argument o jądrze i rozkładzie. Przypadki U=0, U=V, V=0 objęte konstrukcją. |
| Diagram i podpis | PASS na wejściu | defekt | Kontekst dowodu, kwantyfikator x i znaczenie korekty. |
| aa:prz:weyl-endomorphisms | PASS na wejściu | defekt | n naturalne, V* z działaniem, typy argumentów, identyfikacja tensorowa przez jednostki macierzowe, jawny rachunek komutatora, niezmienniczość i zerowe przecięcie składników. |
| aa:prz:weyl-nonsemisimple | PASS na wejściu | defekt | Bazy i reguła działania, zgodność komutatora dla wszystkich skalarów; jawny przekrój, moduł Hom i defekt kocyklu. |

Wszystkie cztery dowody i oba przykłady zmienione, zatem stabilizacja zmienionych dowodów 0/2+1, przykłady 0/1+1. Historyczne regresje zachowane jako dowody rachunków, nie potwierdzenie kompletności nowego źródła.

## Kontrole i zależności

9/9 etykiet zachowanych; 12/12 różnych celów ref występuje dokładnie raz w źródłach 02,03,10,11; środowiska zrównoważone. Bloby zależności: LIE-02 fcf00aa41c4eb011088e651b45d6ccfa54215125; LIE-03 334c2d2d6a020b6157a8b7b0a584ccf5becfe49e; LIE-10 6acaf291bdbf941ce699c1afdfc920d43e271e8f. Weryfikacja statyczna na przygotowanym źródle, nie wykonawczy CI. Manifest wymaga aktualizacji przed odbiorem technicznym. Formalne E3, DG-01 i DK-01 pozostają otwarte. Nie zlecano dodatkowego CI, nie inicjalizowano produkcyjnego ledger ani P2. LIE-10 nadal odroczony technicznie, bez zmian DA. Następnie pierwszy czysty odczyt zmienionej teorii i przykładów, z weryfikacją R3/S3.
