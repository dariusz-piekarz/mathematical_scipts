# GW — odbiór bazowy 42 rozdziałów przed rozbudową do 65

## Dowody wykonania

- Źródła po pięciu drobnych korektach E3: d36815f82dcc067e11247e824245ba5467e44497.
- Samotny marker CI oraz dokładnie skontrolowany checkout:
  c205a7db44bece288068e0931df63e0b6a1c19c2.
- Pełny workflow 51616228811: scope 159540489111 PASS,
  structural-audit 159540932353 (33 kroki) PASS,
  full-book-pdf 159540932390 PASS; trzy przebiegi pdflatex,
  standalone Reader: 108/108 regionów, 0 błędów.
- PDF artefakt 17779942856, rzeczywiście pobrany i rozpakowany:
  426 stron A4, 3 078 459 bajtów, SHA256
  1cfd854fe94fc319eea003cd3807e294cc29fe387b8f8fc101aa08b62261c048.
  Plik ostrzeżeń pusty; nie ma ostrzeżeń LaTeX, overfull ani underfull.
  Skontrolowano wizualnie produkcyjne strony 30,31,33,34,36,80,329,
  w tym wszystkie cztery nowe rysunki drzew, rysunek A* i przykład
  rzędu macierzy w GW-24. Rysunki wcześniejsze potwierdzone
  przez produkcyjny test 108/108; nie jest to 108 różnych HTML.
- Canonical 51616185552 PASS, notacja 51616185551 PASS,
  język 51616185482 PASS; 42/42 źródła, 781 etykiet,
  664/664 odsyłaczy lokalnego Reader, brak duplikacji,
  nierozwiązanych i niejednoznacznych odsyłaczy.
- GW-02: 5979 sprawdzeń, CI 51611671274, browser/models PASS.
  GW-38: 402 sprawdzenia ilustracji, 2 kontrprzykłady,
  CI 51612554508, browser/models PASS.
- E3: 194 jawne przykłady, wszystkie przeczytane w końcowych
  źródłach po globalnej korekcie; osobna kontrola z raportem
  2026-12-24-GW-E3-odbior-przykladow.md oraz niezależne
  modele referencyjne na końcowym checkout. Nie są to
  ponowne niezależne dowody wszystkich 466 bloków proof.
- Zachowano bazową wersję PDF; odczyt Library strony 329/426
  potwierdził obecność nowego uzasadnienia rzędu. Przy rozbudowie
  aktualizować ten sam PDF po pełnym planie.

## Formalizacja stanu bazowego

M/E pozostają linked w centralnym rejestrze. E3 potwierdzono
dla pełnego zasięgu 42 jednostek (wstęp 0 przykładów).
J/R/CI/PDF/S mają aktualne dowody i dokładne bloby
42/42. Globalny odbiór matematyczny z 27 XI, jego dowody
i porównanie źródeł są rozliczone w
2026-12-24-globalny-audyt-GW.md. Nie utożsamiamy jego
brakujących indywidualnych SHA z nową, pełną DG-01:
GW-02 i GW-38 mają pełny nowy odbiór rozdziałowy;
GW-00 nie ma twierdzeń ani dowodów. Dla pozostałych
zapisy obejmują historyczny odbiór i sprawdzoną deltę,
a pełne ponowne DG-01 według najnowszego polecenia Dariusza
(24 XII 16:45 CET) nastąpi w kolejności poszerzonego skryptu.
Nie jest to stwierdzenie błędu w tych rozdziałach ani
unieważnienie historycznej akceptacji. Plan rozmieszczenia
65 rozdziałów: 2026-12-24-plan-rozbudowy-GW.md.
