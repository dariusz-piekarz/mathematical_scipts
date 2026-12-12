# LIE-13 — sceptyczny odbiór teorii i DK-01 (09.12.2026)

Odrębny od czystych odczytów, w tym audits/lie_algebras/2026-12-09-LIE-13-targeted-stabilization-03.md, zapisanych przed niniejszym odczytem. Rewizja 4126d71b44c8711889dead10f41fe7ce2a2cb8c8, chapters/pl/lie_algebras/13-charaktery-formalne-reprezentacji.tex, blob dec2c032ad114e5119a1e1f56224bc9791876515. Zależności 04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; 05 7316c39e9fb5d1f93f24a03157fad02509676d0c; 06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3; 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 11 3a92b587b657eb784db0c6d2c47bf63244fa4994; 12 9bc75d67cb910f72920df49aa20a638275be8075. 6/6 zgodne. 

| Jednostka (wiersze) | R3 | S3 | Sceptyczna kontrola |
|---|---|---|---|
| 1–8 | PASS | PASS | Wykluczenie g=0 jawne; K charakterystyki zero i algebraicznie domknięte, wspólne h, Delta, P, P+, W i działania. Nie utożsamiamy porządku na Z z porządkiem na K. |
| 11–18 | PASS | PASS | Skończone nośniki zamknięte na mnożenie; jednostka e^0, dwuliniowość i prawa pierścienia redukują się do bazy. Rozkład wagowy gwarantuje całkowitość i skończoność, także V=0. |
| 20 | PASS | PASS | Ujemne wykładniki dopuszczone; baza P daje jednoznaczność i bijekcję monomów, nie analityczną funkcję wykładniczą. |
| 22–31 | PASS | PASS | Wspólna algebra i krata dla obu modułów; działania na tensorze i sprzężonej przed użyciem, niezmienniki i augmentacja określone na całej bazie. |
| 32–46 | PASS | PASS | Tensor: mieszane komutatory znikają i bazy wagowe rozpinają cały tensor; zbieżne sumy wag są grupowane. Sprzężona: znak minus oraz odwrócenie kolejności dają właściwy komutator. Korzenie należą do P przez reprezentację dołączoną, każde s_i zachowuje P w obie strony. Niezmienniczość współczynników nie wymaga wyboru reprezentanta orbity; augmentacja zachowuje 1 i mnożenie. |
| 50–59 | PASS | PASS | Relacja ścisła zdefiniowana przed użyciem, suma po P, m to wymiar; dla lambda=0 najwyższy współczynnik 1 i skończony nośnik. Nie zakładamy dodatniości wszystkich wag. |
| 60–62 | PASS | PASS | Projekcje zachowują R(lambda), stąd iloraz rozkładu jest rozkładem wagowym, bez nowych wag. Wektor najwyższy nie znika; skończoność wymiaru pochodzi z LIE-12. |
| 64–67 | PASS | PASS | Teza dotyczy bazy grupy abelowej, nie bazy algebraicznej pierścienia, i tych samych h, Delta, P, W. |
| 68–76 | PASS | PASS | Macierz korzeni jest całkowita i odwracalna również nad R, bez zakładania uporządkowania K. Nieujemność wysokości dominujących: LIE-12 sumuje orbitę w Q i daje |W|lambda jako nieujemną kombinację korzeni prostych (mu=lambda jest wagą Q). Maksymalna waga niezmienniczego nośnika dominuje przez odbicie zwiększające wysokość; ujemne współczynniki nie przeszkadzają. Eliminacja nie dodaje innych wag na tym samym poziomie, liczba wag na poziomie jest skończona, poziomy należą do dyskretnego D^{-1}Z i są ograniczone od dołu przez 0 dla niezerowej reszty. Niezależność: przy remisie wysokości inny najwyższy składnik nie może wnieść tej samej wagi; wszystkie niższe składniki mają mniejszą wysokość. |
| 78–81 | PASS | PASS | Izomorfizm modułów nad tą samą g; charaktery w tym samym pierścieniu. |
| 82–84 | PASS | PASS | Charakter rozpoznaje krotności dzięki pełnej redukowalności Weyla i klasyfikacji, nie przez sam wymiar. Zero odpowiada pustej sumie. |
| 88–102 | PASS | PASS | Zachowany odrębny odbiór przykładu 1+1: 2026-12-08-LIE-13-example-skeptical-01.md; źródło i zależności zgodne, bez ponawiania CH-01–04 ani rachunków. |
| 104 | PASS | PASS | Algorytm warunkowy na znajomość charakterów prostych; bez błędnego koła z następnym rozdziałem o wzorze Weyla. |

Teoria 12/12 po 2+1, 4/4 dowodów; przykład 1/1 po 1+1. R3 i S3 13/13, DK-01 merytorycznie domknięta. Odczyt ręczny na przypiętych źródłach: 16/16 różnych celów ref jednoznacznych w LIE-04,05,06,10,11,12,13; 7 etykiet. Bez zmian TeX, nowych przykładów, powtarzania historycznych regresji, pełnego resolvera i wykonawczego P2.

Manifest: odtworzono SHA-256 i długości UTF-8 wszystkich 17 pozycji w JS (wektor abc zgodny); 16/17 niezmienione, wpis 13: ba74177bce74e889914105a97293924a470f820dc89621997d5a29ed3d4cba3e, 18033 bajtów. Nie uruchomiono lokalnego generatora. CI/PDF i formalne E3/DG-01 pozostają otwarte. Odbiór techniczny 10–13 wspólnie po sprawdzeniu blokady manifestu AA; nie ingerować w AA. Szkic 18 odroczony.
