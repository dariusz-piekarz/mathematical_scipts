# DT-25 — pierwsza czysta stabilizacja, 04.12.2026

Pełny ponowny odczyt 1653 linii na blobie cc6cd37bfc047d52917768d55132c699ae19d21d; po korektach dc1ec8b77c53e34fec9aaffd2bd25dc40241. Nie stwierdzono potrzeby zmian źródłowych.

## Kontrola matematyczna
- Wzór Bromwicha w L¹: właściwe współczynniki, całkowalność transformaty jako osobna hipoteza, ciągły reprezentant i oszacowanie ważone jednostajne.
- Dirichlet i Dini: zanik ogonów niezależny od tłumienia, Fubini na ograniczonym przedziale częstotliwości, poprawne stałe w jądrze i średnia granic jednostronnych. Warunek Höldera zachowany po mnożeniu przez wagę.
- Dirichlet–Jordan: K_R'=-sin(Ru)/u, K_R(eta)=0; całkowanie przez części Riemanna–Stieltjesa poprawne nawet dla nieciągłej monotonicznej h. Oszacowanie 3h(eta) i rozkład Jordana uzasadniają granicę bez założenia Diniego. Poprawiona terminologia pozostaje zgodna z argumentem.
- L²: obcięcie widma należy do L¹ i L², czynnik 1/(2*pi) w kwadracie normy błędu poprawny, wybrany podciąg daje zbieżność prawie wszędzie.
- Kontury: właściwa orientacja obu domknięć, znak różnicy B_b-B_a, odróżnienie granicy wzdłuż ciągu od pełnej. Przy zaniku szybszym od 1/R dopuszczono t=0, przy O(1/R) wymagany ścisły znak t. Wartość C/2 dla różnicy stopni 1 wynika z odjęcia C/(s+p).
- Wszystkie dziewięć przykładów zachowuje poprawność; w przykładzie opóźnionej wykładniczej jawny warunek a>-p daje q=a+p>0, prostą po prawej od bieguna -p oraz poprawne oszacowanie |s+p|>=|s-a|/2 dla |s-a|>=2q. Wybór konturu zależy od t-h; dla t=h bezpośrednio arctan(R/q)/pi -> 1/2. Potwierdzono poprawiony przykład bez dalszych zmian. Odrębny ponowny audyt pozostałych ośmiu przykładów nie jest potrzebny.

## Integralność
27 unikatowych etykiet, 29 ref i 6 atlasref, wszystkie cele obecne; 15 dowodów, 9 przykładów, 3 diagramy, 79 poleceń int z obszarem, środowiska poprawnie zagnieżdżone. Diagramy sprawdzone źródłowo. Zależności niezmienione:
- chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex: 19604981bfd7bdb9f377169abf13b134244628d9
- chapters/pl/distribution_theory/11-plancherel-i-zgodnosc-transformat.tex: f98dda3812c594d9ed423cae9899c85c06e1c9f1
- chapters/pl/distribution_theory/24-transformacja-laplacea.tex: 4ca5266db90c42893873bc17bd14dc7890e701c5

**Stabilizacja ogólna 1/2 PASS.** Potwierdzono korektę przykładu 9, merytoryczny przegląd przykładów zakończony. Formalne E3, CI i odbiór wizualny PDF pozostają otwarte. Nie uruchomiono CI ręcznie.
