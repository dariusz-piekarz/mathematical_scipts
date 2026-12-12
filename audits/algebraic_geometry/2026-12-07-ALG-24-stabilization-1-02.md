# ALG-24 — pierwsza stabilizacja, partia 02 (07.12.2026)

Odczyt §4–5 oraz §7–10: 11 środowisk dowodowych. Blob źródłowy 69cb57d6eaf556d94f47f5a086ee2cd0077718bc, niezmieniony. Liczba etykiet: 43. ALG-16 be2c6dc74a77c5958f813b2b8f46c142f45676f7 oraz ALG-20 858838fd5b94ac132e5f94320e3febdce69ae0d0 zgodne z repair-02; sprawdzono deklaracje wykorzystywanych wyników.

| Sekcja | Wynik | Uzasadnienie |
|---|---|---|
| 4 | PASS | Definicja ideału poprzedza użycie; faktoryzacja przez niezmienniki, lokalny rzut Reynoldsa i rozdzielenie przez sumę równą 1. |
| 5 | PASS | Lokalizacja niezmienników również dla nieskończenie wymiarowego komodułu; obraz V(I), niezmienniczość morfizmu i definicja R uzupełnione; jedyność orbity z rozdzielenia i istnienia orbity domkniętej w każdym domknięciu. |
| 7 | PASS | Kocykl dla cofniętych snopów; dokładność tensorowania nad k w skończonym pokryciu afinicznym; reprezentacja i zgodność z mnożeniem na poziomie komodułu. |
| 8 | PASS | Przypadek pusty; reszty wykładników dają skończony moduł nad standardowo stopniowaną podalgebrą; grupowanie czynników daje generowanie Veronese'a w stopniu jeden. Lokalizacja i sklejanie na D_+(st), nasycenie map oraz własności dobrego ilorazu lokalne na celu. Domknięcia orbit w zamkniętym włóknie nie opuszczają mapy. |
| 9 | PASS | Argument wymiarowy wyklucza inną orbitę w stabilnym włóknie; półciągłość lokalnego wymiaru włókna zastosowana w przekroju neutralnym; q(D) domknięty. Płaska zmiana ciała zachowuje jądro definiujące niezmienniki, reduktywność i wymiar stabilizatora; argument wymiarowy działa nad K. |
| 10 | PASS | Kryterium waluacyjne i skończona prezentacja dają przedłużenie, a rozdzieloność zgodność. Waga na O(1) jest przeciwna do najmniejszej wagi wektora. Znaki HM i ograniczenie do nietrywialnych kocharakterów w warunku ostrym zgodne z weryfikacją Hoskins w repair-02; nie ponawiano odczytu zewnętrznego źródła. Potęgi wiązki zachowują oba zbiory i skalują wagę. |

Łącznie pierwsza stabilizacja 10/12 sekcji, 15/17 dowodów. Przykłady bez zmian (czysty audyt 1/2, sceptyczny 0/2); nie przeliczano ich ponownie. DG-01 in_progress, formalne E3/DG-01, CI/PDF otwarte. Następnie §11–12 i czysty audyt przykładu rzutowego.
