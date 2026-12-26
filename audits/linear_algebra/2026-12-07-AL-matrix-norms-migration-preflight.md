# AL-18 — przygotowanie migracji numeracji

Data: 2026-12-07. Migawka f02b7fe7a7e8ec387b1215387e062d5f698ac536. Szkic 390c29d79128505a9a09a077d1c91efd63373a46 po odbiorze 2+1; pięć zależności zgodnych z odbiorem. Docelowy rozdział chapters/pl/linear_algebra/18-normy-macierzowe-i-uwarunkowanie.tex.

## Mapa przesunięcia

- LA-18 → LA-19: 18-podprzestrzenie-niezmiennicze-i-wielomian-minimalny.tex → 19-podprzestrzenie-niezmiennicze-i-wielomian-minimalny.tex; blob f69eea630279c7d78d4b85dea9e5fe9293f66d22
- LA-19 → LA-20: 19-postac-jordana.tex → 20-postac-jordana.tex; blob 5c175e72b264b00124b370fb703c6626f6e80abf
- LA-20 → LA-21: 20-rozklad-jordana-chevalleya-i-funkcje-macierzy.tex → 21-rozklad-jordana-chevalleya-i-funkcje-macierzy.tex; blob 5585eb9cacb929cdb2e8aefc8469a94d7a3e7472
- LA-21 → LA-22: 21-postac-frobeniusa-i-czynniki-niezmiennicze.tex → 22-postac-frobeniusa-i-czynniki-niezmiennicze.tex; blob 3b988ec0881dbe7c9b0583b7362adbf05bd92eb7
- LA-22 → LA-23: 22-dzielniki-elementarne-i-bloki-pierwotne.tex → 23-dzielniki-elementarne-i-bloki-pierwotne.tex; blob a893350161a66a54ba6d664a8738dd3409f07581
- LA-23 → LA-24: 23-komutant-operatora-i-centralizatory-macierzy.tex → 24-komutant-operatora-i-centralizatory-macierzy.tex; blob 3a3b3bbe1087228d1bc098a14f8d6689047b4fb2
- LA-24 → LA-25: 24-grassmanniany.tex → 25-grassmanniany.tex; blob 88852ca138c0eb98b8c3e58073c84fed2b77b196
- LA-25 → LA-26: 25-algebry-clifforda.tex → 26-algebry-clifforda.tex; blob df790bb444afeefd295c86ff1d45bcb579f80a4f
- LA-26 → LA-27: 26-grupy-pin-spin-i-spinory.tex → 27-grupy-pin-spin-i-spinory.tex; blob 172b74611e1607b8735286eabf841f19b17b2b60
- LA-27 → LA-28: 27-twistory.tex → 28-twistory.tex; blob 42f43f8320f309a3d7910e3f41412448538d989e

Sprawdzono kolejność 27 aktywnych rozdziałów w katalogu i manifeście oraz brak kolizji ścieżek docelowych w drzewie. Przygotowano osobny odczyt całego checkoutu z identyfikacją właścicieli etykiet, aliasów kwalifikowanych, ścieżek, numerów i rejestrów; historyczne raporty nie będą zmieniane. Dotychczasowy test migracji ma stałe 27 rozdziałów i odrębne założenia; po nowej migracji trzeba dostosować jego bramki oraz CI AL (27 → 28, 426 → 430 dowodów), manifesty i testy aplikacji. Nie wykonano jeszcze pełnego skanu ani cutover. Wyniki CI preflight oczekujące; aktywny TeX i wszystkie formalne statusy bez zmian.
