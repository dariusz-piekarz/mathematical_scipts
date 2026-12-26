# DT-23 — odczyt DG-01 i korekta terminologiczna, 04.12.2026

Źródło: chapters/pl/distribution_theory/23-zbiory-falowe.tex. Blob przed: f1f615ca28389edb13b9ba96251830c3d0956658; po: 52ebb4595399912f03b7ca47df1f9b432d143c88. Odczytano pełne źródło (2090 linii), 16 bloków proof, 9 przykładów, 3 diagramy. Zależności DT-02–07, DT-09–10, DT-16 i DT-22 zgodne z raportem naprawczym. Nie zaliczamy odczytu jako pierwszego czystego audytu ogólnego, gdyż wykryto konieczne korekty terminologiczne.

## Kontrola matematyczna
- Lokalizacja: wspólny nośnik testów i seminormy D_K uzasadniają przedłużenie zerem i różniczkowanie; normalizacja c_d w splocie poprawna. Dla małych przesunięć kierunku stosuje się dodatnią odległość od dopełnienia stożka, dla dużych wykładnik N+2m+d+1 pozostawia całkowalną wagę.
- Projekcja: skończone pokrycie sfery i wspólne odcięcie, następnie odwrócenie Fouriera z całkowalnymi momentami i Fubini. Lokalność, sumy, mnożenie, pochodne i sprzężenie: prawidłowe inkluzje i odwrócenie znaku kowektora przy sprzężeniu.
- Faza niestacjonarna: po normalizacji R pochodne współczynników operatora całkującego przez części są O(R^-1), brak wyrazów brzegowych. Przy dyfeomorfizmie gradient nie znika na zwartej rodzinie znormalizowanej; dla małego eta stosuje się osobne oszacowanie. Czynnik c_d² i zniesienie jakobianu po podstawieniu poprawne. Odwrotna inkluzja przez F^{-1}; reguła łańcuchowa przenosi kowektory między mapami.
- Iloczyn: rozdzielenie zamkniętych stożków A i -B daje |eta+zeta| >= c(|eta|+|zeta|). W części odległej przynajmniej jeden czynnik szybko zanika, co daje całkowalność i ciągłość splotu; Tonelli uzasadnia podwójne parowanie. Niezależne jądra o całce 1 mają mnożniki ograniczone normami L¹, niekoniecznie przez 1. Lokalność regularyzacji daje niezależność od odcięć i sklejanie, zgodność z gładkim czynnikiem przez zbieżność testów w D_K. W oszacowaniu WF iloczynu malejące stożki i wspólna stała rozdzielenia ograniczają składowe sumy; zwartość nośnika Q i ciągłość h uzasadniają ponowną lokalizację.
- Przykłady: delta ma stały moduł transformaty; Heaviside daje granicę |xi|*|Hhat|=c_1; PV jest rzeczywista i niegładka w 0. Hiperpłaszczyzna i podrozmaitość: kierunki konormalne, dodatni współczynnik gęstości nie zmienia WF. Dla osi iloczyn marginalnych jąder po zmianie zmiennych daje deltę w przecięciu, a skończony rozkład jedności uzasadnia dowolny test. H²=H, regularizowane delta² rozbieżne. Wartości brzegowe: u^+=pv(1/x)-i*pi*delta, szybki zanik przy ujemnych xi, granica -i*sqrt(2*pi) przy dodatnich xi; u^- ma kierunki przeciwne. Kwadraty spełniają -(pochodna u), mieszany iloczyn regularizowany rozbiega się. Wszystkie dziewięć przykładów zachowano, bez rozbudowy; nie wykonano odrębnego zaliczenia stabilizacji przykładów.
- Rysunki: trzy źródła TikZ, zgodność kierunków konormalnych, sumy kowektorów i jednostronnych promieni z tekstem. Oględziny PDF otwarte.

## Korekty
Sześć lokalnych zastąpień „mapa” przez „odwzorowanie” poza znaczeniem mapy współrzędnych: ciągłość mnożenia i ograniczenia testów; gładkie F w lemacie o fazie; odwzorowanie znormalizowanych kierunków (dwa miejsca); odwzorowanie transponowane; liniowe odwzorowania przejścia we włóknach. Zachowano wszystkie mapy współrzędnych. Bez zmiany wzorów, hipotez, przykładów, etykiet, odsyłaczy i rysunków. Porównano sześć dokładnych zamian oraz sekwencje środowisk, etykiet i odsyłaczy; 29 etykiet i 27 wewnętrznych odsyłaczy.

## Zależności
chapters/pl/distribution_theory/01-przestrzenie-funkcji-gladkich-i-schwartza.tex: 4ffef9134b31be75daf4d26c07d4baf70ab90448
chapters/pl/distribution_theory/02-funkcje-testowe-i-scisle-granice-induktywne.tex: 641eb73f55994c6fb71fad389a2997d3c8ccc1de
chapters/pl/distribution_theory/03-przestrzen-dystrybucji-i-topologie.tex: 332c62d9eccd6b590c69242f6033b953fbb997bd
chapters/pl/distribution_theory/04-lokalnosc-nosniki-i-przedluzanie.tex: 90721ae4092ec7edfd0bc8b90232f71d176464e5
chapters/pl/distribution_theory/05-pochodne-dystrybucyjne-i-transpozycja-operatorow.tex: c6c6a4acd43aa160438236599faceab0bbe95bad
chapters/pl/distribution_theory/06-dystrybucje-o-zwartym-nosniku.tex: e3b0e34782710d3ab3c32b024c2680459382dbc4
chapters/pl/distribution_theory/07-splot-dystrybucji-i-regularyzacja.tex: 3a7c49fb086bc2ff9da2e3e8923991fc1e294087
chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex: 19604981bfd7bdb9f377169abf13b134244628d9
chapters/pl/distribution_theory/10-dystrybucje-temperowane-i-fourier.tex: c404a71c4f029968538eab07a92fd5a4ef14516e
chapters/pl/distribution_theory/16-transformata-dystrybucji-o-zwartym-nosniku.tex: d165f9fbe2b766891a19e01333d1a4c114ea65b1
chapters/pl/distribution_theory/22-dystrybucje-na-rozmaitosciach.tex: 53b560518e54d33d10a044086330201a76d402e4

## Status
0/2 czystych odczytów ogólnych; sceptyczny i CI/PDF otwarte. E2 pozostaje, bez nadania E3. Następnie pierwszy pełny czysty audyt poprawionego źródła. Nie uruchomiono pełnego CI przed stabilizacją.
