# AM1 — walidacja techniczna i standardy (11.12.2026)

Właściciel AM1-DK01-R3S3-2026-12-09. Migawka odczytu 5b21719e9a00d3b3bbad47029eff7ea7bde72cf5, migawka zapisu 08ca3554bc13ed3a5cc3799f8f579fb7f76b6954. Porównanie 15d9d5f -> 5b21719: dwa dokumenty DA, bez zmian AM1. Późniejsze zmiany równoległe nie dotykają trzech sprawdzonych źródeł AM1, planu, skanera ani rejestru standardów. Bez ponawiania E3/DG-01.

Kontrola statyczna czterech rejestrów na 15d9d5f i rodzicu 8e5f2bd6: 148/148 rekordów, 37 unikatowych ścieżek w każdym, aktualne bloby zgodne, historyczne dowody zachowane, rekordy innych książek niezmienione. 388 wystąpień przejść (18 DG-01, 296 E3, 74 S), 23/23 unikatowych ścieżek zgodnych z rzeczywistymi SHA. 111 wpisów S/CI/PDF stale. Repozytoryjne walidatory nieuruchomione.

Produkcyjny resolver run 48735381813, job 149814435838, HEAD 8e5f2bd6: 735 rozdziałów, 18464 etykiet, zero nierozwiązanych i niejednoznacznych odsyłaczy oraz kolizji wewnątrz skryptu. Graph coverage PASS, 1776 kwalifikowanych reading references, 0 invalid_reading_references. Artefakty 16496158059 i 16496182935 (odczyt logów, nie ZIP). Cały workflow FAIL przez terminologię map AT-36 i kopii sources. Pełny graf jednostek dowodowych i niejawne interfejsy otwarte; poprzednia próba przekroczyła limit wywołań. Późniejsze zmiany innych skryptów wymagają ponownego potwierdzenia aktualności produkcyjnego resolvera.

## Rozstrzygnięcia kontekstowe

Run 48735762552, job 149815680937. Odczyt kontekstów AM1-29 (c690b2584807b5334879c991ad420415ebd14230), AM1-31 (9e946c9833af35a6d5c54fc69e9cb5bed1254fe0), AM1-35 (bdfa05ffed9a575fb6916a3adce29cc438466e2f). Wszystkie 26 PASS, bez zmian TeX, zgodnie z CI_STANDARDY_MATEMATYCZNE.md.

