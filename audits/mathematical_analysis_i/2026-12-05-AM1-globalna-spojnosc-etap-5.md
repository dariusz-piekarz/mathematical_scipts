# AM1 — globalny audyt spójności, etap 5

05.12.2026. Skan na migawce fc9a9e4ea983989bf3b0745ec9aafcb62fc1af5c, przed zapisem sprawdzono brak zmian źródeł i aliasów względem b4a321f14918a2b70a1707ebe3f46cbc62ddf608.

## Aliasy
- 383 aliasy kwalifikowane do AM1, 582 wychodzące z AM1, 588 różnych w sumie (w tym 6 AM2-12 -> AM1-18 i 205 AM1 -> RTPC). Wszystkie 205 cele RTPC sprawdzone w rzeczywistych plikach. 381/383 celów AM1 poprawnych przed naprawą.
- Dwa błędne cele AM1-44 (nieistniejący rozdział): AM1-29::it:thm:jordan-criterion i AM1-29::it:ex:riemann-nonborel. Obie etykiety istnieją w AM1-36, także istniejące aliasy AM1-35 mają ten cel. Poprawiono wyłącznie target_document tych dwóch wierszy. Po naprawie 383/383 zgodne z właścicielami. Brak konfliktów kluczy, samoodwołań, łańcuchów i przesłaniania aktywnych etykiet AM1 w sprawdzonym zakresie. Sześć dawnych etykiet AM2-12 nie jest już tam deklarowanych; warianty wielowymiarowe zachowane. Dodatkowy alias niekwalifikowany RTPC-11 do AM1-30 ma istniejący cel.
- Dodano powtarzalne testy struktury i migracji (unikatowość etykiet, zwykłe odsyłacze, importy RTPC, cele i konflikty aliasów). Nowe CI oczekuje; nie zmieniono źródeł TeX.

## Aktualny skan po usunięciu duplikatu
Po zastąpieniu danych AM1-30 aktualnym odczytem w skanie 37 rozdziałów: 800 unikatowych etykiet, 960 wywołań odsyłaczy, 452 środowiska proof, 0 nierozwiązanych zwykłych odsyłaczy po uwzględnieniu jawnych importów, 564 krawędzie grafu jawnych zależności dowodowych, 0 wykrytych cykli. 16 różnych kwalifikowanych celów zewnętrznych zweryfikowano w poprzednich etapach. To kontrola jawnych odsyłaczy i celowanych zależności matematycznych, nie formalny dowód acykliczności wszystkich możliwych zależności niejawnych. Przegląd podobnych wyników AM1–ME–RTPC w etapie 4 uzasadnia zachowanie specjalizacji dydaktycznych. Usterka odsyłacza ME-17 -> RTPC-05 pozostaje zarejestrowana poza zakresem AM1.

## Odbiór
E3/DG-01 i poprzedni CI/PDF 37/37 zachowane (brak zmian TeX). Globalne S: struktura, sprawdzone odsyłacze, migracje i celowany przegląd zależności merytorycznych zaliczone źródłowo; końcowe potwierdzenie nowej regresji aliasów jeszcze otwarte. Nie wykonywano powtórnego pełnego audytu matematycznego wszystkich rozdziałów. Nie zmieniano ME/RTPC/AM2.
