# DA — globalny audyt spójności, partia 31 (11.12.2026)

DA-owner. Migawka kontrolna i marker CI: fa844fa1cb070643d7cf69417bc71f37a9b71f6f, rodzic 13717c206f122f52ccfe812cea24099351cdbbc1. Porównanie rodzica i markera: dokładnie jeden commit i jeden dodany plik .github/ci-requests/mathematical-library-app.json. Bez zmian TeX i statusów.

## Rejestry i CI/PDF
Niezależna kontrola strukturalna JS odczytanych pięciu JSON (books oraz czterech rejestrów): 19/19 wpisów w każdym, kolejność i ścieżki zgodne, 19/19 zgodności pięciu pól blob (M/E/CI/PDF/inwentarz), M verified 19/19, E3 19/19, CI i PDF pass po 19/19, zero rozbieżności w badanym zakresie. Nie uruchomiono natywnych walidatorów Python ani nie przeliczono niezależnie wszystkich blobów z checkoutu. Brak lokalnego klonu i dostępu sieciowego do GitHub z kontenera. Poprzednie dowody pozostają zachowane.
Run 48771688454 zweryfikowany przez API: wszystkie kroki SUCCESS, w tym dokładna rewizja, manifest, kompilacja i domknięcie AUX/TOC. Raport 30 dokumentuje 196 stron i 61/61 historycznych rozbieżności zależności przypisanych do raportów.

## Aktualny resolver i aplikacja
Porównanie z rewizją produkcyjną partii 27 (792e1d7b1b0646a41dec53a99a4f4367aa239b33): 25 commitów; wśród kanonicznych źródeł, katalogu książek i kodu aplikacji zmienione AT-11 i AT-12. Poprzedni graf nie jest aktualnym grafem pełnej biblioteki.
Nowe żądanie pełnego workflow mathematical-library-app: run 48773781929, potwierdzony in_progress przez API. Wymaga analizy aktualnych artefaktów resolvera, SCC i wyników wszystkich jobs (Windows, Linux, Chromium). Nie nadano PASS. Walidatory wykonawcze rejestrów nadal otwarte. AP dopiero po zamknięciu DA. Nie powtarzać E3/DG-01 ani odebranych dowodów.
