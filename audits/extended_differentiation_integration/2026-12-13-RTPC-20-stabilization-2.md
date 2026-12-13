# RTPC-20 — odbiór delt i druga stabilizacja (13.12.2026)

Baza f27ce5a4ed37ae476fc358e102a64974418aaa4c, źródło a714c6d9618d9ee7cbe2677e0b4502c53abd27f0. Bez zmian źródła. AGENTS i standardy DG-01, DK-01, E3, CI, terminologia odczytane. Przydział według stabilization-1.md. Wszystkie 12 zależności zgodne z wcześniejszymi dowodami: AM1-22 7144941f847ae2510419857f52b5ae1d08f55477, AM1-29 c690b2584807b5334879c991ad420415ebd14230, AM1-30 18657333469cfc952e6b459c653db0bad836dc40; AM2-16 8616b2a5f08b3069255c4002af7d06c8ef7041bf, AM2-19 c016a7c4af92e562c6342eb07da4f1d85dc66d78, AM2-35 b8c84a3e028fb7c30ce85930f621a234f9e65851; FA-06 4979dd42f42c84bc97491a79baff40933fc080a5; RTPC-04 9341c0b1629f30630e736782dd10edd5a5bb6bdc, RTPC-17 72208e8feab3dc4efc91b63307376c4ea37b93b6, RTPC-18 4ad7eaa5f0f741afe90a6b6664eb8477e5ce49df, RTPC-19 9c878afbe70cc4627ebc060a180fc1e88970bf43, RTPC-22 94417400b0fcad227a04be0c1ed4be4e743748a7. 21 etykiet, 51/51 wystąpień ref/atlasref z potwierdzonymi celami źródłowymi (nie produkcyjny resolver). Brak podwójnych przedrostków R i brak zwykłych całek oznaczonych bez przedrostka według sprawdzonego wzorca.

## Odbiór 18 korekt i pierwsza stabilizacja

Odczyt aktualnego rozdziału: wszystkie delty poprawne. Definicja pierwotnej: jawne t,h i odsyłacz Frécheta; signed-accumulation: monotoniczność z Lagrange'a oraz pojedynczy przedrostek R; Newton–Leibniz: odmiana gramatyczna bez zmiany hipotez. Operator: granica punktowa, epsilon/2 wspólne dla t, zupełność, przeciwdziedzina V, liniowość. Volterra: potęga zerowa, norma całki przez całkę normy, x=a. Dwuliniowa reguła na (a,b), ciągłość na końcach, prawidłowe typy. Podstawienie: otwarta dziedzina reguły łańcuchowej, całkowalność i orientacja. Przykład niemonotoniczny: sprawdzona pochodna; scope: przeniesienie całki skalarnej przez ciągły operator. Wszystkie 18 partii bez kolejnej korekty. Pierwsza stabilizacja teorii 12/12, pierwszy odbiór przykładów 8/8.

## Druga stabilizacja

Pełny odczyt aktualnego źródła objął siedem jednostek mających wcześniej czysty pierwszy odbiór. Dla pięciu jednostek po poprawkach wykonano następny odrębny odczyt ich aktualnych pełnych sformułowań, dowodów i kontekstu. Nie powtarzano rachunków przykładów.

| Jednostka | R3 | S3 | Wynik drugiego odczytu |
|---|---|---|---|
| ma2:def:vector-primitive | PASS | PASS | Pochodna rzeczywistej zmiennej, równoważność Frécheta, ciągłość h→hv i izometryczna identyfikacja; zespolone skalary na przestrzeni operatorów nie zmieniają rzeczywistej dziedziny. |
| ma2:prop:primitive-uniqueness | PASS | PASS | Dowolne s<t w J, ciągłość na odcinku i różniczkowalność we wnętrzu, M=0, normalizacja c=v-F(t0); stałe na składowych. |
| ma2:lem:primitive-cauchy | PASS | PASS | Obie implikacje, zbieżny ciąg sum przez zupełność, wspólne delta dla wszystkich P i T, epsilon/2. |
| ma2:thm:primitive-subinterval | PASS | PASS | Te same dopełnienia podziałów, zbieżność sum ograniczenia, addytywność i degenerate odcinek, oszacowanie normy i dowolna orientacja. |
| ma2:thm:primitive-ftc | PASS | PASS | Ograniczoność f zapewnia skończoną stałą Lipschitza; różnica z całką stałej, h dodatnie i ujemne, ciągłość względna i jednostronne pochodne. |
| ma2:cor:primitive-exists | PASS | PASS | Całka na zwartym pododcinku J, u<x<w i u<t0<w, F(t0)=v, pochodna ciągła, jednoznaczność. |
| ma2:thm:primitive-newton-leibniz | PASS | PASS | Realifikacja E, całkowalność po funkcjonale, skalarne twierdzenie nie wymaga pochodnych na końcach, Hahn–Banach oddziela d≠0. |
| rtpc:prop:riemann-primitive-characterization | PASS | PASS | Obie implikacje; lokalna całkowalność i dowolne h z x+h∈J, orientacja, warunek średnich zapewnia dokładnie pochodną f. |
| ma2:thm:primitive-operator | PASS | PASS | C i C1 zupełne, jądro ewaluacji, V dobrze określony również na końcach, DV=I i VD=I na C1_a; normy L+1,L,1 z właściwymi normami i funkcjami testowymi, E=0 osobno. |
| rtpc:cor:volterra-iterates | PASS | PASS | Iteracje C^m i zera w a, sklejenie wielomianów do C^m(R,E), zastosowanie Taylora w 0 i 1, afiniczna zmiana zmiennej z czynnikiem (x-a), potęga zerowa, nierówność dla normy całki i dokładna norma L^m/m!. |
| ma2:thm:primitive-parts | PASS | PASS | B ograniczone z dwuliniowości, przypadek argumentu zerowego, realifikacja, reguła na otwartym wnętrzu, ciągłe składniki i Newton–Leibniz, kolejność czynników. |
| ma2:thm:primitive-substitution | PASS | PASS | F istnieje na J; reguła na (a,b), phi nie musi być monotoniczna, całka z ciągłego integrandu, przedział pomiędzy końcami leży w J; odwrócone i równe końce. |

Druga stabilizacja 12/12, bez zmian tekstu. Przykłady 8/8 po pierwszym czystym odbiorze; sceptyczny odbiór pozostaje osobną fazą, jeszcze niezaliczony. Formalne E3/DG-01, CI/PDF i rejestry otwarte. Następnie odrębny sceptyczny odbiór 12 jednostek teorii i 8 przykładów oraz istotnych fragmentów tekstu ciągłego na przypiętym źródle; bez przeliczania odebranych rachunków. Bez wydajnościowych CI.
