# TD4-15 — audyt naprawczy, 17.12.2026

Przypięta baza odczytu: `d628902532e83f7e96bbe92c27c716dd3ea8cdd8`; wcześniejszy blob: `a0672b620195005016d713b6d214af1260b094a2`.
Zakres: całość nieaktywnego kandydata, 22 jednostek i 12 środowisk proof, wraz z argumentacją w przykładach. Pierwszy odczyt naprawczy po przygotowaniu. Nie jest to formalne E3, DG-01 ani DK-01; kompilacja i resolver pozostają otwarte. Weryfikacja rachunkowa przykładów dotyczy podanych parametrów, nie klasyfikacji gładkiej wyników.

| Jednostki | Wynik odczytu naprawczego / rozliczenie |
|---|---|
| def:td4-torus-surgery, prop:td4-torus-exists, prop:td4-torus-linear-gluing | Prymitywność w kracie, obie orientacje, współrzędne kolumn, przedłużenie z odbiciem dysku i kołnierze. Uzupełniono jawny homotopijny wzór cofnięcia na zewnętrze. Nie rozszerzać twierdzenia liniowego na wszystkie dyfeomorfizmy bez dowodu. |
| thm:td4-torus-pi1, cor:td4-torus-h1 | Epimorfizm grupy brzegu na grupę nowego otoczenia, jądro generowane przez meridian, obie mapy wypchnięcia. Abelianizacja zachowuje opisaną relację; bez warunku injektywności grupy peryferyjnej. |
| prop:td4-torus-chi-sigma, cor:td4-torus-betti | Addytywność χ, zerowy obraz względnej H² nowej części, zastosowanie Nowikowa tylko do całego brzegu; dla b₂± dodatkowo założona jednospójność obu rozmaitości. Nowikow jest nadal wejściem, nie nowym dowodem. |
| ex:td4-torus-t4, ex:td4-torus-s4 | T⁴: relacja komutatorowa i normalna postać wektora (q,r), przy (1,0,0)/(1,1,0) b₁=4/3 i b₂=6/4. S⁴: meridian generuje przez dualność Aleksandra, korekta obramowania i iloraz Z/pZ; dla p=0 b₂=2, dla p≠0 b₂=0; sfera homologii nie oznacza sfery homotopijnej. |
| def:td4-torus-spin-character, lem:td4-torus-spin-disk, thm:td4-torus-spin | Ustalono monodromię 1=zamiana arkuszy, pełny obrót ramy na meridianie; osobno odwrócenie wektora normalnego i odwrócenie orientacji brzegu. Zmiana struktury o h i warunek j_*v=0/≠0. Zastrzeżenie liniowości; zależność od ogólnej teorii spin. |
| cor:td4-torus-spin-parity | Wu oraz redukcja mod 2: dokładny ciąg współczynników i PD H³≈H₁. Naprawione potencjalnie fałszywe utożsamienie parzystości z spinowością przy 2-torsji. |
| ex:td4-torus-t4-spin, ex:td4-torus-s4-spin | T⁴: q lub r nieparzyste ⇒ wybór struktury; w przeciwnym razie p nieparzyste. S⁴: normalna rura wykładnicza, równoległa S³ poza jej wnętrzem, stabilizowana rama i dwa pełne obroty. Dla (0,1,0)/(0,1,1) ta sama H₁ i b₂=2, przeciwna parzystość; (2,1,1) b₂=0 i w₂≠0. Zgodność z Larson, Prop. 2.2. |
| prop:td4-torus-multiple-fiber | Wolność działania również na z=0, jawny dyfeomorfizm i jego odwrotność lokalna, włókna regularne i m=1, macierz brzegowa det=1, nachylenie mμ−α. Nie obejmuje p=0 ani nieprymitywnej części podłużnej. |
| def:td4-torus-special-neighborhoods, thm:td4-torus-cusp-fishtail | Rozdzielono standardowe otoczenia i wymóg kierunku zanikającego w fishtail. Larson, Thm 2.3–2.4, jako jawne wejście zewnętrzne, bez dopisywania nieudowodnionej wersji globalnej. |
| def:td4-round-2-handle, prop:td4-round-handles-ordinary, prop:td4-torus-round-trace | Właściwe części A/B', produkt uchwytu okręgu z uchwytem dyskowym; indeksy 2 i 3, względna homologia Z w obu stopniach, nie para anulująca się. Skręcenie po kierunku λ jawne, realizacja wyłącznie przy prymitywności (q,r). |
| thm:td4-round-cobordism | Hipotezy: kobordyzm zorientowany, równe χ, przynajmniej jedna rozmaitość jednospójna. Baykur–Sunukjian, Thm 9 i Cor. 10; przytoczone, nie dowiedzione. Brak wniosku h-kobordyzmu. |

Źródła zewnętrzne: [Larson, §2](https://arxiv.org/abs/1502.06834); [Baykur–Sunukjian, §2–3](https://arxiv.org/abs/1009.0514); ogólne twierdzenie Wu, teoria spin oraz addytywność Nowikowa pozostają do przypisania stabilnych odsyłaczy do właścicieli przy aktywacji. Nie uznano, że istniejący materiał ma już odpowiednie formalne pokrycie.

**Kontrola statyczna:** 968 wierszy, 23 różnych etykiet, 14 wystąpień lokalnych odsyłaczy z istniejącymi celami; nawiasy i środowiska zbilansowane. Nie uruchomiono kompilacji, resolvera ani wspólnego CI. 
**Następnie:** pojedynczy wspólny E3/DG-01; potem pojedynczy S3/R3 z udokumentowaniem tekstu ciągłego, techniczny odbiór i aktywacja według planu refaktoru.
