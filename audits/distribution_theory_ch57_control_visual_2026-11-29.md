# DT-57 — audyt kontrolny i wizualny (2026-11-29)

## Zakres i wersja
- Źródło: chapters/pl/distribution_theory/57-splot-na-grupach.tex.
- Zweryfikowany commit: fc1f611293df40fb0168e6bd0dc0ddb2070b0817.
- Blob źródłowy: 6c08c762bf8c97a717bb816179750a1c52cd337f.
- 2767 wierszy, 41 unikatowych etykiet, 16 podrozdziałów.
- Rozdział aktywny w katalogu i głównym pliku książki.

## Kontrola matematyczna
Ponowny przegląd zależności: splot i inwolucja z przyjętą konwencją modularną; aproksymacja jedności jako sieć; reprezentacje regularne; lokalna zwartość grupy charakterów; lemat Riemanna–Lebesgue'a; widmo Gelfanda i półprostota; dokładna norma splotu; twierdzenie Bochnera; miary wektorów i sklejenie miary Plancherela; surjektywność izometrii; odwracanie Fouriera; dualność Pontriagina i podwójna transformacja.
- Spójność znaków: transformacja używa sprzężonego charakteru, operator odwrotny charakteru bez sprzężenia, a podwójna transformacja daje inwersję argumentu.
- Brak kołowego odwołania do dualności przy konstrukcji miary Plancherela i inwersji; dowód dualności korzysta dopiero z tych wyników.
- Argumenty z sieciami w dowodach Bochnera i inwersji wykorzystują jednostajną zbieżność na zwartych oraz kontrolę całki poza zwartymi, a nie twierdzenie o zbieżności zmajoryzowanej dla sieci.
- 16 unikatowych odsyłaczy kwalifikowanych: wszystkie etykiety odnalezione w docelowych plikach. 34 unikatowe odsyłacze zwykłe, w tym 2 do wcześniejszych rozdziałów DT; brak wyprzedzających odsyłaczy lokalnych.
- W tym przebiegu nie stwierdzono nowego błędu wymagającego zmiany źródła.

## CI oraz PDF
- Run 46254510783: pełny audyt AF/DT — success; 38/38 plików regresyjnych.
- Run 46254510811: terminologia — success.
- Run 46254510786: testy aplikacji — cancelled (nie jest to PASS).
- Artefakt 15307118789: rzeczywisty PDF książki DT, 278 stron.
- DT-57: strony 251–278. Wyrenderowano i obejrzano wszystkie 28 stron w arkuszach kontaktowych. Nie stwierdzono widocznego nakładania tekstu, uciętych wzorów ani błędnego podziału sekcji. Diagnostyka LaTeX nie wykazała błędów objętych filtrem CI.
- Kontrola wizualna dotyczy układu całych stron, nie niezależnej weryfikacji każdego glifu w powiększeniu.

## Wniosek
Zakres merytoryczny rozdziału jest opracowany, kontrola źródła i renderów zakończona dla powyższego commitu. Nie przeprowadzono weryfikacji przez odrębnego recenzenta; testy aplikacji dla tej wersji zostały anulowane. Plan powinien oznaczać rozdział jako rozbudowany, z pozostawioną możliwością niezależnego audytu. Nie zmieniano treści matematycznej w ramach tego raportu.
