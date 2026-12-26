# DG — odzysk materiału i decyzja o dalszym podziale

Data: 16.12.2026. Cel: zachować brakujące rozdziały i ustalić ich docelowe miejsce; nie rozpoczynać kampanii audytowej.

Źródło: `review/rozdzialy-matematyka`, commit `b66fd91d9bc83e0ee3c8f1c14b43ac4222755dc0`. ITER6 na wejściu: `204650a6c887be623704037d6c591ffa6b3f64de`. Kopie oryginalnych blobów bez zmian treści i etykiet. Aktywny skrypt pozostaje DG-01–20. Odzyskano 19 plików rozdziałów: historyczne 21–36 oraz 29a, 30a, 30b; w dawnym głównym pliku ich rzeczywista numeracja nie odpowiada prefiksom nazw. Dołączono figurę wymaganą przez 22, trzy dodatki, preambułę i historyczne raporty/plany. `history/` jest dokumentacją, nie punktem wejścia do kompilacji.

## Propozycja rozdzielenia (do decyzji autora)

| Prefiks historyczny | Tema / proponowany właściciel |
| --- | --- |
| 21 | TD — torsja i s-kobordyzm; sprawdzić AT/AA |
| 22 | TD — chirurgia geometryczna |
| 23 | TD — przeszkody chirurgiczne, część algebraiczna uzgodnić z AA |
| 24 | TD — ciąg chirurgii i zbiory struktur |
| 25 | TD — Poincaré w wymiarze 2 i wysokich wymiarach |
| 26 | TD — sfery Milnora |
| 27 | DG — Chern–Weil i Chern–Gauss–Bonnet; uzgodnić z AT-11 |
| 28 | DG — Hodge/Bochner; DG4 dla 4D i Diraca, uzgodnić z AF/RRC/ALG/AT |
| 29 | GLR — grupy Liego, DG zachowuje ujęcie geometryczne; uzgodnić LIE |
| 29a | DG — geometrie jednorodne/Klein; uzgodnić GLR i GM |
| 30 | DG — potok Ricciego, RRC narzędzia PDE |
| 30a | TD — Poincaré w wymiarze 3 |
| 30b | TD — geometryzacja 3-rozmaitości; uzgodnić GT-20/21 |
| 31 | TD4 — formy przecięcia i uchwyty; GT-22/23/25 |
| 32 | TD4 — uchwyty Cassona |
| 33 | TD4 — klasyfikacja Freedmana |
| 34 | DG4/TD4 — geometria cechowania i twierdzenie Donaldsona |
| 35 | TD4 — egzotyczne R4 |
| 36 | TD4/DG4 — synteza; rozliczyć GT-22–34 zanim cokolwiek powielimy |

Kierunek zgodny z istniejącym planem globalnym: DG (ogólnowymiarowa geometria), TD (topologia różniczkowa), DG4 i TD4. LIE/GLR, AT, GT oraz RRC pozostają właścicielami właściwej teorii; nie powielać rozdziałów automatycznie. W szczególności sprawdzić pokrycie GT-22–34 przed migracją historycznych 31–36. Najpierw porównanie jednostek, etykiet, hipotez i zależności, następnie decyzja o przeniesieniu/pozostawieniu/odesłaniu. Nie zmieniono katalogu książek, aktywnych źródeł ani rejestrów. Nie uruchomiono celowo CI/PDF, nie nadano statusów audytu. Historyczne dowody w `history/PRZEGLAD.md` wymagają rozliczenia na odpowiadających blobach przy późniejszej aktywacji; nie są aktualnym formalnym PASS.
