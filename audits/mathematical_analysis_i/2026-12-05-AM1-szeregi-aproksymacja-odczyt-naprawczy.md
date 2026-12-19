# AM1 — wspólny odczyt naprawczy projektów szeregów i aproksymacji (05.12.2026)

Zakres: wyłącznie projekty w drafts/pl/mathematical_analysis_i, nie aktywne rozdziały. Migawka przed poprawkami 632a9656ce59695f618be9d86b7f0f1f31245d5b.

## Różniczkowanie i całkowanie
Blob przed f6c6935d64d98d6c4815784e7a4d54f6192a71b3, po 2c4c23711480a30ca6ec8c8eaf83bdcd06bb7743.
- Twierdzenie o pochodnych: nierówność Lagrange'a dla różnic, kryterium Cauchy'ego z punktem bazowym, ustalenie n przed granicą ilorazu różnicowego, granice jednostronne. Doprecyzowano skończoność supremum różnic pochodnych dla dostatecznie dużych indeksów; nie zakłada się ograniczoności samych pochodnych.
- Szeregi: sumy częściowe, odcinek łączący punkt bazowy z badanym podprzedziałem, przypadek jednopunktowy, zastosowanie do szeregu sinusowego.
- Potęgowe: majoranta geometryczna z czynnikiem n, sprzeczność przy wzroście promienia, przypadek R nieskończonego, iterowanie pochodnych; dla całek orientacja, środek i ograniczony czynnik (n+1)(s/t)^n/t.
- Całkowanie: z AM1-33 do projektu skopiowano pełny dowód ma1:thm:riemann-uniform-limit oraz ma1:ex:parameter-moving-spike z rysunkiem. Uzupełniono różniczki w oszacowaniu. Dowód wykorzystuje kryterium Darboux i liniowość, nie twierdzenia Lebesgue'a. Zachowano obie etykiety. Wniosek o szeregu ma oszacowanie wspólne dla wszystkich górnych końców. Uzupełniono jawne odsyłacze w przykładzie geometrycznym i dowodzie dla szeregu potęgowego.
- Blok należy umieścić po wzorze Newtona–Leibniza. Przy integracji usunąć oryginalną deklarację przeniesionego twierdzenia i przykładu z AM1-33, zachować wniosek parametryczny. AM2-10 zawiera lokalne deklaracje tych samych etykiet; wymagana mapa właścicieli i kwalifikowanych odsyłaczy przed zmianą.

## Aproksymacja
Blob przed 3764f660665a61e851d255405360fa85abfb2107, po 4f3c808ba49cbae2af3e637e5e06c2886aa143cb.
- Moduł ciągłości: niepusty zbiór par, ograniczoność, Heine–Cantor na przedziale, podział odcinka i przypadek x=y.
- Wagi Bernsteina: nieujemność i suma 1, końce, momenty pierwszego i drugiego rzędu (także n=1). Uzupełniono zakres zmiennych i uzasadnienie stopnia wielomianu.
- Oszacowanie błędu: nierówność dla modułu ciągłości i ważona suma kwadratów odchyleń zastępują zależność od Cauchy'ego–Schwarza. Sprawdzono stałą 1/(2 sqrt(n)) oraz wybór delta=n^(-1/2).
- Weierstrass: afiniczna zmiana zmiennej, dokładna równość norm, dopisano wybór wielomianu z definicji infimum i monotoniczność stopni w obu kierunkach równoważności, przypadek przedziału jednopunktowego.
- Przykłady kwadratowy i lipschitzowski: uzupełniono rachunek maksimum błędu, stałą Lipschitza i jednostronne ilorazy różnicowe.
- Zachowano sześć etykiet migrowanych z AM2-12, dwa nowe oznaczenia dla skalarnego modułu ciągłości. Ogólne definicje i Stone–Weierstrass pozostają w AM2-12. Wymagana mapa odsyłaczy PDF i aplikacji przed migracją.

## Weryfikacja statyczna po poprawkach
Migawka 31367b62ad6c1848dfd498b1f01d27c6843047ee. Szeregi: 6 proof, 7 przyklad, 13 unikalnych etykiet; aproksymacja: 4 proof, 2 przyklad, 8 unikalnych etykiet. Pary środowisk zagnieżdżone poprawnie, wszystkie zwykłe ref mają deklarację w badanych projektach lub źródłach AM1-16,18,22,30. Nie jest to dowód globalnej integralności: duplikaty w aktywnych źródłach przed migracją są zamierzone, a kwalifikowane odsyłacze i archiwa pozostają do sprawdzenia.

Zależności: AM1-16 d85c6c0846d30ac4a4598b42c73fd6001907d643; AM1-18 61b585fe2af4a3753679e4d8f7e4445cf19a7034; AM1-21 c8cb3ef8fe46c8d3b5d2282948ad45df8742d9dc; AM1-22 2a5919bcd4239d01d5cfbbe4420aa5283688aba5; AM1-30 f19a65822a1afaf68b2cb40dfa955afd4cb06c30; AM1-33 e38a9145ec2f903dbd3f8ac3de9a71d8980b2a2e; AM2-12 e2c393eca3541c8ffcfe522b6210ec6bcfa23289.

Oba liczniki 0/2, odczyt zawiera poprawki. Nie nadano E3/DG-01. Bez integracji, kompilacji, CI, PDF i pełnego przeszukania archiwów.
