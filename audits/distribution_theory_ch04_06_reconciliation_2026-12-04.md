# DT-04–06 — uzgodnienie matematyczne i dodatkowe pokrycie E3/DG-01, 2026-12-04

Uzupełnienie distribution_theory_ch04_06_E3_DG01_2026-12-04.md. Porównano pełne historyczne i aktualne źródła, sprawdzono bloby aktualnego drzewa (ponownie po konflikcie równoległego zapisu).

- DT-04: 90721ae4092ec7edfd0bc8b90232f71d176464e5 bez zmian, 1038 linii.
- DT-05: 75bf3a55bef52f4d79224715e175b754141a5d03 -> c6c6a4acd43aa160438236599faceab0bbe95bad, 1396 linii w obu wersjach; dokładnie trzy zmiany (46, 495, 1101), włożenie -> zanurzenie.
- DT-06: 462658a6b964977ab8421df5a722a3563233f749 -> b85a2ebe6bcf18be1ad9e350c9f18b08c1ee6baa, 586 linii w obu wersjach; dokładnie sześć zmian (99,247,260,282,567,568), włożenie -> zanurzenie oraz mapa/ciągła -> odwzorowanie/ciągłe.

Historyczne audyty 31 dowodów i 17 jawnych przykładów zachowują ważność matematyczną względem tych zmian. Nie powtarzano pełnego 2+1.

Dodatkowy odczyt:
- DT-04: ograniczenie i ciągłość na obu topologiach, brak przedłużenia exp(1/x²) (wspólny K, promień 1/(10n²), dolna granica wykładnicza i wielomianowa górna granica), rozróżnienie sklejania i przedłużania, lokalność ograniczenia rzędu i kryterium przedłużania (Hahn–Banach lokalnie, brak potrzeby zgodności poza U, skończona suma na etapie), jednostajna reszta Taylora w lemacie o dżecie, znaki i współczynniki silniowe oraz dokładny rząd dystrybucji punktowej.
- DT-05: jądro pochodnej na przedziale (test o zerowej całce, zwarta pierwotna), konstrukcja pierwotnej dystrybucji i znak transpozycji; znikanie gradientu (operatory P_j, Fubini, zwartość nośnika pierwotnych, zgodność lokalnych stałych na przecięciach i spójność); uwaga o pojedynczej zerowej pochodnej na produkcie, reprezentacja przez S, ciągłość tensorowania i kontrprzykład y_1; warunki zgodności układu pochodnych nie są bezwarunkowo wystarczające globalnie.
- DT-06: lokalne działanie na funkcjach gładkich, zgodność topologii przy ustalonym nośniku za pomocą odcięcia, także pusty K, domkniętość, ograniczoność rodzin (Banach–Steinhaus, wspólne oszacowanie, przypadek seminormy zerowej i pustego nośnika), charakterystyka zbieżności ciągów (wspólny nośnik także granicy). Bez wykrytych usterek w sprawdzonym zakresie.

Zależności: aktualne DT-01–03 zgodne matematycznie z historycznymi zgodnie z distribution_theory_ch01_03_reconciliation_2026-12-04.md. Sprawdzono cel PDE-07 def:pde7-derivative na blobie dfd8c662d38147ae1a02d655aafdb2d69e24dc22 (znak, liniowe parowanie), AF-10 cor:frechet-barrelled i thm:banach-steinhaus-lcs (właściwe założenia lokalnej wypukłości, Hausdorffa i beczkowości). Nie przeprowadzano audytu wszystkich zależności pośrednich.

Historyczne CI rozdziałów 46315619431, 46316489647, 46317704924 i oględziny 10+13+6 stron według raportów z 29.11. Nie uruchomiono nowego CI, nie oglądano aktualnego PDF. Nie zmieniano formalnych statusów E3/DG-01; pozostaje domknięcie pozostałych jednostek nieoznaczonych i aktualny odbiór techniczny. Bez zmian TeX i nowych przykładów.