- 45b4357070eda62003f8654094a9e0c20adc89e1b8e87636835530feff6181d9: AM1-29 w.94: Całka nieoznaczona. Definicja rodziny F+C na I, dx.
- 760bcbdac182413e7f83a8c840f7c92631e58d8f1e85bd60e52661855a034da7: AM1-29 w.110: Całka nieoznaczona. Lewa strona liniowości rodzin funkcji pierwotnych na I, dx.
- 9a41366cb82c67ae12684c44f42bc548af0c1c55d9522bba12ae60c62d62bb2f: AM1-29 w.110: Całka nieoznaczona. Składnik alfa razy rodzina funkcji pierwotnych f na I, dx.
- 812606aa51c804b988e345bfd5fd401630de2a1fb53a156f59b4635655dad1ae: AM1-29 w.110: Całka nieoznaczona. Składnik beta razy rodzina funkcji pierwotnych g na I, dx.
- dedc1d5457030309e4a6272069fed2721993b3ca0ad756f6a4b2ac12c9fca183: AM1-29 w.172: Całka nieoznaczona. Rodzina funkcji pierwotnych cos(3x-1) na R, dx.
- 2c20b71a667e7b5e0549cbcb7bac08f6dfe8456056d93f62975c7e6249ceb7b0: AM1-31 w.11: Całka nieoznaczona. Rodzina funkcji pierwotnych uv' na I, dx; wersja oznaczona osobno.
- c3d7a0d309d32f0e343f5f6d426294d9661bc4ba899d7be96d28d00856128f4b: AM1-31 w.12: Całka nieoznaczona. Rodzina funkcji pierwotnych u'v na I, dx.
- 459c37ea960a805bdaefbe4d77e8f987c769fd7ac546664883f33f3c4f374e28: AM1-31 w.27: Całka nieoznaczona. Logarytm na (0,+infty), dx.
- 85a16083469325b5981fd63672afc12074d52bdfc9bc4513bc36c0e35822b8bb: AM1-31 w.27: Całka nieoznaczona. Funkcja stała 1 na (0,+infty), dx.
- a771a6a6bc0590e5240935edd8064f0f8b6c12922b9d168fbaa3c5f46fb66054: AM1-31 w.40: Całka nieoznaczona. Funkcja e^x cos x na R, dx.
- a7b138c658ec5eea3c1e2e308bb5ce2c0954d57c4805de791e180b591a09230f: AM1-31 w.43: Całka nieoznaczona. Funkcja e^x sin x na R, dx.
- 78345f167d4466377edf1070cdaa28e143a9558182e54126bbd12ba3b5245504: AM1-31 w.52: Całka nieoznaczona. Podstawienie f(phi(t)) phi'(t) na J, dt.
- 28b4b1f3ab167b8410032a4da7e9d0ada07c427008d44da37ef9e48dc9379abf: AM1-31 w.70: Całka nieoznaczona. Funkcja 2x/(1+x^2) na R, dx.
- b022e65526fb80c8e51bd18215068b4b2d4e2accbe1434e05f1e83a7740ddac9: AM1-31 w.367: Całka nieoznaczona. Funkcja wymierna, dx, niezależna stała na każdej składowej D.
- 337ef8270888f333ad531deeda0befea831b8f9deaedecd9aa3caaaae5e33b69: AM1-31 w.402: Całka nieoznaczona. Funkcja 1/(1+x^2)^2 na R, dx.
- eac78a22618b8cba30cc34005f5f836170bb483bbd48b59126df61f94a6559d9: AM1-31 w.414: Całka nieoznaczona. Funkcja sin^3 x cos^2 x na R, dx.
- 17917929ded352ca932ac546184edb009cb6bc541b3967177ad8063148e40e83: AM1-31 w.415: Całka nieoznaczona. Wielomian (1-t^2)t^2 w podstawieniu, dt.
- f102a65e1d202c1dbf5680dc67312139f630ecd206afb62f7f8479ab026014c2: AM1-31 w.420: Całka nieoznaczona. Funkcja sin^2 x na R, dx.
- 1c0731c27bbdfea03d58afd477e979dcef05b0e9deead8ad14ff4556c88b60c8: AM1-31 w.442: Całka nieoznaczona. Funkcja 1/(2+cos x) na (-pi,pi), dx.
- 32ca11fab9dd306e2ce2b4658496a02b2e87135328676332ead44f8aaa866c78: AM1-31 w.443: Całka nieoznaczona. Funkcja 2/(3+t^2) na R, dt.
- 1cd0e50dabed0b70c77c463e83b05e686fb07120bed9a6577e07040d0e7e7c3d: AM1-31 w.471: Całka nieoznaczona. Funkcja sqrt(a^2-x^2) na (-a,a), dx.
- 504f1e298a016d094460740ae0e2fcaa4c614bbac250ec862e088a82cb51d13c: AM1-31 w.472: Całka nieoznaczona. Funkcja cos^2 t na (-pi/2,pi/2), dt.
- c0a626f5e44ed12d2bdd8c8de3b5ea62dc63e7a03678d5958717db43b8a4b11d: AM1-31 w.485: Całka nieoznaczona. Funkcja 1/sqrt(a^2+x^2) na R, dx.
- 608eb3d0689c0853e90e86dc3186835cde0cb4edd31593ef9bab88de0888ae8b: AM1-31 w.486: Całka nieoznaczona. Funkcja stała 1 na R, dt.
- 4fe6eda504fe0eacdfb46e9654937f1660025f10452a9f015ae96bb44c39666a: AM1-31 w.491: Całka nieoznaczona. Funkcja 1/sqrt(x^2-a^2) na (a,+infty), dx.
- 03d75171c0b1524edb575c678374f401ae814f0e38c4d35d536441ac4dd7917d: AM1-35 w.1682: Niewłączenie punktów x=±1 do dziedziny oznacza przynależność do zbioru, nie zanurzenie.

Pozostałe 119 zgłoszeń AT z tego przebiegu poza zakresem. Nowego CI jeszcze nie potwierdzono. Formalne S/CI/PDF 0/37, historyczne E3/DG-01 37/37. Następnie graf jednostek, interfejsy, walidatory rejestrów, CLI i CI/PDF.
