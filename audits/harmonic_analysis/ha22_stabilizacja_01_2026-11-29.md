# HA-22 — pierwsza stabilizacja

CI 46290930045, job 141434132007: preflight PASS, walidator migracji PASS, 8 testów regresji PASS, rzeczywisty indeks Atlasu: 667 rozdziałów, 1074 odsyłacze czytelnicze, 0 błędnych. Kompilacje AF, DT, HA PASS. Spis treści zgodny z planem. Bramka końcowa FAIL: przepełnienie hbox 2.90251 pt w HA22, wiersze 260–265 (wzór całki w przykładzie wag potęgowych). Log potwierdza położenie w pliku HA22. Artefakt 15321379334 zachowany.

Poprawka 280a7af32ea39f5a7036b7e10ed748214c6404a0: przeniesienie całki z tekstu do wzoru wydzielonego, bez zmiany matematycznej, oraz atomowe przypięcie nowego blobu 96fc007259a2694208fc013abbc38f50285320e0 do workflow. Rozdział 1684 wiersze. Bramka diagnostyczna pozostaje bez poluzowania. Konieczne ponowienie CI, kontrola wizualna poprawionego PDF, drugi czysty przebieg oraz audyt kontrolny. Rozdział nadal nieaktywny.

## Pierwszy czysty przebieg

CI 46291415255, job 141435636207: wszystkie etapy success, włącznie z końcową diagnostyką i artefaktem 15322003510. Audytowany blob 96fc007259a2694208fc013abbc38f50285320e0. Pobrano rzeczywisty PDF (185 stron, 1486854 bajty). Spis treści: HA22 rozpoczyna się na s. 142, HA25 na s. 159. Obejrzano renderowane strony 142–159 (18 stron, w tym oba przejścia między rozdziałami) przed i po korekcie. W poprawionej wersji nie zauważono obciętych wzorów, kolizji tekstu, uszkodzonych znaków ani problemów na granicach rozdziału. Końcowy log nie zawiera przepełnień hbox/vbox, brakujących znaków, niezdefiniowanych odsyłaczy ani wielokrotnych etykiet. Kontrola wizualna dotyczy HA22 i stron granicznych, nie całej książki. Pozostały drugi czysty przebieg na niezmienionym blobie, audyt kontrolny i aktywacja.
