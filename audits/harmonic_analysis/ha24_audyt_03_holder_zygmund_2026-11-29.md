# HA-24 — audyt 03: Hölder–Zygmund i przykłady

Przed kontrolą: 9559370264a31e7abbd42248ca95dc63e2f59b0a. Po poprawkach: 94bc3796505b81bf5a0539d8f46f70731759fc3f, 2613 wierszy, 31 etykiet. Commit 6808944dac582628e9d6a728f0200a8026b700c8.

Zakres: dwie ostatnie podsekcje, 2 definicje, 4 dowody (lem:ha-bf-smooth-block, thm:ha-bf-zygmund, thm:ha-bf-holder-noninteger, cor:ha-bf-holder-embedding), uwaga o wykładnikach całkowitych, trzy końcowe przykłady.

- Gładkie reprezentanty bloków: sprawdzono dominację całkowalną dla ilorazów różnicowych jądra, ciągłość pochodnych, zgodność dystrybucyjną, wzór całkowy różnic i oszacowanie minimum. Bez zmian.
- Charakterystyka Zygmunda: kontrola jednostajnej rekonstrukcji dla s>0, rozdziału sumy przy m>s, niskiego bloku, dodatniości mianownika na pierścieniu. Rozwinięto konstrukcję symboli a_l, dodatnie minimum mianownika na zwartym nośniku, punktową tożsamość i rachunek transformaty przesunięcia z liniowym parowaniem. Sprawdzono skalowanie normy L1 jądra, krok h=2^{-j}e_l/4 oraz niezależność m.
- Klasyczny Hölder: rozpisano indukcję różniczkowania szeregu, sprawdzono k=0, oszacowania geometryczne oraz odwrotną inkluzję przez różnice. Zanurzenia: sprawdzono warunek s>d/p oraz przypadek p=∞.
- Uwaga o całkowitym k: podano definicję C_b^{k-1,1} i jawny dowód inkluzji do Λ^k dla k=1 i k≥2, zamiast niejawnego podstawienia α=1.
- ex:ha-bf-mixed-norms: zweryfikowano rozłączność i pokrywanie przedziałów, obie normy, iloraz, p=q, N=1; rozwinięto q=∞. Przykład nie dowodzi ścisłości zanurzeń blokowych i wyraźnie to zastrzega.
- ex:ha-bf-modulated-packet: sprawdzono istnienie i niezerowość funkcji, przesunięcie transformaty, trzy możliwe bloki, oszacowania w obu kierunkach z przypadkami końcowymi. Poprawiono zbyt mocne stwierdzenie „normy rosną” na zbieżność do nieskończoności bez twierdzenia o monotoniczności. Dodano jawne odwołanie do automorfizmu Schwartza.
- ex:ha-bf-zygmund-lacunary: sprawdzono jednostajną zbieżność, różnice rzędu k+1, obie sumy geometryczne, fazę po k−1 różniczkowaniach i pochodne względem pozostałych współrzędnych. Rozpisano oszacowanie sin t≥t/2. Sprawdzono ogon, t_n→0 i brak lokalnego warunku Lipschitza dla każdego k≥1.

Pierwszy szczegółowy audyt całego rozdziału: 21 dowodów, 5 definicji, 4 przykłady (przesunięcie skali w audycie 02), uwagi i rachunki w tekście. Struktura i 31 etykiet PASS. Nie poszerzano zakresu. Pozostały niezależny odczyt wszystkich dowodów i przykładów na aktualnym blobie, walidacja odsyłaczy, kompilacja, inspekcja PDF, stabilizacja i aktywacja. Nie przyznano E3 ani pełnego odbioru.
