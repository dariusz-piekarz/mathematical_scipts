# AZ I — przyrostowy odbiór spójności S, 37 aktywnych rozdziałów

15.12.2026. Baza odczytu 05e62ecc951590639c497b2de4e4747cb7d1aa2a, drzewo c4452577ac380ce149bde619c0defc582857d946 (9608 wpisów, truncated=false). PR #76 scalony fc898274d7766421daaa67cb41d8c02167443de8. Blob AZ1-37 e8d4fdfb483b4feb7833b5ef88b1ee69b1172503. Rodzic zapisu 02754e7815dfe6df81fd1e128cef026cd4b5b09f; delta od bazy odczytu wyłącznie raporty RTPC, bez zmian wejść AZ I.

## Zakres i zachowanie świadectw

- Master, katalog, manifest i cztery rejestry: zgodna kolejność 37/37; bloby w inwentaryzacji, DG i E zgodne 37/37. Wszystkie 36 wcześniejszych źródeł S zgodne z drzewem. 397 wcześniejszych przypisań zależności: 361 identycznych, 36 różnic wyłącznie w masterze. Usunięcie jednego input AZ1-37 odtwarza master z odbioru 36 bajtowo (6c937d73db89de5068a3908d726ba513c86fdbc4 → d208a9b406e7ab92f6222b2e2e5f624dfa00819e).
- AZ1-37: 16 etykiet, 16/16 lokalnych odsyłaczy, 22 atlasref do 21 celów; odczyt 9 jawnych właścicieli: 21/21 celów występuje dokładnie raz u wskazanego właściciela, brak kolizji etykiet i odsyłaczy zwrotnych do AZ1-37. Wszystkie 16 blobów z final-scope zgodne z drzewem. 7 dodatkowych kontraktów zachowanych. Nie jest to dowód kompletności globalnego grafu niejawnego.
- AZ1-13/14/15 pozostają właścicielami Laurenta, biegunów i funkcji meromorficznych; AZ1-35 aproksymacji Rungego, AZ1-36 efektywnych dzielników i iloczynów holomorficznych; AZ1-37 części głównych, realizacji dzielników meromorficznych i globalnego ilorazu. ALG-04 wersja na zwartej krzywej pozostaje odrębna, zgodnie z preflight i kwerendą 11/11 plików archive/pl. Pełna historia Git otwarta. Definicja pp_a(f) jawna na początku sekcji 1, w. 22–41; globalne pp w sekcji 4. Bez ponawiania dowodów.
- Zachowano CI/PDF 49599308001 (526 stron, artefakt 16907623687), manifest 49599307942, resolver 49599307988, E3/DG-01 i 2+1 na aktualnym blobie. Nie uruchamiano kompilacji, nie nadano statusów innym skryptom.

## Przypisania AZ1-37 (17, w tym master)

- `chapters/pl/complex_analysis_i/09-analitycznosc.tex`: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`
- `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex`: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`
- `chapters/pl/complex_analysis_i/13-szeregi-laurenta.tex`: `94b44aa8876513d99ccc90cfa6c2c690ad460a47`
- `chapters/pl/complex_analysis_i/14-osobliwosci-izolowane.tex`: `83e42709cd35b5bf7ae58f3d12383da12ad61dbe`
- `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex`: `3069de24d94968db4b7f016c192c1badbea7f516`
- `chapters/pl/complex_analysis_i/35-aproksymacja-holomorficzna.tex`: `77600e9a5edabf27eb4a0bfd8ee4fd0dfa71ad0c`
- `chapters/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex`: `1e646c4b27adfb1de2d23f45969f8b704c361a0d`
- `chapters/pl/abstract_algebra/02-warstwy-lagrange-euler-i-grupy-ilorazowe.tex`: `add7183ff44a6b951818109fc2b00bd92425c367`
- `chapters/pl/abstract_algebra/16-moduly-homomorfizmy-ciagi-dokladne-i-moduly-rzutowe.tex`: `a814f9d6e56f33f7d7f580702c134fde3919cf07`
- `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex`: `99a844b81bb8d224104e155350ca3988dcb67e85`
- `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex`: `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0`
- `chapters/pl/mathematical_analysis_i/09-szeregi-liczbowe.tex`: `4b9c0d0e64d07e895df55dee35619bfa91183783`
- `chapters/pl/mathematical_analysis_i/15-funkcje-ciagle.tex`: `157d722f4814c0f2406340842e287a1b4643c05e`
- `chapters/pl/general_topology/07-zwartosc.tex`: `68938a73015cb1857de29369f0d6939d0420fb18`
- `chapters/pl/mathematical_analysis_i/18-ciagi-i-szeregi-funkcyjne.tex`: `fb727712c1894027040752ae8fe8dcfe1d577796`
- `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex`: `0d5943891f4f73a96bde6b81d0f84c0c32684ed4`
- `books/pl/complex_analysis_i.tex`: `d208a9b406e7ab92f6222b2e2e5f624dfa00819e`

## Formalizacja

Przyrostowe S 37/37 w sprawdzonym zakresie. Pełny końcowy odbiór po uzgodnionych 50 rozdziałach; pełna historia i graf niejawny pozostają otwarte. Zapis wyłącznie raportu, planu i kanonicznego S.
