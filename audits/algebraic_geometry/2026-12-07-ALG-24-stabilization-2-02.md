# ALG-24 — druga stabilizacja, partia 02 (07.12.2026)

Ponowny odczyt §12 po korekcie oraz drugi odczyt §5–10 (10 środowisk proof). Źródło 615c7407e5321976c1b82251fc647e16899b9c45, bez zmian. 43 etykiety, 17 środowisk proof. Zależności ALG-16 be2c6dc74a77c5958f813b2b8f46c142f45676f7, ALG-20 858838fd5b94ac132e5f94320e3febdce69ae0d0, ALG-23 1ea1820d0509e6698f9c6d24161eb2278bea3f9c zgodne z ostatnim odczytem; nie ponawiano pełnych audytów.

| Zakres | Wynik | Uzasadnienie |
|---|---|---|
| §12, pierwsza stabilizacja | PASS | Dwa dowody: działanie przez prekompozycję z odwrotnością jest naturalne na rodzinach, a izomorfizmy pełnych przestrzeni sekcji wyznaczają zmianę bazy. Poprawione podsumowanie oddziela hipotezy §8 od dodatkowych warunków §9. Bijekcja klas nie jest utożsamiana z reprezentowalnością funktora. |
| §5 | PASS | Lokalizacja rzutu i niezmienników; dokładność na ilorazie przez ideał; zredukowany iloczyn nad doskonałym ciałem uzasadnia przejście do niezmienniczych podschematów. Domknięte włókna i rozdzielenie obrazów dają istnienie i jednoznaczność domkniętej orbity. |
| §6 | PASS | Surjekcja Hom(V,U)→Hom(U,U) i dokładność niezmienników podnoszą identyczność do ekwiwariantnego rzutu, indukcja na wymiarze daje całkowitą redukowalność. Wniosek nie przenosi reduktywności strukturalnej automatycznie na charakterystykę dodatnią. Korzystano z wcześniejszej weryfikacji źródła Alpera. |
| §7 | PASS | Cofnięcie przez odwrotne działanie i kocykl dają prawy komoduł; skończone pokrycie afiniczne i dokładne tensorowanie zachowują jądro różnic ograniczeń; zgodność z mnożeniem na poziomie snopów. |
| §8 | PASS | Stopień zero równy k, przypadek pusty, skończony moduł nad algebrą generowaną w stopniu jeden i grupowanie czynników w Veronese'em. Lokalizacje stopnia zero, sklejanie i nasycenie map uzasadniają dobry iloraz; zamknięte włókno w jednej mapie pozwala porównać domknięcia orbit. |
| §9 | PASS | Skończony stabilizator daje maksymalny wymiar orbity; brzeg ma mniejszy wymiar. Półciągłość lokalnego wymiaru włókna w przekroju neutralnym uzasadnia domkniętość D, a dobry iloraz domkniętość q(D). Zmiana ciała zachowuje jądro określające niezmienniki, wymiar stabilizatora i reduktywność, więc argument obejmuje punkty geometryczne. |
| §10 | PASS | Kryterium waluacyjne i skończona prezentacja dają przedłużenie do zera, zgodność na przecięciu wynika z rozdzieloności. Waga na O(1) jest przeciwna do najmniejszej wagi wektora, znaki i kwantyfikacja dla nietrywialnych kocharakterów zgodne z odczytem źródła w repair-02. Potęgi wiązki zachowują półstabilność oraz stabilność i skalują wagę. |

Pierwsza stabilizacja 12/12 sekcji, 17/17 dowodów. Druga 10/12 sekcji, 15/17 dowodów. Przykłady czysty audyt 2/2, sceptyczny 0/2; rachunków nie powtarzano. DG-01 in_progress, formalne E3/DG-01 oraz CI/PDF otwarte. Następnie drugi odczyt §11–12 i sceptyczny odczyt teorii §1–4 oraz przykładów zgodnie z procedurą 1+1.
