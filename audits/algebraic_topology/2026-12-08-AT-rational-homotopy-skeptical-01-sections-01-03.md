# AT — wymierna teoria homotopii: sceptyczny odbiór sekcji 1–3

08.12.2026. Wejście fdafd3cf04defd36a0b08174e290b512e2773c23; korekta 06553f47af8bab96cf732919a482b7689bf4f5e0, blob d3af05b8e25ae7e2b247713717daf9050738f673. Zakres: teoria sekcji 1–3, po stabilizacji 2/2.

| Jednostka | Próba zakwestionowania i wynik |
|---|---|
| def:at-rat-equivalence | PASS: torsja może znikać po racjonalizacji, ale definicja dotyczy właśnie grup po tensorowaniu; punktowanie i jednospójność są jawne. |
| lem:at-rat-divisibility | PASS: grupa podzielna z torsją nie wystarcza (np. Q/Z); użyta jest iniektywność mnożenia przez mianownik. Dwie mapy tensorowe są odwrotne na prostych tensorach. |
| fact:at-rat-localization | PASS: nie wnioskuje się własności uniwersalnej z samego izomorfizmu grup; wykorzystano zewnętrzne FHT 9.7 i przedłużanie z ustalonymi końcami. Odbiór źródłowy zachowany z poprzednich raportów, bez nowej kwerendy. |
| thm:at-rat-local-unique | PASS: wymierność obu celów jest niezbędna i wynika z definicji lokalizacji; diagram sprawdzony na g⊗1 i rozszerzony Q-liniowo. Whitehead stosuje się do CW, nie dowolnych przestrzeni; punkt bazowy jest podkompleksem. |
| def:at-rat-cdga | PASS: gradacja, reguła Leibniza i jednostka; quasi-izomorfizm nie jest z definicji izomorfizmem algebr. |
| lem:at-rat-coho-product | KOREKTA: pierwotne sformułowanie przypisywało strukturę algebry pojedynczemu H^n(A). Kontrprzykład: A=Q[x], |x|=2, d=0; x² jest niezerowe w H^4, nie w H^2. Wskazano H*(A)=⊕H^n(A) i jawny typ mnożenia H^p × H^q → H^{p+q}. Dowód pozostawiono niezmieniony; jego konstrukcja od początku dotyczyła sumy prostej. Reset 2+1 wyłącznie tej jednostki, nie innych dowodów. |
| def:at-rat-free | PASS: zwykły iloczyn tensorowy bez znaku nie spełnia przemienności z gradacją dla nieparzystych generatorów. Znak jest jawny; relacje zachowują długość i stopień; monomiany skończone także dla nieskończonej bazy. |
| lem:at-rat-extend-d | PASS: zerowanie na generatorach ideału nie wystarczyłoby bez Leibniza względem rzutu; dowód jawnie sprawdza d(arb)=0. D² jest derywacją parzystą, więc sprawdzenie generatorów wystarcza. |
| Konstrukcja P_m | PASS: generatory stopnia zero nie naruszają dowodu przedłużania derywacji; relacje są stabilne, sumy po pustych włóknach są zerami, m=0 daje Q. |
| def:at-rat-apl | PASS: zgodność obejmuje wszystkie niemalejące mapy indeksów, zarówno ściany, jak i degeneracje; suma prosta po stopniach nie wymaga jednolitego ograniczenia stopnia wielomianu w poszczególnych sympleksach. |
| fact:at-rat-apl-derham | PASS: nie przypisuje się całkowaniu form ścisłej multiplikatywności na kołańcuchach; użyto zewnętrznego wyniku o naturalnym ciągu quasi-izomorfizmów. |
| def:at-rat-minimal | PASS: warunek V^{<2}=0 jest potrzebny dla argumentu o niższych stopniach; w stopniu 2 koróżniczka znika. Nie zakłada się skończonej bazy ani nie wykorzystuje późniejszego twierdzenia o istnieniu. |

Bilans: 12 jednostek odczytanych, 11 przyjętych sceptycznie, 1 skorygowana (lem:at-rat-coho-product). Spośród 4 dowodów trzy jednostki przyjęte sceptycznie, czwarty dowód zachowany bez zmian, ale jego twierdzenie wymaga lokalnej rewalidacji. Obie stabilizacje: historycznie 29/29, obecnie 28/29 jednostek aktualnych; sekcje 6/7 w pełni aktualne. Odbiór sceptyczny: 11/29 jednostek, 2/7 całych sekcji (1 i 3). Sekcja 2 czeka na lokalne 2+1 jednego lematu; nie powtarzać innych jednostek. Wszystkie 43 etykiety, 13 dowodów, 7 przykładów i odsyłacze zachowane; środowiska poprawnie zagnieżdżone. Przykłady 1+1, E3/DG-01, integracja, CI/PDF i globalny audyt zależności pozostają otwarte.

Następnie: lokalna pierwsza stabilizacja skorygowanego lematu (potem druga i sceptyczny odbiór), przed kontynuacją sceptycznego odczytu sekcji 4–5.
