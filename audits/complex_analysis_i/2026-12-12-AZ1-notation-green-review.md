# AZ I — raport celowany: funkcje charakterystyczne, subharmoniczność, funkcja Greena

12.12.2026. Przypięte wejście b60e7277ddb0d75e6e5ed6ce77d648fe4cae8902, gałąź az1-integration-2026-12-08. Przeszukano 27/27 aktywnych plików TeX AZ I pod kątem słów oraz typowych oznaczeń funkcji charakterystycznych; odczytano konteksty znalezionych wystąpień. Sprawdzono definicje i odpowiednie wzory w AZ1-21–23, konwencję ME-06 i definicję PDE-03. Jest to kontrola celowana, nie nowy audyt całego skryptu ani pełny skan archiwów, preambuł i całej biblioteki.

## N1. Funkcje charakterystyczne — niespójność notacyjna

Decyzja użytkownika: funkcja charakterystyczna zbioru A ⊆ X to χ_A:X→{0,1}, równa 1 na A i 0 poza A; termin „funkcja charakterystyczna”, nie „indykator”. W ME-06 (okolice w. 715) jest już χ_{A_j}. Nie znaleziono słowa „indykator” w 27 sprawdzonych aktywnych plikach.

- AZ1-12, blob b36432428a832c79b121b0cf027ebef1f5b462b7, w. 1247–1248: dwa wystąpienia 1_K, w tym wprost zdefiniowana funkcja charakterystyczna. Zmienić oba na χ_K; przy mnożeniu przez f_y zachować jawne przedłużenie zerowe poza K (nie mnożyć formalnie przez nieokreśloną pochodną).
- AZ1-23, blob 79c5163c512465e841a72e1fbdaa3bdf4dc3724f, w. 758–967: 12 wystąpień \mathbf 1_X (z odpowiednimi indeksami). Zdefiniowano tam funkcję stałą 1 na jej dziedzinie, nie wskaźnik dowolnego podzbioru. Notacja jest matematycznie poprawna, ale funkcja stała 1 na X jest χ_X względem X; dla jednolitości zastąpić symbolem χ_X z jawną dziedziną X, a analogicznie dla K i domknięcia U. Nie mylić χ_K:K→{0,1} ze wskaźnikiem brzegu K na domknięciu U.
- AZ1-22, w. 1569–1575, oraz AZ1-23, w. 963–965: już poprawne χ_B i χ_F.
- AZ1-04 używa χ_0, χ_∞ i χ_j dla map sfery Riemanna; to inne obiekty, nie funkcje charakterystyczne. Nie zmieniać mechanicznie.

## N2. Subharmoniczność — PASS matematyczny, ujednolicenie zapisu

AZ1-21, blob 989ee77f4feaa99b345173c047a2871ef1a37d2b, w. 87–103: u:U→[-∞,+∞). Jest to dokładnie R∪{−∞}. Wartość +∞ jest wykluczona. Warunki: półciągłość z góry, nieidentyczność z −∞ na każdej składowej spójnej, lokalna nierówność średniej okręgowej. W pomocniczej klasie jawnie dopuszcza się funkcje identycznie −∞. Zalecenie redakcyjne: R∪{−∞} przy definiowaniu funkcji i analogicznie dla potencjału AZ1-22 (w. 358–368); nie zastępować mechanicznie wszystkich przedziałów rozszerzonych używanych do innych celów.

## N3. Funkcja Greena — PASS matematyczny, różnica konwencji znakowej

AZ1-22, w. 938–1000, i AZ1-23, w. 1161–1225, przyjmują funkcję Greena dla operatora −Δ. PDE-03, blob 2312e3e42efd784285c58712f17341ed886f5893, w. 721–744, potwierdza normalizację −ΔG=δ_w. W dwóch wymiarach Φ(z)=−(2π)^{-1} log|z| poza zerem. Dla dysku jednostkowego G(z,w)=(2π)^{-1}log(|1−bar(w)z|/|z−w|), G(w,w)=+∞. Jest dodatnia we wnętrzu poza biegunem, zerowa na brzegu i superharmoniczna względem zmiennej z. Ujemna konwencja analizy zespolonej g(z,w)=−2πG(z,w) ma wartości w R∪{−∞}, biegun −∞, Δg=2πδ_w i jest subharmoniczna. Dla obu konwencji funkcje są harmoniczne poza biegunem.

W AZ1-23 G:domknięcie U→R∪{+∞} jest poprawne; twierdzenie o dodatniości pozwala po jego dowodzie zawęzić rzeczywisty zakres do [0,+∞], a na U do (0,+∞]. Wartość w biegunie można zmienić na zero wyłącznie dla reprezentanta modulo miarę Lebesgue'a/dystrybucji; nie wolno tego robić w całce względem dowolnej miary, np. z atomem w biegunie. Zalecenie: jawnie objaśnić obie konwencje przy pierwszym użyciu funkcji Greena, nie odwracać znaku globalnie (zmieniłoby wzory Greena, miarę harmoniczną i odsyłacze PDE). AZ1-22 potencjał P_μ=∫log|z−w|dμ(w) ma przeciwną konwencję jądra i dopuszcza −∞; przyszła energia AZ1-24 z jądrem log(1/|z−w|) wymaga jawnego związku −P_μ.

## Decyzja procesowa

Raport diagnostyczny, bez edycji źródeł, bez awansowania lub zerowania audytów. Do wykonania celowana korekta N1 i ujednolicenie N2/N3 w zakresie zatwierdzonym przez użytkownika; zachować etykiety, udokumentować różnice blobów, rewalidować tylko zmienione sformułowania i technicznie dotknięte wejścia. Globalny standard oznaczenia χ_A przekazać koordynatorowi; nie modyfikowano pozostałych skryptów ani ITER6.
