# Rozdzielanie kolizyjnych etykiet w generowanych skryptach — 12.12.2026

Kontynuacja audits/global/2026-12-12-scoped-label-consumers.md.
Kandydat 1f597ba5afa629736123266d8ef8cc86b447d72c, CI 48968260337 PASS: 5 testów zakresowych, 52 parsera, 10 rejestru etykiet, 24 generatora, 15 fragmentów uporządkowanych (106/106).
Indeks na przypiętej bazie 22beaa554e59b11eb61e4c6317b8e9a690c498ba: 735 dokumentów, 24015 odsyłaczy, 0 brakujących, 0 niejednoznacznych, 354 powtórne wystąpienia nazw. Nie zmieniono ścisłej globalnej bramki indeksowania.

Generator przydziela deterministyczne nazwy atlas-local-MODULE-label wyłącznie kolidującym etykietom w kopiach projektu, rezerwuje istniejące nazwy, zachowuje zakres właściciela odsyłacza i zapisuje mapę w manifeście. Komentarze i verbatim pozostają niezmienione. Powtórzenie tej samej etykiety w jednym module i kolizja prefiksu importu nadal blokują generowanie. Nie zmieniono źródeł, aliasów ani zabezpieczeń Lean. Nie twierdzimy, że wykonano kompilację PDF wszystkich kombinacji.

Pierwsza próba CI 48966848517 wykryła zamianę polecenia zamiast argumentu; poprawka 27ef559. CI 48967836688 potwierdził testy zakresowe, ale ujawnił historycznie wadliwe założenie testu domknięcia zależności (to samo niepowodzenie w CI 48965854038 przed zmianą). Test zastąpiono dokładną kontrolą granicy zależności, liczby odsyłaczy i plików pomocniczych, nie obniżono wymagań.

Przed integracją do e596c1c661e4502440f1b8ac7ff70a8f91572e1f sprawdzono zgodność blobów generatora, parsera, rejestru etykiet, API, selektora fragmentów oraz trzech plików testowych. Nie przenoszono izolowanego workflow. Odbiór globalny aktualnego HEAD i rzeczywista kompilacja przykładowego projektu pozostają otwarte.
