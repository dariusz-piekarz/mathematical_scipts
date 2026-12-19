# AM2-01, AM2-08, AM2-09 — częściowy odbiór interaktywny (04.12.2026)

Odczytano aktualne listingi z repozytorium i odtworzono ich instrukcje generujące wykresy w lokalnym Pythonie (bez wywołania fig.show(), z dodatkowymi asercjami). Nie jest to test integracji czytnika Atlasu.

| Rozdział | Blob źródłowy | HTML | Wynik generowania |
|---|---|---|---|
| AM2-01 | be60dab9dcee873b96a9b8927abfc8a216c0618a | am2_01_norm_balls.html | PASS |
| AM2-08 | 10d7344d55ab6de4117a21af7d79472ac834a379 | am2_08_peaks.html | PASS |
| AM2-09 | d785519952e7f0f9bfd6059938714aa92bfb5772 | am2_09_sums.html | PASS |

Asercje numeryczne: wierzchołki ośmiościanu i sześcianu mają odpowiednio normy l1 i l-infinity równe 1, wszystkie punkty siatki sfery mają normę euklidesową 1; wszystkie 20 wykresów pików osiąga maksimum 1 i ma wartość 0 w x=0; dla siedmiu indeksów N sprawdzono wzór x-x^(N+1)=(1-x)sum(x^k,k=1..N) na siatce 501 punktów. Wszystkie asercje PASS.

Chromium headless + Playwright: nawigacja file:// zablokowana przez konfigurację środowiska; do testu jednostkowego osadzono własny wygenerowany HTML bezpośrednio w dokumencie. Plotly zainicjalizował odpowiednio 5, 21, 8 śladów i 3, 1, 1 scen. Brak wyjątków pageerror. Wszystkie trzy zrzuty zawierają jednak komunikat „WebGL is not supported by your browser”; próba obrotu myszą nie zmieniła kamery. Renderowanie i interakcja 3D NIEPOTWIERDZONE. Nie jest to dowód usterki źródeł.

Bez zmian TeX. Formalne E3 pozostaje otwarte dla wszystkich trzech rozdziałów. Pozostały test w przeglądarce z działającym WebGL i odbiór integracji w czytniku.
