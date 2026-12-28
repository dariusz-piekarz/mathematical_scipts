# Etap 80 — audyt naprawczy DG4-12/14 i delty DG4-13 (GW-28)

Data: 28.12.2026. Migawka odczytu `f35d009520c5f1149a56dde96e6d06baac82fa2d`; podstawa zapisu `0cf6b762f4eb47e31a07978046b9dd729af58972`. Przed zapisem ponownie porównano bloby kandydatów, zależności i planu/mapy na aktualnym HEAD, bez rozbieżności. Nie ponawiano odbiorów historycznych i nie dodawano przykładów.

## Rozliczenie merytoryczne

**DG4-12 — 13 grup.** kontekst, notacja klasy i orientacja; klasy charakterystyczne i torsja; PSC: ustalona struktura, test i typy; PSC: notacja; PSC: wykluczenie i normy; PSC: otwarta kula i generyczność; PSC: dowolna struktura; Taubes: definicja zgodności i klasa; Taubes: wiązki, sprzężenie; Taubes: oba indeksy; włókno: normalna i hipoteza symplektyczna; wniosek: domknięcie hipotez; uzasadnienie rozszerzenia zgodnego J. Wyraźnie oddzielono charakterystyczność w sensie formy przecięcia od podniesienia w2 przy torsji. W dowodzie zaniku przy dodatniej krzywiźnie skalarnej ustalono strukturę wymiaru zero, typ danych, normalizację działania Clifforda, całkowanie przez części, oszacowanie wyrazu hermitowskiego i gęstość perturbacji regularnych poza ścianą. Twierdzenie Taubesa zachowano jako wynik zewnętrzny; wskazano konkretne struktury, wyznacznik i rachunek indeksu. Dla włókna symplektycznego uzasadniono trywialność wiązki normalnej i dobór zgodnego J.

**DG4-14 — 16 grup.** notacja indeksu i klas; standardowe osadzenie i orientacja sklejenia; orientacje dodatnich podprzestrzeni; warunki podniesienia i rachunek znaku; źródło: charakterystyczne podniesienia i wymiar; van Kampen i abelianizacja; przykład: podstawienie indeksu; macierz i dane parowań; Mayer–Vietoris, dualność i ortogonalność; rachunek końcowy w formie jawnej; C2: orientacja i sklejenie; C2: kongruencja i klasa charakterystyczna; E4: liczby Bettiego; E4: dziedzina klasy i pierścień grupowy; E4: geometria i niesprzeczność warunku; E4: faktyczny wniosek i unikatowość zstępowania. Rozdzielono orientacje brzegowe, klasy wyznacznikowe i struktury, po abelianizacji wyprowadzono brak torsji na dopełnieniu przy prostej spójności obu zamkniętych rozmaitości. Wyprowadzono dokładnie znak różnicy wymiarów i rachunek formy przecięcia przy użyciu MV, kohomologii względnej oraz dualności Poincarégo–Lefschetza. Konieczny warunek wymiarowy nie zastępuje analitycznej formuły sklejenia. W E(4) poprawiono dziedzinę PD klasy włókna, typ pierścienia grupowego, identyfikację i unikatowość klas zstępujących na Y. 

**DG4-13 — 1 grupa naprawy.** Porównanie z blobem `685e70d3edf35c972a129a31fbe4c4a5295bf888` potwierdza wyłącznie zmianę tras/tekstu odsyłaczy w etapie 75. Zweryfikowano 11/11 nowych lub zmienionych odsyłaczy; odsyłacz do małych perturbacji przekierowano bezpośrednio do DG4-11::prop:gw29-small-chamber zamiast TD4-12, zgodnie ze stanem po etapie 79. Bez ingerencji w odebrane dowody DG4-13, bez powtarzania 14 pozostałych odsyłaczy.

## Wyniki zewnętrzne

Zweryfikowano źródłowe hipotezy i kierunki: C. H. Taubes, *The Seiberg–Witten invariants and symplectic forms*, MRL 1 (1994), 809–822, twierdzenie główne i początek §1 (https://intlpress.com/site/pub/files/_fulltext/journals/mrl/1994/0001/0006/MRL-1994-0001-0006-a015.pdf); R. Fintushel, R. J. Stern, *Rational blowdowns of smooth 4-manifolds*, arXiv:alg-geom/9505018v1, tw. 8.2, 8.4, wn. 8.5 (https://arxiv.org/pdf/alg-geom/9505018); *Six lectures on four 4-manifolds*, arXiv:math/0610700v2, wykład 4, §2–3, s. 29–30 (https://arxiv.org/pdf/math/0610700). Dowody analitycznych twierdzeń Taubesa i FS pozostają jawnie zewnętrzne. Nie rozszerzano formuły na nieudowodnione przypadki.

## Kontrole

| Właściciel | Stary → nowy blob | Etykiety | Lokalne | Kwalifikowane sprawdzone |
|---|---|---:|---:|---:|
| DG4-12 | `2c460653343602ab1287e62eb582710e33b584d1` → `95172a55ea6bc612a1706e406fa039a7a2332531` | 4/4 | 0/0 | 15/15 |
| DG4-14 | `15e5ea524fb54c51765570bda299bcc19b9811a7` → `fc679dcb1fccd0b36f048f0dcf9bdd2d84a5fec7` | 5/5 | 3/3 | 13/13 |
| DG4-13 | `9f92ba7b3fc161502f76144b6429385f0f022bd5` → `29a35eadb4a4ef46514f308fe714e081272b39e9` | 18/18 | 15/15 | 11/11 |

27/27 etykiet niezmienionych (9 w DG4-12/14, w tym 7 historycznych GW i 2 kotwice DG4; 18 w DG4-13), 18/18 lokalnych. 39/39 kwalifikowanych źródłowo (38 fizycznych nieaktywnych, 1 przyszły kontekst TG3-08 istnieje w GW-66, blob `a3214d07f7fd2b33b399576b10421cf2aaa3dd9e`, jeszcze nie w aktywnym właścicielu). 4/4 przychodzących z DG4-11 i TD4-12/14 do DG4-12/13/14; kontrakty pozostałych wzajemnych odsyłaczy sprawdzone w zakresie delty. Środowiska, klamry, kolejność etykiet i rodzaje jednostek zachowane. Brak TikZ w trzech plikach, bez zmian ilustracji. 201 dokładnych podstawień kryterium kongruencji dla m od −100 do 100; 347 par p,n dla 2 ≤ p ≤ 40 i n|p², warunek gcd(p,n)=1 równoważny n=1; 0 rozbieżności. E(4): e=48, σ=−32; po kontrakcji e=47, σ=−31, b2+=7; kwadrat klasy zstępującej 1. Kontrole arytmetyczne są uzupełnieniem dowodów.

Nie jest to formalne E3, DG-01 ani DK-01; nie uruchamiano produkcyjnego resolvera, CI/PDF ani nie aktywowano kandydatów. Stan migracji: 10/16 całych źródeł residualnych, 188/254 etykiet, 20/27 TikZ.

## Następnie

Wspólny E3/DG-01 delty i brakującego pokrycia DG4-01/04/09/10/11/12/14, TD4-02/14 oraz zmienionych kontraktów DG4-13; następnie S3/R3 z DK-01 i odbiór techniczny.
