# AZ1-03 — drugi czysty odczyt zmienionej teorii

Wejście f3b20940731ae737f9f8277af99bf91e89425ff6. Źródło drafts/pl/complex_analysis_i/03-zespolone-funkcje-elementarne.tex fd13d048fb4b02671de502a11d63c3d855d746af, bez zmian. ITER6 fa54776bfd3f24057870474cfd83c2dfcd9e5a81. AM1-19 86d78d009448c7fd734a7bd1c85c22112aa5c95a, AM2-11 e44d2457e289f3ddaf34a90d937859e61bdc5c70, AZ1-02 20a2b0cdca7c0addfdadcc11afd6a10fa4ae950c, AM2-15 f9998fe334be269035fc0f8191961516a7693aa9 — wszystkie zgodne z poprzednim odbiorem. AGENTS b9180ceb9c8dbc8140749b6c7837749ba1759d59, DK-01 329d00592860053eb14f36216587bfab39434ab5, DG-01 d29b6d25830368620e2779e0f0fdc0c4eae4e36c.

Pierwszy odczyt domknięty w targeted-stabilization-01. Teraz odrębny odczyt w odwrotnej kolejności zmienionych jednostek i kontekstów. Nie powtarzano 11 dowodów historycznie odebranych, których niezmienność matematyczną udokumentowano w stabilization-01.

| Jednostka (numer środowiska) | Kontrola w drugim odczycie | R3 | S3 |
|---|---|---|---|
| 41 | E∩R=(-1,1), F∩R=R; właściwe rzeczywiste odwrotności, arcoth: dziedzina 1/z∈E, z≠0, niezerowe tanh; znak pochodnej | PASS | PASS |
| 39 | G otwarty, z±1∈D, dodatnia rzeczywista arcosh dla z>1, mianownik niezerowy | PASS | PASS |
| 36 | E,F otwarte; B zawarte w obu, rozszerzenie tych samych wzorów; pasy dla sin i sinh obrócone o i | PASS | PASS |
| 35 | J określona na otwartym W zawierającym z0; z0²=1 lub -1, wszystkie trzy postacie kwadratu pochodnej dają zero; f∘J=id_W sprzeczne z tym w z0 | PASS | PASS |
| 34 | 1±z² w prawej półpłaszczyźnie, Re Q>sqrt(3)/2, pozostałe argumenty log mają Re>0; e^{2iT}, e^{2V} spełniają warunki rozwiązania; u⁻¹ w obu równaniach kwadratowych i pochodne bez dzielenia przez zero; gałęzie cot/coth mają naturalne dziedziny | PASS | PASS |
| 33 | Dziedzina B, normalizacje, cztery pochodne, konstrukcja pozostałych gałęzi | PASS | PASS |
| 31 | Wykluczone wartości ±i, ±1 oraz odpowiednie dziedziny i zakres logarytmów | PASS | PASS |
| 29 | Dowolne z, niezerowy u, oba znaki obejmują cały zbiór rozwiązań również przy pierwiastku podwójnym | PASS | PASS |
| 27 | n całkowite ≥2; R z C bez zera do C; kwantyfikator po wszystkich z | PASS | PASS |
| 25 | p,q∈Z, q≥1, gcd=1, α=0 wymusza q=1; wartości przy k-l≠0 równe tylko dla wymiernego α | PASS | PASS |
| 24 | Kontrprzykład dotyczy ustalonego wyboru wartości głównych, wszystkie użyte argumenty należą do D; szczegółowy odbiór przykładu w osobnym raporcie | PASS | PASS |
| 22 | Dla dowolnego z∈U: e^{L(z)}=z≠0; złożenie z exp na C; przesunięcie L zachowuje ciągłość i wykładniczą; w drugiej części z dowolne niezerowe, niezależne od U; exp(2πiα)=1 iff α∈Z | PASS | PASS |
| 21 | U otwarty, L gałąź, α,β∈C; iloczyn i pochodna określone na U; przesunięta gałąź i osobny kwantyfikator z≠0 | PASS | PASS |
| 20 | Wartości P niezerowe, zbiór wszystkich wartości niezależny od w przez przesunięcie całkowitych indeksów, przypadek α=0 | PASS | PASS |
| 17 | Dθ, Sθ, Lθ z poprzednich ustaleń; granice po rzeczywistym y dla r>0, przedłużenie w zerze wykluczone | PASS | PASS |
| 14 | Spójny i niepusty U, stała całkowita; przesunięcie D, brak gałęzi globalnej | PASS | PASS |
| 12 | Gałąź na otwartym zbiorze bez zera, punktowa pochodna 1/z | PASS | PASS |
| 10 | Warunek Im L(z)∈(-π,π), r+x>0, Arg o poprawnym zakresie | PASS | PASS |
| 9 | Dziedzina U otwarta bez zera, ciągłość, równanie exp∘L=id_U | PASS | PASS |
| 7 | Zera z kryterium włókien exp, mianowniki niezerowe na otwartych dziedzinach; znaki pochodnych tan,cot,tanh,coth oraz hipotezy reguły ilorazu | PASS | PASS |
| 6 | Zera przyporządkowane w kolejności funkcji, pochodne ilorazowe na naturalnych dziedzinach | PASS | PASS |
| 4 | Niezmienione sformułowanie: szeregi o promieniu ∞ i wzory dla z,w∈C; kontekst rozszerzonych funkcji zgodny | PASS | PASS |
| 3 | Funkcje całkowite na C; dziedziny czterech ilorazów wykluczają zera mianowników | PASS | PASS |
| 2 | Przeniesiony argument promienia z AM1, różniczkowanie na C według AM2, wykładnicza niezerowa; reprezentacja v, okresy i oba kierunki równoważności | PASS | PASS |
| 1 | exp na C, pochodna, obraz bez zera i włókna dla wszystkich z,w | PASS | PASS |

Konteksty (R3/S3 osobno): exp/log i argument, przypomnienie szeregu i wzoru Eulera — PASS/PASS; zbiór rozwiązań równania e^w=z i D — PASS/PASS; definicja gałęzi odwrotnej F0:V0→C, A0:U0→V0 i jej punktowy warunek — PASS/PASS; Q:D→C, Q²=v, Re Q>0 i holomorficzność — PASS/PASS. Nie pojawia się zależność od późniejszych twierdzeń całkowych. Wstępne odsyłacze i kontekst z poprzedniego rozdziału zachowane.

Wynik: 21/21 sformułowań/uwag teorii oraz 4/4 zmienionych dowodów po dwóch czystych odczytach; pozostałych 11 dowodów zachowuje historyczne 2/2 na udokumentowanej równoważności. Nie nadawano sceptycznego potwierdzenia. Przykłady osobno w examples-stabilization-01. Statyka na bieżącym źródle: 21 unikatowych etykiet, 20 lokalnych wystąpień wszystkie z celami, 29 kwalifikowanych, środowiska zbilansowane. Wykonano odczyt ręczny i prostą kontrolę statyczną; brak wykonawczego CLI pilotażu i pełnego resolvera. Bez CI/PDF, zmian źródła, rejestrów i formalnego DK-01/E3/DG-01.

Następnie odrębny sceptyczny odbiór zmienionej teorii i kontrola brakującego pokrycia przykładów; następnie przygotowanie integracji z rozliczeniem właściciela etykiet i historycznych aliasów.
