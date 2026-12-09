# LIE-21 — konstrukcja, partia 02 (09.12.2026)

Właściciel LIE-owner. Szkic drafts/pl/lie_algebras/21-twierdzenie-ado.tex, wejście 0e76b88d7722c5671ba53334f7dc5b67609f25e2, commit e8c1f119da5bae145046c6947bd9c5dde1de64d9, odczytany blob 020afabbf34a40475817bcaf465a081ca8963407. Wcześniejsze dwie sekcje zachowane bez zmian (porównanie prefiksu z commitem 3281a6423a037978e91cde77542d5883f7182e9e). Dodano trzecią sekcję, trzy dowody i trzy etykiety. Łącznie 3/5 grup, 8 dowodów, 10 etykiet, 16/16 różnych celów ref jednoznacznych w odczytanych źródłach, brak lokalnych kolizji etykiet; stos środowisk zrównoważony przed zapisem. Zależności 2/2 zgodne z poprzednią partią: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-18 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a.

## Zakres grupy 3 i kryteria uwzględnione przy pisaniu

| Jednostka | R3 | S3 |
|---|---|---|
| Kontekst sekcji 3 | a skończenie wymiarowa; n ideał a; kanoniczne zanurzenie PBW | U, iloczyn i potęgi podprzestrzeni, jedynka, kontekst lokalny |
| lie:lem:ado-generated-ideal | U n zawarte w n U przez indukcję po długości; dwustronność, minimalność; H^s=n^s U w obie strony | s dodatni, H i n jako podprzestrzenie U, rozpiętości i słowa |
| lie:lem:ado-extend-derivation | wieloliniowość konstrukcji na tensorach, zachowanie relacji, dobre określenie na ilorazie, jednoznaczność; obraz w H przy d(a) zawartym w n | d i D o różnych dziedzinach, reguła Leibniza, tensorowa składowa zerowa i reprezentanci |
| lie:lem:ado-extension — założenia | suma prosta wektorowa, ideał i podalgebra, [h,a] zawarte w n, niezerowa skończenie wymiarowa V, wierność na n, wspólne zerowanie iloczynów | k dodatni, rho i sigma, typy operatorów i kwantyfikatory |
| Krok 1 | pi unitalna, H^k zerowane, I^k zawarte w ker pi, właściwość J i J∩n=0 | pi, I, J, q_J, W, rozpiętości operatorów |
| Krok 2 | wielomiany moniczne dodatniego stopnia, p_i(a_i)^k w J, redukcje wykładników bez zmiany kolejności, a=0 osobno | uporządkowana baza, indeksy, T_i, p_i, f_i, m_i, współczynniki, wymiar |
| Krok 3 | obraz D_y w H, zachowanie I oraz J przez Leibniza, przejście na W, liniowość i zgodność komutatora przez jednoznaczność na generatorach | d_y, D_y, operator na W, argumenty i zasięg ograniczenia; h podalgebra |
| Krok 4 i podsumowanie | sprawdzenie nawiasów mieszanych i znaków, wierność przez 1_W, zerowanie k-krotnych iloczynów; konieczność użycia J zamiast I | L_x, sigma, rozkład x+y, kwantyfikatory, odróżnienie nowej reprezentacji od przedłużenia tej samej przestrzeni |

Uproszczenie względem planu: zamiast przestawiać dowolne słowa z oznaczonymi czynnikami n przy każdym zastosowaniu, udowodniono raz H=nU i H^s=n^sU. Derywacja nie musi zachowywać ker pi; wystarczy zachowywanie I i jego potęgi. Bez nowych przykładów. R3/S3 uwzględniono w konstrukcji; tabela nie stanowi odrębnego czystego odczytu ani formalnego PASS. Audyt naprawczy, stabilizacja 2+1, DK-01, pełny skan archiwów, globalny resolver, P2, CI/PDF i formalne E3/DG-01 otwarte. Bez aktywacji i zmian manifestów, rejestrów oraz inwentaryzacji aktywnej. Następnie grupy 4–5: redukcja przez nilpotentny ideał [g,r]+Z(g), łańcuch w r/n, rozkład Leviego, końcowa wierna reprezentacja i zanurzenie macierzowe. Integracja 18–20 niezależnie.
