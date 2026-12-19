# AA-01–04 — pierwsza czysta stabilizacja czterech dodatkowych jednostek DK-01

Właściciel AA-DK01-R3S3-2026-12-08. Przypięty ref 36b48b0a99be6d3547f7b491c0f8365f779f8037, plan c9377044c64e9c67b3999d36a4ee48a445c97981. Bloby zgodne z raportem 714a0e3186107edbd4045f7da914e4e60f12bda8: AA-01 21bcc5baacf3af094ee75e096a953b20a2dea58a; AA-02 add7183ff44a6b951818109fc2b00bd92425c367; AA-03 11b4178f0c6a9959a97d7f23799c1a45c0f58a95; AA-04 f299ba1e7a1028e7aabf6c6e98b8aab5a3bdbb1c.

## Odczyt jednostek

| ID | Wiersze aktualne | R3 | S3 | Wynik |
|---|---|---|---|---|
| AA02-DK-P01 | AA-02 211–223 | PASS | PASS | Wniosek aa:wn:rzad-dzieli (164–178) dotyczy dowolnej grupy skończonej. Dzielniki 2p to 1,2,p,2p, również p=2 po usunięciu powtórzenia. Teza nie przypisuje istnienia elementów wszystkich rzędów. |
| AA02-DK-P02 | AA-02 733–776 | PASS | PASS | N normalna w G i zawarta w H, wobec tego iloraz H/N jest podgrupą G/N z tym samym mnożeniem warstw. Dla dowolnego K≤G/N przeciwobraz przez q jest podgrupą, zawiera N, a surjektywność q zapewnia odwrotność przyporządkowań. Normalność przenosi się w obie strony przez sprzężenie i równość przeciwobrazu. Uwzględniono N=G, N={e}, H=N. Nie potrzeba dodatkowej normalności H w samym twierdzeniu o bijekcji. |
| AA04-DK-P01 | AA-04 60–116 | PASS | PASS | Zbiór krotek z iloczynem e ma |G|^(p−1) elementów, przesunięcie zachowuje go również w grupie nieprzemiennej przez sprzężenie. T^p=id daje odwracalność i sens całkowitych potęg; działanie t^j przez T^j niezależne od wykładnika modulo p. Punkt stały generatora odpowiada krotce stałej, liczba punktów stałych jest dodatnią wielokrotnością p. Nie wymaga się wiernego działania. |
| AA04-DK-P02 | AA-04 728–769 | PASS | PASS | Zbiór warstw X ma p elementów, nie musi być grupą. T_g jest permutacją X; bijekcja b przenosi działanie do S_p, sprzężenie zachowuje składanie i jądro. Przechodniość obrazu daje p∣|K|, Lagrange i pierwszy izomorfizm dają podzielności przez p! i |G|. Minimalność p i wykładnik p w p! dają |K|=p. Jądro zawiera się w H i ma ten sam rząd, stąd normalność. |

Sprawdzone bezpośrednie konteksty: AA-02 145–193,504–547; AA-04 38–58; AA-03 13–50,222–241,259–290. Odczyt potwierdza zgodność typów, hipotez, konstrukcji i zastosowań wcześniejszych wyników. Nie znaleziono nowego defektu w tym zakresie. T1 4/4, T2 0/4, sceptyczny odbiór 0/4. Nie powtarzano 27 wcześniej odebranych jednostek ani ich rachunków. Wszystkie cztery bloby zgodne, źródła TeX bez zmian. Nie wykonano CI/PDF, nie zmieniono formalnych rejestrów i manifestów. Konwencja pustej półgrupy i formalne domknięcie mapy DK-01 pozostają otwarte. Następny krok: drugi czysty odczyt czterech dodatkowych jednostek, następnie odrębny sceptyczny odbiór.
