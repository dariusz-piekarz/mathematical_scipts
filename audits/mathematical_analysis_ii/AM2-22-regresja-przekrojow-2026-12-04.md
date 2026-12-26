# AM2-22 — regresja przekrojów powierzchni uwikłanej (04.12.2026)

Na lokalnej rekonstrukcji am2_19_implicit.html odtworzono pojedynczy pageerror „undefined” przy pierwszym wywołaniu Plotly.animate. Pięć programowych przełączeń klatek zmieniało wysokość płaszczyzny i dane przekroju zgodnie z oczekiwaniami, mimo wyjątku. Przyczyny wewnętrznej wyjątku nie ustalono.

Zamiast mechanizmu frames/animate wprowadzono 15 dyskretnych kroków restyle, z zachowaniem tych samych wysokości i współrzędnych pięciu śladów, stałej siatki powierzchni i stanu początkowego h=0. Dotychczasowe animacje i tak miały zerowy czas klatek i przejść. Nie zmieniono geometrii ani matematyki.

Test porównawczy na istniejących danych klatek: 15 kolejnych wysokości i trzy dodatkowe przełączenia (0, dolna, górna granica), 18/18 zgodności wszystkich aktualizowanych współrzędnych z klatkami, zero pageerror. Następnie ponownie wygenerowano lokalną rekonstrukcję listingu z poprawionym mechanizmem (62142 wierzchołków, 124288 trójkątów, 15 kroków; asercje równania powierzchni PASS), i na świeżym HTML powtórzono 18/18 aktualizacji, bez wyjątków. Próba trzech kliknięć w szynę suwaka nie zmieniła aktywnego indeksu ani danych w dostępnym Chromium; fizyczna obsługa suwaka pozostaje NIEPOTWIERDZONA. WebGL niedostępny. Test nie jest odbiorem czytnika Atlasu.

Commit 1205bbbc77c3daed48e512358d6217b187433456; blob AM2-22 86b8e3a8ab04390318c3026aa5146b41b5d79f6d -> 2a6a440241b279ac110f17c30475264045d6b352. Zmiana dotyczy mechanizmu aktualizacji listingu, bez zmiany matematyki, etykiet lub odsyłaczy. Nie powtarzano audytu matematycznego. Aktualny CI i PDF, renderowanie WebGL, rzeczywiste sterowanie suwakiem oraz integracja czytnika pozostają otwarte. Nie nadawano E3.
