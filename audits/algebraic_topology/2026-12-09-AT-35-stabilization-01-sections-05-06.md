# AT-35 — pierwsza stabilizacja teorii sekcji 5–6 i czysty odczyt U30/U33

Data: 09.12.2026. Baza 727d24be79424be5882bc356f5902a00e92291bb, blob kandydata ecb04e2241a3c24d54dacb28d0ceff7b9142679a (wejście i wyjście). Źródło niezmienione. Porównanie sekcji 5–6 z blobem audytu naprawczego a7226647ba0509b4240f19b6180b0d20bba211ef: identyczne bajtowo. Nie otwierano zaliczonych jednostek sekcji 1–4 ani przykładów.

| Jednostka | R3 | S3 | Dowód kontroli |
|---|---|---|---|
| U30 | PASS | PASS | Dziedzina i przeciwdziedzina CGWH; k-przekątna i ciągłość pary odwzorowań. Domknięta podprzestrzeń dziedziczy słabą własność Hausdorffa; ograniczenie testu zwartego do przeciwobrazu domkniętej podprzestrzeni jest testem zwartym. Punkty stałe są przecięciem zbiorów równości działania elementów i identyczności. |
| U33 | PASS | PASS | K ustalone, H,L,J związane; prekompozycja na wolnych generatorach i zgodność typów, łączność i identyczność. |
| U35 | PASS | PASS | Różniczka zwykłego kompleksu komórkowego z ciągu pary, przypadek n=0 i dokładność w n>=2. AT-05 ograniczone do skończonych CW; rozszerzenie z AT-06. |
| U36 | PASS | PASS | Punkty stałe szkieletów, morfizm par i kontrawariancja, naturalność łączących i różniczka zerowa na stopniach niedodatnich. |
| U37 | PASS | PASS | Każdy względny cykl i świadectwo relacji leżą w skończonej parze przez zwartość; zgodność baz, także n=0; orientacja dysku nie zmienia się przy działaniu na warstwach; naturalność przez składanie morfizmów orbit. |
| U38 | PASS | PASS | Relacje tensorowe w dwóch właściwych sumandach, naturalność obu transformacji zachowuje relacje, addytywność i funktorialność. |
| U39 | PASS | PASS | Biliniowość i wolność na morfizmach; relacje złożenia, odwrotność z identycznością i relacją dla u; naturalność względem N. |
| U40 | PASS | PASS | Typy obu różniczek, zerowe stopnie ujemne, kwadraty zerowe i zawieranie obrazów w jądrach. |
| U41 | PASS | PASS | Tensor rozdziela sumy proste i relacje o skończonym nośniku; Nat z sumy prostej daje iloczyn (także nieskończony); Yoneda i tensor reprezentowalny. |
| U42 | PASS | PASS | Homologia par daje transformację kompleksów. Operator pryzmatu ze znakiem (-1)^n: boki znoszą się z wyrazem K_{n-1} d, pozostaje różnica końców; naturalność na punktach stałych z trywialnej współrzędnej I. Przybliżenia względne końców zapewniają niezależność wyboru, składanie i Whitehead dają niezmienniczość. |
| U45 | PASS | PASS | Zbiór klas, relacje sum rozłącznych i pustego zbioru; mnożenie schodzi w obu argumentach, łączność, przemienność, jedynka. |
| U46 | PASS | PASS | Klasy sprzężoności stabilizatorów klasyfikują orbity; dwa odwrotne homomorfizmy przez liczności orbit i rozkład. |
| U47 | PASS | PASS | Punkty stałe zachowują sumę rozłączną i iloczyn; porządek według liczności daje górnotrójkątną macierz, przekątna liczność N_H(K)/K jest dodatnia; iniekcja całkowita i izomorfizm Q-algebr. |
| U49 | PASS | PASS | Dwa funktory ze wspólnymi wartościami, addytywność, izomorfizmy i aksjomat produktu włóknistego z właściwymi typami. |
| U50 | PASS | PASS | Rzuty i kierunki restrykcji/transferu; gamma_g dobrze określona i odwracalna; c_g c_h=c_{gh} z prawidłowym porządkiem. |
| U51 | PASS | PASS | Normalizacja punktu pary, stabilizator J_h, bijekcja orbit; drugi rzut przez gamma_{h^{-1}}, więc c_h r_{I_h}^L; addytywność i aksjomat produktu włóknistego dają wzór. |

Odczyt: 2/2 jednostek po poprawkach i 14/14 nowych jednostek teoretycznych (6/6 dowodów sekcji 5–6), bez kolejnych napraw. Pierwsza stabilizacja teorii 45/64 (70,3125%), sekcje 1–6. U43/U44/U48/U52 to przykłady, odrębna ścieżka 1+1; zachowano dowody rachunkowe z audytu naprawczego.

Zależności: ponownie odczytano AT-05 (42ddcff91f02a599ad1d6c18f847254cea8a827f), AT-06 (e4e8fee73a5edffeaa50fbe308e8e6fb59e60416), AA-03 (11b4178f0c6a9959a97d7f23799c1a45c0f58a95); AT-34 (c40d47af6909530992eb90251f72a8f6949217b8) potwierdzono obie etykiety, dotyczą przykładów. Wszystkie 7 różnych zewnętrznych celów sekcji 5–6 obecne. U42 opiera się na rozpisanym dowodzie i wcześniej sprawdzonym względnym przybliżeniu komórkowym May I.3.4; pełny odczyt May I.4 pozostaje otwarty (nie deklaruje się nowej weryfikacji źródłowej tego paragrafu). Pełny skan archiwów otwarty.

Kontrola statyczna wykonana na źródle: 7 sekcji, 64 unikalne etykiety, brak nierozwiązanych lokalnych ref/eqref, zrównoważone środowiska; sekcje 5–6: 6 dowodów i 4 przykłady. Bez checkoutu, wykonawczego P2, CI/PDF, aktywacji i formalnych awansów. Następnie pierwsza stabilizacja sekcji 7 (U53–U71), potem druga stabilizacja teorii.
