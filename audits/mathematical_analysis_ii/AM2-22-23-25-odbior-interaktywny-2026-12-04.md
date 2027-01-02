# AM2-22, AM2-23, AM2-25 — częściowy odbiór interaktywny (04.12.2026)

Odtworzono lokalnie cztery listingi (Plotly 6.5.2) z dodatkowymi asercjami i wykonano testy Chromium/Playwright.

- AM2-22, am2_22_local_implicit.html: generowanie PASS. Dla 37 kątów potwierdzono równanie płaszczyzny stycznej do sfery. Cztery wywołania Plotly.update (0,30,90,180 stopni) aktualizują punkt i normalną zgodnie z oczekiwaniami; brak pageerror.
- AM2-22, am2_19_implicit.html: generowanie PASS. Siatka marching tetrahedra ma 62142 wierzchołki i 124288 trójkątów, skończone współrzędne i poprawne indeksy. Dla wszystkich 15 przekrojów zweryfikowano równanie powierzchni na próbkowanych krzywych. Trzy programowe wywołania Plotly.animate aktualizują wysokość do -sqrt(.12), 0 i +sqrt(.12) oraz dane przekroju 2D (odpowiednio 484,1452,484 elementy). Zarejestrowano jeden pageerror o treści 'undefined'; jego przyczyna nieustalona, pełny odbiór animacji otwarty.
- AM2-23, am2_20_rank.html: generowanie PASS. Dla 21 wartości a sprawdzono rząd macierzy DG_a(0,0): 1 dla a=0, 2 dla a>0. Trzy wywołania Plotly.update (a=0,.5,1) aktualizują pierwszy element siatki y do -.54925,-.87425,-1.19925, zgodnie ze wzorem. Brak pageerror.
- AM2-25, am2_21_tangent.html: odtworzono problem gd.data[0].x.map is not a function przy inicjalizacji i sześciu zdarzeniach input. Poprawka x=X.tolist(), y=Y.tolist() w pierwszym śladzie. Po poprawce sześć zdarzeń input bez pageerror (a=.7,b=-.4,s=-1,a=-1,b=1,s=1). Końcowy punkt (-1,1,2), jednostkowa normalna (2/3,-2/3,1/3) i wartość płaszczyzny w narożniku (-1.5,-1.5) równa -2 zgodne z wzorami. Test lokalnego odtworzenia listingu z równoważnym kodem i uproszczonym napisem orientacji.

Commit poprawki AM2-25: 90f89a5bdcf21f75321538e1b481b5372f116cb6. Blob 0874a534446cb9ea59a940c774ec4bdeb78fa5e4 -> 91d0577b9fe34c5626593f3d378f7225aeb2d0c3. Zmiana wyłącznie w serializacji współrzędnych; treść matematyczna i odsyłacze bez zmian. Wymagany aktualny CI i PDF.

WebGL niedostępny dla wszystkich testów przeglądarkowych. Nie potwierdzono fizycznej obsługi kontrolek, pełnego renderowania 3D ani integracji czytnika Atlasu; E3 nie nadawano.
