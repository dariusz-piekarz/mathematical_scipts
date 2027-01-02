# AM1-18 — integracja uzupełnień trygonometrycznych (2026-12-04)

## Zakres
Pięć nowych wniosków z dowodami: wzory połowy argumentu i iloczynów, wzory redukcyjne, tożsamości tangensa i cotangensa, złożenia z funkcjami cyklometrycznymi, symetrie i granice funkcji cyklometrycznych. Wstawiono trzy bloki w odpowiednich sekcjach, bez zmian pozostałych fragmentów. Zachowano wszystkie 26 dotychczasowych etykiet, dodano 5:
- ma1:cor:trig-half-product
- ma1:cor:trig-reduction
- ma1:cor:tan-cot-identities
- ma1:cor:inverse-trig-compositions
- ma1:cor:inverse-trig-boundary

## Dowody i audyty
Lokalny projekt AM1-18-trygonometryczne-projekt-v2.tex: SHA-256 8fc3a3bff746b3b4020bd0912f22f2afb5837bcd9424c3de2b2c8641c304f094 (według lokalnego raportu AM1-18-trygonometryczne-audyt-2plus1.md). Raport dokumentuje 2+1 odczytów w jednej iteracji, bez koniecznych poprawek, oraz 788 asercji numerycznych. Nie jest to niezależna recenzja ludzka. Przenoszone bloki potwierdzono identycznymi skrótami obiektów Git:
- A: 05032ad60bdd01259108eadb2b2156186d87efda
- B: 7b30ec2574dcc497a110a179c2ab8b44a257bafe
- C: f629db4ebca2751de6a49ea1df340b5858ec8c4d

AM1-18: 948fdfc9400a00bd7fb1516c188b2e18ef22028d → 7df8819f3e7fa53a3106e9ff5c41877bac89ac0d.
Zależności, niezmienione:
- 03-ciala-uporzadkowane-i-zupelnosc.tex: 605063206c9afbd7f28583d7be827f38d2f81607
- 14-granica-funkcji.tex: 2c5802f765dac22176d1ea2def07fba9c1794af7
- 17-funkcje-monotoniczne.tex: 4cd1bac718427e66e10bfd67dea13dc24f58d4da
- 20-pochodna.tex: 2390cd4ae30bb3a6fc18a35ab60379330c4c03e0
- 30-metody-calkowania.tex: 2e9702ef84386b7a667f7bb7ba8e69327872aaa3

AM1-20 i AM1-30 nie zmieniono: istniejące dowody pozostają poprawne; ich ewentualne skrócenie przez odsyłacze wymaga osobnego uzgodnienia i kontroli. Nie powtarzano stabilizacji identycznych bloków po wstawieniu.

## Ograniczenia
To odbiór projektu, nie całego rozdziału. Brak uzgodnienia nowych przykładów obliczeniowych; E0 pozostawiono bez zmian. Rejestr szczegółowości i inwentarz aktualizują jeden wpis. CI, finalny PDF, globalna unikatowość etykiet i formalny odbiór DG-01/E3 otwarte. Nie zweryfikowano osobnego lokalnego planu. Poprzedni raport: audits/mathematical_analysis_i/2026-12-04-AM1-18-24-26-wykladnicze-logarytmy-integracja.md.
