# AM2-18, AM2-20, AM2-21 — częściowy odbiór interaktywny (04.12.2026)

Odtworzono cztery listingi w Pythonie, Plotly 6.5.2, bez fig.show(). Generowanie wszystkich czterech HTML zakończone powodzeniem. Testy Chromium headless/Playwright z flagami ANGLE/SwiftShader; WebGL pozostaje niedostępny.

| Rozdział | HTML | Wynik |
|---|---|---|
| AM2-18 | am2_16_taylor.html | PASS generowania i numeryki |
| AM2-20 | am2_20_hessian.html | PASS generowania, numeryki i zmiany danych |
| AM2-20 | am2_17_saddle.html | PASS generowania, numeryki i zmiany danych |
| AM2-21 | am2_18_inverse.html | PASS generowania, numeryki i callbacku po poprawce |

AM2-18: różnica f-T2 na siatce wynosi x³/2. Dwa ślady inicjalizują się bez pageerror.

AM2-20: sprawdzono 289 stanów formy kwadratowej, indeks początkowy 216 odpowiada a=b=1. Dla sześciu wybranych kroków wywołano dokładne argumenty Plotly.update z suwaka; pierwszy element tablicy z wynosi odpowiednio -4.5,-2.25,0,0,2.25,4.5. Dla 41 parametrów krzywych y=cx² potwierdzono f(x,cx²)=(c-1)(c-2)x⁴; cztery wywołania aktualizacji dały wartości w x=-1 równe 2,0,-0.25,0. Brak pageerror. Nie potwierdzono wizualnej aktualizacji tytułów (layout.title.text podczas bezpośredniego wywołania API nie zawierał tekstu), ani fizycznego ruchu suwaków w scenach WebGL.

AM2-21: sprawdzono 21 parametrów a, wzajemną odwrotność F(x,y)=(x,y+ax²) i F^{-1}(u,v)=(u,v-au²), det DF=1. Błąd w pierwotnym listingu: t.x.map is not a function przy inicjalizacji i pięciu zdarzeniach input, wskutek serializacji tablic NumPy w Plotly 6. Poprawka: .tolist() dla x,y obu powierzchni. Po zmianie pięć rzeczywistych zdarzeń input dla a=-1,-0.4,0,0.7,1 aktualizuje tytuł i narożniki obu siatek zgodnie ze wzorami; brak pageerror.

Commit poprawki 7f36bd054dd6e6bb5524097d75d24c01782c257a, blob AM2-21 3e51cfbd4e69847b85fac72f41dd2168cf954015 -> c0284098671f4146ceb672543c0ae6155bf75ff0. Zmiana dotyczy wyłącznie serializacji współrzędnych dwóch śladów. Matematyka, etykiety, odsyłacze bez zmian. Wymagany aktualny CI i odbiór PDF dla poprawionego źródła.

Nie potwierdzono renderowania WebGL, obrotów scen 3D ani integracji czytnika Atlasu. Formalne E3 pozostaje otwarte dla wszystkich trzech rozdziałów.
