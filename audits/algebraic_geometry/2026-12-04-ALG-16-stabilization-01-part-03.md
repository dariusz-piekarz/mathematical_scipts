# ALG-16 — pierwszy odczyt stabilizacyjny, część 3 (sekcje 9–12)

Data: 2026-12-04. Szkic: drafts/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex.

## Zakres
9 dowodów, 4 przykłady, definicje i argumenty poza blokami proof.

- Morfizmy zadane przez sekcje: lokalne ilorazy, sklejanie także na nieafinicznych otwartych, zgodność generatorów oraz jednoznaczność. Przykład snopa trywialnego i morfizmu zadanego przez x^2,y^2 poprawny w każdej charakterystyce.
- Segre i obfitość: surjektywność na mapach, zamknięty wykres, zgodność obrazów odwrotnych i tensorowania; przejście po klasach reszt modulo e, wszystkie cztery implikacje oraz znikanie wyższej kohomologii; własności potęg i iloczynów. Sprawdzone d<0, d=0, d>0 i osobny przypadek P^0.
- Kryterium rozdzielania punktów i kierunków: interpretacja ewaluacji, właściwość morfizmu, skończoność poprzez ominięcie włókna hiperpłaszczyzną i skończoność sekcji globalnych nad bazą afiniczną. Algebra włókna, jądro różniczki, dwa zastosowania Nakayamy. Dowód działa bez zredukowania i gładkości, przy algebraicznie domkniętym ciele. Przykład t -> (t^2,t^3) poprawny także w charakterystykach 2 i 3.
- Kryterium kohomologiczne: kompleks Koszula nie musi pozostać dokładny po tensorowaniu; homotopia poza punktem, acykliczność snopów homologii, ciąg injekcji, ewaluacja i wierna zmiana ciała. Znikanie wyłącznie dla snopa strukturalnego nie wystarcza.

## Poprawki
Commit bb3df30d31055517b9ae05424cbf60a9b2411673, blob 928c34f421bf42abe2dbaf510cc4541df47d5adb (wcześniej a9a6937452ddd225c94cb67760b3cbf5ee619164).
16 lokalnych zmian: szczegóły konstrukcji morfizmu do schematu afinicznego, próg obfitości, definicja różniczki i włókna, uzasadnienie gęstości punktów zamkniętych, jawny iloraz kostyczny włókna, tożsamość homotopii Koszula, kwalifikacja odsyłaczy i drobne korekty redakcyjne.
Zweryfikowane źródła:
- ALG-12 (af684ec0835a528e895e07805d4a25257a7bdb53): ga:thm:projective-proper, w tym rozdzieloność przestrzeni rzutowej i właściwość nad dowolną bazą.
- ALG-14 (ab1ff035211aaa78c3aa1112b163e39969a8ebaa): ga:cor:serre-projective-scheme; skończoność nad noetherowską bazą afiniczną.
- ALG-01 (686bffdb8beaa1ced08cef374189c581b526ac1c): tw:zariski-lemma.

## Wniosek
Nie wykryto błędnego twierdzenia ani błędnego wyniku przykładu w tym zakresie. Odczyt zawiera poprawki, więc nie jest czysty. Pokrycie pierwszego odczytu: 12/14 sekcji, 32/34 dowodów, 13/14 przykładów. Stabilizacja całego rozdziału 0/2. Bez nowych przykładów, kompilacji, integracji i formalnego nadania E3/DG-01. Następny zakres: sekcje 13–14.
