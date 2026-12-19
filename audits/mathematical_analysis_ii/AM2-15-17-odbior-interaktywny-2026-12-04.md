# AM2-15–17 — częściowy odbiór interaktywny (04.12.2026)

Odtworzono cztery listingi lokalnie z asercjami, pomijając fig.show(). Python z Plotly 6.5.2. Testy Chromium headless/Playwright.

| Rozdział | HTML | Wynik generowania | Numeryka |
|---|---|---|---|
| AM2-15 | am2_13_frechet.html | PASS | PASS |
| AM2-15 | am2_15_tangent_plane.html | PASS | PASS |
| AM2-16 | am2_14_remainder.html | PASS | PASS |
| AM2-17 | am2_15_mixed.html | PASS | PASS |

AM2-15: iloraz reszty na obu gałęziach y=x² wynosi 1/(2 sqrt(1+x²)); jedyny NaN w początku, pozostałe wartości od 0 do 1/2. Sprawdzono 441 par parametrów (a,b) płaszczyzny stycznej: różnica między paraboloidą a płaszczyzną to (x-a)²+2(y-b)².

Wykryto błąd obu suwaków: Plotly 6 serializuje tablice NumPy do obiektów binarnych, więc gd.data[0].x.map nie istnieje. Sześć prób przed poprawką zwróciło TypeError. Poprawka: x=X.tolist(), y=Y.tolist() w pierwszym śladzie drugiego listingu AM2-15. Po poprawce sześć programowo emitowanych zdarzeń plotly_sliderchange (a=.7, b=-.4, a=-1, b=1, a=0, b=0) poprawnie aktualizuje punkt styczności, tytuł z gradientem oraz sprawdzaną wartość narożnika siatki płaszczyzny. Nie jest to fizyczny test suwaków z działającą sceną 3D.

AM2-16: na siatce sprawdzono 0 <= x²+2y² <= 2(x²+y²), różnica ograniczenia i reszty wynosi x². AM2-17: skończoność wartości, antysymetria przy zamianie x,y, zera na osiach oraz numeryczne ilorazy dla obu pochodnych mieszanych dają odpowiednio +1 i -1.

Wszystkie cztery dokumenty inicjalizują Plotly (3,3,2,1 śladów), brak pageerror po poprawce. WebGL niedostępny w środowisku testowym mimo flag SwiftShader, pełne renderowanie i integracja czytnika pozostają otwarte.

Poprawka źródłowa: commit 170d980952eea9752a0a907f5b02a1334b5d53aa; AM2-15 blob 3c120e15c80c918a43110d6079cd693308ae87ff -> b09ea5a0b87491b85561ab74c8001b603dc26def. Jedyna zmiana to konwersja siatki do list Pythona, bez zmiany matematyki, etykiet, odsyłaczy i treści pozostałych przykładów. Dotychczasowy audyt matematyczny zachowuje wartość merytoryczną; wcześniejszy CI/PDF dotyczy starego blobu. W rejestrze przykładów zależności AM2-07,16,17,18 wskazują na zmienione źródło; sprawdzenie różnicy pozwala uzgodnić zależności merytorycznie bez ponownego audytu dowodów. Nowy CI/PDF dla zmienionego źródła i techniczna weryfikacja zależności pozostają otwarte. Nie nadawano E3.
