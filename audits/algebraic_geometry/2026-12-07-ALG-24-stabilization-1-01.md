# ALG-24 — pierwsza stabilizacja, partia 01 (07.12.2026)

Źródło przed odczytem f448161edb0782c189665c05c8a9b6516bdae4b5; po odczycie 69cb57d6eaf556d94f47f5a086ee2cd0077718bc. §1–6 (9 bloków dowodowych) i przykład afiniczny. Zależności ALG-20 858838fd5b94ac132e5f94320e3febdce69ae0d0 oraz AA-13 b3c5c6be9e6a7e8d25566ecc672e19a8c4dace76 zgodne z audytem naprawczym. Sprawdzono rzeczywiste deklaracje celów i hipotezy; bez powtórnego audytu zależności.

| Zakres | Odczyt | Uzasadnienie |
|---|---|---|
| §1, lokalna skończoność | PASS | Działanie przez odwrotność daje lewą reprezentację; współczynniki komodułu i kojednostka zapewniają skończony podkomoduł. Uwzględniono zerowy wektor. |
| §2, Reynolds | PASS | Prostota i naturalność rzutu; wybór podkomodułu niezależny przez sumę; dokładność i liniowość nad niezmiennikami. |
| §3, Hilbert | PASS | Sym(V) → A jest surjekcją ekwiwariantną; noetherowskość i indukcja na stopniu (także brak dodatnich niezmienników). |
| §4, iloraz | konieczna korekta | Definicja niezmienniczego ideału znajdowała się dopiero po użyciu w twierdzeniu. Przeniesiono przed twierdzenie. Dowody własności uniwersalnej, surjektywności i rozdzielenia poprawne; ponowić odczyt sekcji. |
| §5, dobre ilorazy | konieczna korekta | Wniosek nie uzasadniał jawnie niezmienniczości π i używał lokalnego oznaczenia R bez ponownego zdefiniowania. Uzupełniono. Lokalizacja, dokładność i zamknięta orbita poprawne; ponowić odczyt sekcji. |
| §6, char. 0 | PASS | Twierdzenie zewnętrzne Alper C.4.7 i przejście przez Hom do rozszczepienia są zgodne z naprawą; wniosek stosuje właściwe hipotezy. |

Przykład ga:ex:git-opposite-weights — czysty audyt PASS na aktualnym blobie. Środowisko identyczne z odczytem naprawczym, odnotowane obliczenia wag, pierścienia i włókien wykorzystano z repair-01 bez przeliczania. Sprawdzono szczegółowość: związek cofnięcia z wagami, niezależność potęg xy, wybór t i rozróżnienie trzech orbit we włóknie zerowym. Brak koniecznych poprawek. Sceptyczny odczyt otwarty. Teoria pierwsza stabilizacja 4/12 sekcji, 4/17 dowodów (§1–3 i §6); pozostałe niezaliczone. Zachowano wszystkie 43 etykiety. CI/PDF i formalne E3/DG-01 otwarte.
