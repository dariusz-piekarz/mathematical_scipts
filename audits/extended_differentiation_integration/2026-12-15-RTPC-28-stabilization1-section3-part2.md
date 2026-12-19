# RTPC-28 — pierwsza stabilizacja sekcji 3, partia 2 (15.12.2026)

Kontynuacja 2026-12-15-RTPC-28-stabilization1-section3-part1.md. Blob wejściowy i końcowy b3118b954d674197140c7889836bdbc89700bc57 (źródło bez zmian). Zakres: prop:weakstar-primitive-derivative15b, jedno stwierdzenie i jeden dowód.

- Istnienie całki Gelfanda — PASS: mierzalność i całkowalność skalaryzacji z majoranty normy, liniowość i ograniczoność funkcjonału dla każdego zbioru mierzalnego, oszacowanie przyrostu oraz bezwzględna ciągłość w normie.
- Wspólny zbiór wyjątkowy — PASS: przeliczalny gęsty ciąg w domkniętej kuli Y, mierzalność normy przez supremum, przeliczalna suma zbiorów wyjątkowych dla skalarnych pochodnych, punktów niebędących punktami Lebesgue'a g i naruszeń majoranty. Zbiór N jest niezależny od późniejszego wyboru y. Oszacowanie ilorazów różnicowych przez jednostronną średnią g jest poprawne dla obu znaków przyrostu; średnia dąży do skończonego g(t). Argument epsilonowy z gęstości i skalowania daje zbieżność wszystkich ewaluacji w tym samym punkcie, również gdy g(t)=0.
- Dunford i Pettis — PASS: zastosowanie z Y=X' i h=J_X∘f jest zgodne z hipotezami o ośrodkowości, mierzalności i majorancie. Identyczność całek Gelfanda i Dunforda jako elementów X'' oraz D=J_X∘P w przypadku Pettisa. Izometryczność zanurzenia przenosi bezwzględną ciągłość normową, a wspólny zbiór N_f daje odpowiednio pochodną słabą z gwiazdką i słabą. Nie wymaga się równości N i N_f ani RNP.

Sprawdzono cztery zależności używane niejawnie w dowodzie, bez ponawiania poprzedniej partii: definicje Dunforda, Pettisa i Gelfanda z RTPC-24/25/26 (bloby 46d373f8d6d110f224173456cf8a666173ca177d, 88cbd3ebd86ad248036ba46e53c5c93a6ec53868, e1ffa1d80de8b2ad35a55ed10821a7b672377bc7), skalarne twierdzenie Newtona–Leibniza z RTPC-03 (8e17a40b15e2d5a461a8f089388c51553dfbc8e2); jednostronny wariant twierdzenia o punktach Lebesgue'a jest rozliczony w odebranej już partii 1 sekcji 2. Brak nowych jawnych odsyłaczy ref w jednostce. Bez pełnego resolvera i CI/PDF.

Stan: audyt naprawczy 36/36 jednostek, 27/27 dowodów, 5/5 przykładów. Pierwsza stabilizacja 23/36 jednostek, 17/27 dowodów, 5/5 przykładów. Partia 2 sekcji 3 PASS bez zmian. Globalna stabilizacja 0/2, DG-01 in_progress, E0.

**RTPC-28 — Następnie:** pierwsza stabilizacja sekcji 3, partia 3 — reprezentacja słaba z gwiazdką krzywej bezwzględnie ciągłej, jednoznaczność i dokładny wzór na wariację. Jedno twierdzenie i jeden dowód. Bez ponawiania partii 1–2.
