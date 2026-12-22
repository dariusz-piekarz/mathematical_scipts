# GMK-35 i uzupełnienia afiniczne — odbiór lokalny, 22.12.2026
Baza gałęzi draft/geometrie-modelowe: 2670fc4bbd7aafffa3104cb5aa02dcddd3c1e99c.
## Zakres
- GMK-35: definicja RP^n, współrzędne jednorodne, iloraz sfery, atlas, incydencje i wymiar (również pusta podprzestrzeń), dopełnienia afiniczne i równania; 5 rysunków, część VI.
- GMK-31: charakterystyka podobieństw w R^n, dowód zachowania kombinacji afinicznych, wymiar 1.
- GMK-33: odseparowano wzory od jedno- i dwuwierszowych podpisów czterech panelowych ilustracji; geometrii siatek nie zmieniono.
- GMK-34: translacje, inwolucje i odbicia (także ukośne), skalowania, obroty, formy macierzowe, przypadek ślizgowy i śrubowy, generowanie grupy przez operacje elementarne, SVD, rozkład biegunowy, klasyfikacja rzędem przy niezależnych ramach. Odsyłacz do AL-15; lokalnie potwierdzono thm:lin15-svd i thm:lin15-polar.
## Audyty
Dwa niezależne odczyty GMK-35 (matematyka oraz hipotezy/semantyka) PASS; poprawiono RP^0, topologię ilorazową i atlas, konwencję wymiaru, podpis przekroju i wybór mapy. Dwa niezależne odczyty delty GMK-31/34 PASS, z poprawkami zakresu n, łączenia kombinacji, warunków odbić, jednoznaczności i rzędu. Dodatkowy odbiór tabeli/generatorów oraz dwa odczyty SVD/biegunowego PASS. Nie powtarzano matematyki wcześniejszych niezmienionych rozdziałów.
## Technika
- 12 000 prób dokładnych w trzech rodzinach (przejścia map, kierunki idealne, iloczyn wektorowy, z pominięciem niedozwolonych konfiguracji); 500 prób numerycznych SVD/biegunowego i symetrii: PASS.
- Reader: 35 dokumentów, 1809 obiektów, 616 etykiet, 582/582 odsyłaczy, 0 ostrzeżeń, duplikatów i braków.
- PDF: 361 stron; GMK-35 od s. 356, część VI od 355; 842 linki, zero błędnych. Ostatni przebieg pdflatex bez ostrzeżeń o nierozwiązanych odsyłaczach, przelaniu lub konieczności ponownego składu. Brak widocznych komend TeX i dawnej terminologii. Ogląd zmian na s. 307–309, 332, 335, 348–361; odstępy wzorów i podpisów kwadryk poprawione.
- Odbiór lokalny: bez produkcyjnego CI, bez integracji do ITER6.
## SHA256 źródeł
2a8e8ad91606c80362c0bfd08f4266b2dff1069c3415a5637e1c9d4260a10707  31-przestrzen-afiniczna-i-przeksztalcenia.tex
77f469d073cf55783f6bf43e0703f71fd56d146887a8a689faaa0eda419291d9  33-wyznacznik-pola-i-stozkowe.tex
39c11b4104e06abc6c16dd2f4761812de974a9156898a4b1e8a43b7ed1e59da3  34-figury-i-przeksztalcenia-afiniczne.tex
9196f1d0d339ddd40bba58eb088c2c62cd5b1daafdf7114363f5ee1331c4b0f0  35-przestrzen-rzutowa-i-prosta-w-nieskonczonosci.tex
611f014104e4c1e580d535ff53a53f59ba15548095e12c5ff48bc54af9d4d62f  podglad-01-35.tex
a1c6b7b9122459a06db95c8cda15cbdcbff6e24e708a803b0c210f4736861ac5  plan_geometrii_plaszczyzn_i_kleina.md
