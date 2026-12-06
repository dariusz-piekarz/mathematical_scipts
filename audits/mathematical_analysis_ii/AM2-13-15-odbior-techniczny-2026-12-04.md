# AM2-13–15 — odbiór techniczny i ponowny odbiór AM2-06 (04.12.2026)

PDF artefaktu 15840638960, CI 47334380201, commit 2ab96769630117c4403e24d32663ae11de706771. Przejrzano render wszystkich 25 stron PDF 113–137 (drukowane 106–130), po maksymalnie pięć stron w arkuszu. Brak ciągów ?? w ekstrakcji tekstu. Sześć rysunków statycznych i cztery listingi. Nie stwierdzono widocznych obcięć wzorów, nachodzenia elementów ani nieczytelnych podpisów.

- AM2-13, blob cd3fe237f86b4ee295d26e5e544212328cece406, PDF 113–118: siedem przykładów, dwa rysunki (granice wzdłuż krzywych, trzy drogi); czytelne oznaczenia. Listing: powierzchnia x²y/(x⁴+y²) z NaN w początku i markerem f(0,0)=0, dwie gałęzie y=x² na wysokości 1/2. Sprawdzono źródło, nie wykonano testu HTML/WebGL.
- AM2-14, blob 04b909f1f10cda3f02f86018c5e4cffa028f2434, PDF 119–125: pięć przykładów, dwa rysunki (przekrój i styczna oraz powierzchnia). Listing: 73 kąty, pięć śladów na stan, domyślny kąt 45°, pochodna cos θ+sin θ, przekrój (cos²θ+2sin²θ)t²+(cos θ+sin θ)t. Kontrola źródłowa; test działania suwaka i WebGL nieprzeprowadzony.
- AM2-15, blob 3c120e15c80c918a43110d6079cd693308ae87ff, PDF 126–137: sześć przykładów, dwa rysunki (iloraz reszty i płaszczyzna styczna); poprawny układ, ostatnia strona częściowo pusta. Pierwszy listing: iloraz |x³y|/((x⁴+y²)√(x²+y²)), na y=x² wartość 1/(2√(1+x²)). Drugi: płaszczyzna 2ax+4by−a²−2b², punkt (a,b,a²+2b²), gradient (2a,4b); dwa niezależne suwaki. Kontrola źródłowa; nie potwierdzono działania suwaków i WebGL. 

Nie nadano E3 AM2-13–15 z powodu nieprzeprowadzonych testów wykonania/interakcji. Wcześniejsze próby Chromium były blokowane w tym środowisku. Bez zmian źródłowych.

## AM2-06 — ponowny odbiór po korekcie odsyłaczy

CI 47338501694, job 145059930445, commit 9628021cce8482b9a19c12383fcb96d2284bdb0d: wszystkie etapy PASS, w tym kompilacja książki i rysunków TikZ. Artefakt 15842668036, PDF 426 stron. Ponownie przejrzano wszystkie siedem stron PDF 51–57. Na stronie 51 poprawnie wyświetla się odwołanie do twierdzeń Tonellego i Fubiniego (ME 12), bez technicznych nazw etykiet. Brak ??, zachowana paginacja i czytelność. Nowy blob a44eae77a50ba23a3df43f18da495609a50e40cd. E3. Ekstrakcja tekstu stron 113–137 identyczna w obu artefaktach.
