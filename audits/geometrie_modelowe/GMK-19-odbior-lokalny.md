# GMK-19 — odbiór lokalny
Baza: 0f6ec9f69cb6850de8c2994582e7f103c158ea27, draft/geometrie-modelowe.
Zakres: nowy GMK-19 i zaakceptowane korekty ilustracji 13.6, 18.5; pozostałe rozdziały bez zmian. SHA256 źródła GMK-19: 5c97b71c5324cff342df67a480c10ed494b00f42be6b899ca03afbf7efe0996e.

## Audyt naprawczy, DG-01 i E3
Dwa niezależne odczyty: matematyczny i kompletność/semantyka. Zweryfikowany dowód triangulacji przez rzut gnomoniczny, z przypadkiem wklęsłym, pole przez Girarda, jawna kontrola stron odbicia w Saccherim, półobrót przy równych przeciwległych bokach, Tw. cosinusów w foremnych wielokątach, suma pól rozłącznych wnętrz o granicach pola zero. Naprawiono zakres indeksów i jednostki rzutu, pierwsze użycia symboli i notację P(W) zgodną z GMK-17; dopowiedziano niezależność wyboru półsfery, dodatnie pole pominiętego pasa, addytywność kątów przy triangulacji. Wzory kwadratu, przykład Lamberta i pola podziałów sprawdzone rachunkowo. E3: 12000 niezależnych konfiguracji (po 4000 dla foremnych wielokątów, kwadratu gnomonicznego Lamberta, czworokąta Saccheriego); zgodność wzorów i kątów, bez zastępowania dowodu testami. Ograniczenie na podziały foremne sprawdzone algebraicznie: n,q≥3, co najmniej jedno równe 3, drugie 3–5; liczby ścian 4,8,20,6,12. Warunek konieczny, bez nieudowodnionej klasyfikacji istnienia.

## R3/S3 — zakres jednostek
- Definicja wielokąta: R3 PASS (krótsze łuki, prostość, jawny zakres półsfery); S3 PASS (metryka, cykliczne indeksy, pole i sektor).
- Rzut gnomoniczny, jego własności i uwaga: R3 PASS (niezerowy mianownik, obustronna odwrotność i pełny odcinek); S3 PASS (dziedzina/przeciwdziedzina, skala i oznaczenia).
- Triangulacja i pole: R3 PASS (hipotezy GMK-09, niewyrodzone trójkąty, suma zbiorów, pole brzegów zero, również wklęsłe); S3 PASS (kąty, miara, promień). Przykład pięciokąta: R3/S3 PASS, warunkowa suma kątów.
- Lambert i konstrukcja: R3 PASS (trzy kąty proste, dodatni nadmiar, normalne i wypukłość), S3 PASS (S(0,1), zakres t, normalne i wierzchołki).
- Saccheri: R3 PASS (izometria, strona podstawy, krótsze równe łuki), S3 PASS (warunki wypukłości, kąty i oznaczenia).
- Równe przeciwległe boki: R3 PASS (półobrót, jednoznaczność po stronie podstawy, wspólny środek), S3 PASS (oś, składowe promieniowe, przekątne).
- Definicja i konstrukcja foremnych, wzory i przykład kwadratu: R3 PASS (nieosobliwy zakres, regularność przez obrót, rozcięcie na trójkąty i cosinusy); S3 PASS (n≥3, k cykliczne, promień, a i α). E3 rachunki zweryfikowane.
- Podziały na oktanty i kwadraty oraz ograniczenie liczby foremnych figur: R3 PASS (pokrycie, izometrie, rozłączne wnętrza, konieczna nierówność, warunki spotkania brzeg do brzegu); S3 PASS (znaki współrzędnych, F,n,q, jednostki pola). Tabela sprawdzona z wzoru. Nie przypisujemy wynikowi koniecznemu klasyfikacji istnienia.
- Tekst ciągły i podpisy 19.1–19.7: R3/S3 PASS, siedem diagramów z rzeczywistymi łukami wielkich okręgów (rzut ortograficzny) oraz przekrój pomocniczy dla rzutu gnomonicznego.

## Odbiór techniczny
Reader: 19 dokumentów, 909 jednostek, 292 etykiety, 262/262 odsyłacze; zero braków, duplikatów i ostrzeżeń. PDF: 180 stron, GMK-19 od s.173, 384 poprawne linki wewnętrzne, zero widocznych komend LaTeX, brak ostrzeżeń o odsyłaczach i Overfull. Jedyny Underfull pochodzi z niezmienionego GMK-07. Skład oglądnięty na stronach 173–180; poprawiono rozmieszczenie podpisów i ostatnią stronę.
Korekta 13.6, 18.5 po wcześniejszym odbiorze wizualnym użytkownika, brak ingerencji merytorycznej.
Nie uruchamiano produkcyjnego CI, nie aktywowano tomu na ITER6. Następny: GMK-20 — okręgi i czworokąty sferyczne.
