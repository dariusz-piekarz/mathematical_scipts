# DA-05–13 — celowana kontrola wpływu napraw R3/S3 DA-01–04

Data 2026-12-09. Kandydat bb1e85a0a7d16305a1fdf1c63eaecf664abdca0a. Odczyt kontekstów 37 jawnych odsyłaczy (ref/eqref/autoref) do etykiet DA-01–04; aktualne sformułowania celów. Nie powtarzano dowodów ani pełnych audytów rozdziałów. Zakres: zgodność dotychczasowych zastosowań z uzupełnionymi warunkami, nie pełne DK-01 dalszych rozdziałów.

| Rozdział i blob | Odsyłacze | Wynik kontroli wpływu |
|---|---:|---|
| DA-05 2260abeb4b78e216e70a178743204965bd02cc3a | 15 | PASS lokalny: pierścień przemienny niezerowy z jedynką, właściwy ideał różniczkowy i iloraz; p=x, ix, -x² niestałe; logarytm lokalny poza zerem i brak wymiernej pierwotnej; rozszerzenia algebraiczne w char 0 i C algebraicznie domknięte; kroki liouvillowskie nadal obejmują elementarne; teza Gaussa dotyczy rzeczywistej funkcji pierwotnej oraz abstrakcyjnego t spełniającego nowe jawne warunki. Przypadek DF=t: brak rozwiązania w ciele bazowym, przestępny krok, zgodne z kryterium; jeśli F algebraiczne, znormalizowany ślad dałby pierwotną w bazie. |
| DA-06 dc0bf0a7709c8dd3ef5ade9c6ebe4a743f9e3e0a | 6 | PASS lokalny: h niezerowy wielomian, p'=h, t=e^p przestępne i bez nowych stałych; s wymierne, kryterium r'+hr=s stosowalne, w tym h=-2x; h=0 odrębnie. |
| DA-07 6f566dc4cdb5943e4199c7575a29ed6a5ef679ed | 0 | Brak jawnego zastosowania zmienionych jednostek. |
| DA-08 177f830939264ee79f6dbcace3767b20d3b170c9 | 3 | PASS lokalny: jednoznaczne przedłużenie derywacji na rozszerzenie algebraiczne w char 0; C(x) i PV E mają stałe C, które są algebraicznie domknięte; E(r)/E algebraiczne. |
| DA-09 cd7f029141563e040410b8cc56381a50992a7047 | 0 | Brak jawnego zastosowania zmienionych jednostek. |
| DA-10 229900dd337ee902eab58ceb6a691c7e476d272a | 4 | PASS lokalny: K char 0, m≥1; reguła Leibniza i przesunięcie indeksu zachowane; [A] istnieje także dla A pustego; podstawienie y=t,z=t² do Q[t] z Dt=t przedłuża różniczkowe zanurzenie Q. |
| DA-11 600e0f718351243dc29565b7248215cd5553e8e4 | 3 | PASS lokalny: K char 0, R jest Q-algebrą; pierwiastek ideału różniczkowego ponownie różniczkowy, najmniejsze radykalne generowanie zgodne. |
| DA-12 e406b578c81391f2b2bf1f3bd7f7bb39e654c82f | 3 | PASS lokalny: ewaluacja do L z derywacją, pierwszy właściwy ideał, iloraz dziedziną, lokalizacja względem wszystkich niezerowych elementów. |
| DA-13 2b960ffc91f2c8053b036f096ecc952dd4e25b9f | 3 | PASS lokalny: L/K rozszerzenie różniczkowe z jawnie ograniczoną derywacją, każda ewaluacja skończonego układu indeksów m≥1 do L lub E=K⟨a⟩ przedłuża K i zachowuje derywację; warunki własności uniwersalnej spełnione. |

37/37 jawnych wystąpień zgodnych w zakresie wpływu napraw. Nie wykryto koniecznej zmiany TeX wynikającej z uzupełnienia hipotez. Nie jest to dowód pełnego braku niejawnych zależności; globalny audyt pozostaje odrębny. Historycznych dependency_blobs nie zastępuje się nowymi w zapisach wcześniejszych przebiegów. DA-13 zachowuje otwarty odbiór techniczny. DK-01 DA-05–13 pozostaje w dotychczasowym stanie; 05–08 następna partia R3/S3.

CI: istniejący .github/workflows/differential-algebra-validation.yml obejmuje manifest DA, kompilację domknięcia AA/TG/DA/RT i log DA; push ograniczony do ITER6, workflow_dispatch dopuszczony. Znacznik .github/ci-requests/differential-algebra-validation.json wymaga osobnego commitu z reviewed_sha jedynego rodzica. Nie uruchomiono CI na staging, brak checkoutu i wizualnego PDF. Przed znacznikiem uzgodnić aktualny ITER6 i wspólne rejestry bez nadpisywania równoległych wpisów.
