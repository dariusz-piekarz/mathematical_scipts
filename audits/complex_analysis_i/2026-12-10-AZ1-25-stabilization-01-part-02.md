# AZ1-25 — pierwsza stabilizacja, partia 2/3 (sekcja 3)

10.12.2026. Wejście f2e75fe9f3eae09eacbbb3c144660fc188a49768; AGENTS 618c1b2f9e100ef6d42383c81d6e18c3a866d656. Przydział AZ I, szkic AZ1-25, plan i raporty. Ponownie pobrano dokumenty §1, DK-01, pilotaż, rejestry i raporty poprzednich odczytów. Odrębny odczyt po naprawach: w. 505–918, blob 8e0d4ffef53e6a087cfc66c2c046a9a17f108344 bez zmian. 10 grup, 5 dowodów.

| Wiersze | Jednostka | R3 | S3 | Kontrola DG-01 |
|---|---|---|---|---|
| 505–544 | Pas i sektor | PASS | PASS | a,b rzeczywiste, a<b; sektor tylko dla szerokości ≤2π, r>0, otwarty przedział argumentów. Przy 2π dokładnie płaszczyzna bez półprostej wraz z zerem, wybór k przez najmniejszą liczbę całkowitą ≥(a−t)/(2π), ścisłość z wykluczenia półprostej. |
| 545–612 | Wykładnicza i logarytm | PASS | PASS | Surjekcja przez log r+it, różnowartościowość przez okresy i ścisłą nierówność różnicy części urojonych nawet przy szerokości 2π. Wniosek o biholomorfizmie na obraz stosowalny do obszaru i różnowartościowej funkcji holomorficznej. L ma wartości w pasie i jest gałęzią w sensie AZ1-03; wzór L'=1/z z pochodnej odwrotności. |
| 613–627 | Pas podstawowy i logarytm główny | PASS | PASS | Przy θ=(a+b)/2 oraz b−a=2π pas i obraz zgodne z AZ1-03; jednoznaczność przeciwobrazu w tym pasie. Log główny na C bez ujemnej półosi z zerem nie jest automatycznie L(a,b). |
| 628–662 | Próg różnowartościowości | PASS | PASS | ε=(b−a−2π)/2>0, oba punkty wewnątrz pasa, odległość 2πi. Dla dowolnego niezerowego z minimalny k ściśle większy od (a−t)/(2π) zapewnia a<t+2πk≤a+2π<b; wyczerpanie C bez zera. |
| 663–765 | Potęgi rzeczywiste | PASS | PASS | λ≠0, c,d rzeczywiste, c<d, L holomorficzna i niezerowy P'=λP/z. Mλ bijekcja pasów także dla λ<0 (odwrócenie nierówności i zamiana końców), d−c=|λ|(b−a). Składanie daje próg i obraz. W przypadku ≤2π odwrotność E(a,b)∘Mλ⁻¹∘L(c,d) ze zgodnymi dziedzinami i gałęziami. |
| 766–783 | Zmiana gałęzi | PASS | PASS | Jawny powrót do hipotez, k całkowity, czynnik exp(2πikλ) modułu 1, nie zmienia różnowartościowości. Wzór na odwrotność wymaga zgodnej gałęzi; nie twierdzimy, że każda zadziała. |
| 784–806 | Półpłaszczyzna i dysk | PASS | PASS | H=Σ(0,π), dodatniość sinusa dla właściwego przedziału modulo 2π, Cayley zgodny z AZ1-04, mianownik nie znika w H. |
| 807–877 | Normalizacja pasów i sektorów | PASS | PASS | μ>0, B(w)=μ(w−ia), nierówności 0<Im B<π, jawna odwrotność i obie tożsamości. F dla każdej dodatniej szerokości pasa; G tylko przy szerokości ≤2π. F⁻¹=B⁻¹∘L(0,π), G⁻¹=E(a,b)∘F⁻¹, poprawne obrazy i dziedziny. |
| 878–910 | Biholomorfizmy na dysk | PASS | PASS | F zawsze, G wyłącznie przy dodatkowej hipotezie. Obraz w H wyklucza −i. Złożenie z Cayleyem daje D bez powielania dowodu AZ1-04. |
| 911–918 | Zakres końcowy | PASS | PASS | Nie utożsamia nieznikania pochodnej z globalną bijekcją; bez nieuzasadnionych twierdzeń o brzegu. |

Bez nowych defektów R3/S3 lub DG-01, bez zmian TeX. Sprawdzono 15/15 lokalnych i 11/11 kwalifikowanych wystąpień odsyłaczy sekcji 3 (7 różnych kwalifikowanych celów). Zagnieżdżenie środowisk całego szkicu poprawne, 23 etykiet niezmienionych. Bloby bezpośrednich zależności: AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2; AZ1-04 059e3ade09bfe6f1c89a98e166491d271a61fd65; lokalne wyniki sekcji 1–2 na tym samym blobie, zgodne z pierwszą partią. Poprzednia kontrola kolizji zachowuje ważność na niezmienionych aktywnych źródłach. Pełne archiwa, produkcyjny resolver, wykonanie testów i CI/PDF otwarte. Bez nowych przykładów, aktywacji, formalnych awansów i zmian ITER6.

Pierwsza stabilizacja narastająco 27/41 grup, 13/15 dowodów, 3/4 sekcji, 918/1304 wierszy; pełne rundy 0/2. Następnie pierwsza stabilizacja 3/3 — sekcja 4 (14 grup, 2 dowody oraz argument niezależności map).
