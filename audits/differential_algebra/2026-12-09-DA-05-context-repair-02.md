# DA-05 — ponowna kontrola kontekstów

2026-12-09, DA-owner, baza 1ed0861b2bea6af1e1aedd3af661d7e3a874e249. Odczyt źródła 950 wierszy w trzech partiach. 44 lokalnych zmian, 0ef9cc1170e2b18b4582edd1788fda6fb99cc9d1 -> 727df7ec9ed0345022bdb511849dd683b7688179, etykiety 31/31 zachowane, manifest przeliczony.

| Zakres | Naprawa i odczyt zmienionych jednostek |
|---|---|
| Układy, przestrzeń rozwiązań, Abel | Jawne K,L,n,A,Y, M_n i GL_n, D na wektorach i macierzach, C_L, ślad, iteraty. Równość przestrzeni rozwiązań bez niejasnego U(C_L)^n. |
| PV i konstrukcja pierścienia | Jawna różniczkowa K-algebra z jedynką i zanurzeniem K, ciało ułamków i przedłużenie derywacji, typy S,I,X,U, konstrukcja D na lokalizacji i argument Zorna. Odwracalność U w ilorazie wynika z odwracalności det X. Głębokie twierdzenia nadal cytowane. |
| Grupa i odpowiedniość | D na E, sigma i jej działanie na współczynnikach U, generowanie E, topologia Zariskiego, jawne K,E,n,A,U,G,H,F oraz grupa Aut_D(E/F). |
| Przykłady | R jako pierścień różniczkowy, niepusty J, G i E w każdej konstrukcji, definicje grup G_m/G_a, jawne macierze A, reszta z DA-01. Rachunki bez zmiany. |
| Liouvillowskość | Typ ciała bazowego, długość wieży, pole rozwiązania, jawny q,r. W przykładzie Gaussa wszystkie elementy w jednym ciele zarodków: K(t,F) ma C jako ciało stałych i DF=t, więc krok jest dozwolony bez założenia przestępności F. |
| Airy | L i r, zakres i współczynniki Puiseux, jawna normalizacja U, identyfikacja G z rho_U(G), niezmiennicza prosta W i typ reprezentacji algebry Liego. |

Lokalna rewalidacja przy przygotowaniu zmian: R3/S3 w zmienionych zakresach; jawne dane nie zmieniają równań ani tez; w przykładzie Gaussa argument o stałych wynika bezpośrednio z osadzenia w ciele zarodków i obejmuje oba przypadki algebraiczności F. Historyczne E3/DG-01 pozostają zachowane; bez ponownego 2+1 i rachunków. Nie deklarowano pełnej nowej bramki DK-01 ani wykonawczego CLI. Rejestry i CI/PDF na nowym blobie otwarte. Następnie DA-06.
