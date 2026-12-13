# AZ1-04 — pierwsza stabilizacja, partia 2/3 (sekcja 3)

10.12.2026. Wejście a3a077eef15766d85f192debe7f5d405c48944f9, blob 059e3ade09bfe6f1c89a98e166491d271a61fd65 bez zmian. AGENTS 618c1b2f9e100ef6d42383c81d6e18c3a866d656, dokumenty §1, plan, rejestry ponownie pobrano; zgodne z poprzednią partią. Odrębny od audytu naprawczego odczyt wierszy 563–863, 7 grup, 5 dowodów. Zależności AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85, AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0, AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2, AA-25 ebe32d859d5edbd97fec65bb2d9ab9623740fba6 zgodne. Bezpośrednie zależności lokalne na tym samym blobie co poprzednia stabilizacja; nie ponawiano ich dowodów.

| Jednostka (wiersze aktualnego źródła) | R3 | S3 | Dowód kontroli |
|---|---|---|---|
| 563–581 definicja | PASS | PASS | Rozłączne typy, dodatni rzeczywisty promień, niezerowy kierunek, wykluczone degeneracje. |
| 583–615 notacja hermitowska | PASS | PASS | Rozmiary m×n i n×m, zakres indeksów, sprzężenie kolumny, rzeczywiste współczynniki przekątnej, typ formy, antyliniowość pierwszego argumentu, rzeczywistość q_H. |
| 616–711 reprezentacja | PASS | PASS | Skalowanie przez moduł do kwadratu; reprezentanci (z,1), (1,0); poprawne sprzężenie β. Przy α≠0 środek −barβ/α i dodatni promień również przy α<0; przy α=0 β≠0 i kierunek i/β. Odwrotna konstrukcja: det=−r² dla okręgu, β=−i/(2u), γ=−Im(z0/u), det=−|β|² dla prostej. Poprawny znak Re(−iw)=Im w; ∞ dokładnie gdy α=0. |
| 713–765 zachowanie okręgów | PASS | PASS | Kongruencja przez odwrotność, hermitowskość, det H'=det H/|det A|²<0; A⁻¹u niezerowy, równość form i równoważność przynależności również dla w=∞. |
| 767–785 rozpoznanie obrazu | PASS | PASS | Zawieranie ∞ przez obraz równoważne przynależności jedynego przeciwobrazu ∞ do K. |
| 787–828 trzy punkty | PASS | PASS | Normalizacja do 1,0,∞ i odwrotność Möbiusa; istnienie przez przeciwobraz prostej rzeczywistej. Jednoznaczność: przesunięcie t−t0 przebiega R, z 1 w prostej wynika rzeczywisty niezerowy kierunek; bijektywność N. |
| 830–863 kryterium dwustosunku | PASS | PASS | Cztery punkty parami różne, jawna konwencja N; przynależność do jedynego okręgu przez trzy punkty równoważna wartości w R∪{∞}; z≠z3 wyklucza ∞ przez bijektywność, również gdy jeden z pierwotnych punktów jest ∞. |

Pierwsza czysta stabilizacja 7/7 grup, 5/5 dowodów; zero nowych defektów R3, S3 i DG-01 wymagających zmian. Zachowane wyniki statyki na identycznym blobie i zależnościach: 35 etykiet, 52/52 lokalnych i 13/13 kwalifikowanych wystąpień, 9 celów. Narastająco 21/37 grup, 12/20 dowodów, 3/5 sekcji, 863/1641 wierszy. Pełne rundy 0/2. Bez zmian TeX, nowych przykładów, aktywacji, formalnych awansów, CI/PDF i ITER6. Pełne archiwa, resolver i rejestry centralne otwarte. Następnie pierwsza stabilizacja sekcji 4–5 (16 grup, 8 dowodów).
