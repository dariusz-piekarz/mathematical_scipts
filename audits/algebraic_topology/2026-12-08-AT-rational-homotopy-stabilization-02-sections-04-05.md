# AT — wymierna teoria homotopii: druga stabilizacja, sekcje 4–5

08.12.2026. Blob fdafd3cf04defd36a0b08174e290b512e2773c23, identyczny z wersją odebraną w pierwszej stabilizacji sekcji 4–5. Drugi odczyt teorii, bez zmian TeX. Przykłady 1+1 odbierane osobno.

| Jednostka | Wynik drugiego odczytu |
|---|---|
| thm:at-rat-minimal-existence | PASS: dla n=2 stara algebra Q, brak niezerowych z_k stopnia 3; dopełnienie obrazu w H^n wykorzystuje indukcyjną iniekcję; nowe monomiany poza samymi generatorami mają stopień ≥n+2; zabicie jądra H^{n+1} nie wprowadza cykli w n dzięki niezależności klas z_k. Obraz d w stopniu n+1 i indukowana iniekcja poprawne. Skończoność generatorów wynika ze skończoności H^n(A) i przestrzeni monomianów M_{n-1}^{n+1}; granica rosnąca stabilizuje każdy stopień. |
| cor:at-rat-space-model | PASS: spójność i Hurewicz, znikanie Tor dla H_0, współczynniki uniwersalne nad Q, skończony typ. |
| thm:at-rat-minimal-rigidity | PASS: podalgebry na niższych stopniach są zachowane; M^{n-1} i składowa liniowa w M^n dają dobre określenie ciągu. Sprawdzono cztery miejsca dokładności (bez twierdzenia o surjekcji ostatniej strzałki), naturalność delta modulo kobrzeg, oba skrajne izomorfizmy krótkiego ciągu, iniekcję i surjekcję f_n, wzór g(w) oraz fg=gf=id. Nie zakłada się skończonego wymiaru V^n. |
| fact:at-rat-sullivan-comparison | PASS: kierunek reprezentanta f i prekompozycji funkcjonałów, homotopia przez Q[t,dt], skończona wymiarowość dla podwójnego sprzężenia, jednoznaczność i klasyfikacja lokalizacji jako wyniki zewnętrzne, nie wynik samej sztywności. Zachowano odbiór źródłowy FHT z pierwszej stabilizacji; nie deklaruje się ponownego odczytu publikacji. |
| lem:at-rat-power-model | PASS: p parzyste i r≥2, w tym p=r=2, rp−1>p; d²=0; d(x^ky)=x^{k+r}; brak dzielników zera i obraz d; dobór b z db=a^r, mapowanie do A_PL i izomorfizm baz kohomologii. |
| thm:at-rat-product | PASS: własność uniwersalna i odwrotność mnożenia, cztery znaki Leibniza, znoszenie się wyrazów mieszanych w d². Rozkład kompleksu na kohomologię i kontraktowalny składnik działa także w stopniu 0, kontrakcja tensorowa i zamiana czynników zgodne z d. Naturalność mapy do A_PL, hipotezy Künnetha i skończonego produktu CW. |
| def:at-rat-formality | PASS: ciąg quasi-izomorfizmów w kategorii przemiennych algebr różniczkowych, oba kierunki strzałek. |
| cor:at-rat-examples-formal | PASS: morfizm x→h, y→0 zachowuje relację i koróżniczkę; izomorfizm kohomologii, przypadek punktu, indukcja dla skończonych iloczynów, brak utożsamiania formalności z zerową koróżniczką modelu. |

Dodatkowa kontrola obliczeniowa w JavaScript: 64 porównania wykładników znaków Leibniza (4 składniki × 16 kombinacji parzystości), 12 porównań dotyczących kontrakcji i zamiany czynników (4 kombinacje stopni × 3), zero rozbieżności modulo 2. Kontrola ręczna d²: wyrazy mieszane mają przeciwne znaki. Odbiory FHT i Hatchera zachowano z wcześniejszych raportów. Nie ponawiano odczytu przykładów ani sekcji 1–3.

Wynik: 8/8 jednostek teorii, 6/6 dowodów, 2/2 sekcji. Pierwsza stabilizacja 7/7, druga 5/7, sceptyczny odbiór 0/7. Całość: 43 unikalne etykiety, 13 dowodów, 7 przykładów, poprawne zagnieżdżenie środowisk. TeX niezmieniony. E3/DG-01 formalnie otwarte, bez CI, PDF, integracji i pełnej kontroli archiwów. Następnie druga stabilizacja sekcji 6–7.
