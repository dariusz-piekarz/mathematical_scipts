# RTPC-28 — druga stabilizacja sekcji 3, partia 2 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization2-section3-part1.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57. Zakres: prop:weakstar-primitive-derivative15b, jedno stwierdzenie i jeden dowód.

- Istnienie całki Gelfanda — PASS: każda skalaryzacja jest całkowalna dzięki majorancie; dla dowolnego zbioru mierzalnego całka skalarna definiuje ograniczony liniowy funkcjonał na Y. Oszacowanie normy przyrostu przez całkę g i sumowanie po przedziałach o rozłącznych wnętrzach zapewnia bezwzględną ciągłość.
- Wspólny zbiór wyjątkowy — PASS: przeliczalny gęsty ciąg w domkniętej kuli Y daje mierzalność normy h jako supremum modułów ewaluacji. Usunięto przeliczalną sumę zbiorów wyjątkowych pochodnych skalarnych, zbiór niebędący punktami Lebesgue'a g oraz zbiór niespełniający majoranty lub skończoności g. Wszystkie są mierzalne i zerowe. Normy ilorazów różnicowych są ograniczone przez g(t)+1 dla dostatecznie małych przyrostów obu znaków. Aproksymacja dowolnego testu z kuli przez y_k i oszacowanie 2g(t)+1 przenoszą zbieżność na cały Y, także przy g(t)=0. Kwantyfikatory i topologia sigma(Y',Y) poprawne.
- Dunford i Pettis — PASS: zastosowanie wyniku do Y=X' i J_X∘f zachowuje skalaryzacje oraz majorantę dzięki izometryczności zanurzenia. D=G(J_X∘f) ma wartości w X'', z pochodną w topologii sigma(X'',X') na wspólnym zbiorze. D=J_X∘P przenosi bezwzględną ciągłość w normie na P, a ewaluacje dają pochodną słabą f(t) w X na tym samym zbiorze. N_f nie jest utożsamiany z N dla niezależnej funkcji h.

Brak nowych jawnych odsyłaczy. Potwierdzono cztery zależności pojęciowe: RTPC-24 def:dunford15b (46d373f8d6d110f224173456cf8a666173ca177d), RTPC-25 def:pettis15b (88cbd3ebd86ad248036ba46e53c5c93a6ec53868), RTPC-26 def:gelfand15b (e1ffa1d80de8b2ad35a55ed10821a7b672377bc7), RTPC-03 rtpc:thm:ac-lebesgue (8e17a40b15e2d5a461a8f089388c51553dfbc8e2). Twierdzenie o punktach Lebesgue'a odebrane w sekcji 2 partii 1. Bez zmian źródła, pełnego resolvera i CI/PDF.

Stan: druga runda 23/36 jednostek, 17/27 dowodów, 5/5 przykładów. Dotychczas bez korekt w drugiej rundzie. Czyste globalne stabilizacje 0/2 do odbioru pełnego przebiegu, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** druga stabilizacja sekcji 3, partia 3 — reprezentacja słaba z gwiazdką krzywej bezwzględnie ciągłej, jednoznaczność gęstości i dokładny wzór na wariację bez RNP. Jedno twierdzenie i jeden dowód. Bez ponawiania partii 1–2.
