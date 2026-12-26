# LIE-21 — konstrukcja, partia 01 (09.12.2026)

Właściciel LIE-owner. Szkic drafts/pl/lie_algebras/21-twierdzenie-ado.tex zapisany w commicie 3281a6423a037978e91cde77542d5883f7182e9e, odczytany blob 0e76b88d7722c5671ba53334f7dc5b67609f25e2. Ukończono grupy 1–2 z pięciu, 2 sekcje, 5 dowodów, 7 etykiet. 11/11 różnych celów ref istnieje i jest jednoznacznych w odczytanych źródłach, brak lokalnych kolizji etykiet, stos środowisk zrównoważony przed zapisem. Zależności 2/2 zgodne z przeglądem materiałowym: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-18 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a. Inkluzja dolnego szeregu centralnego ma już dowód aa:lem:lie-series, wykorzystany bez powtarzania. Nie zmieniano istniejących źródeł.

## Zakres konstrukcji i bramki przy pisaniu

| Jednostka | R3 uwzględnione przy pisaniu | S3 uwzględnione przy pisaniu |
|---|---|---|
| Wstęp i kontekst | char. 0, skończony wymiar w celu, odróżnienie U od reprezentacji | K, End, gl, nawias, reprezentacja, centrum |
| lie:lem:ado-center | warunek na przecięcie jądra, wierność, zachowanie nawiasu, przypadek g=0 | typy rho, sigma, argumenty, wymiar sumy |
| Kontekst sekcji 2 | nilpotentność, c=0 dla n=0, wykorzystanie istniejącego lematu | gamma_i, indeksy, nawias podprzestrzeni |
| lie:lem:ado-weight-basis | konstrukcja dopełnień, niezależność, maksymalność wagi, znikanie nawiasu przy w_j+w_k>c | zakresy indeksów, współczynniki, baza i wagi |
| Kontekst PBW | injektywność kanonicznego zanurzenia, baza skończonej liczby generatorów | U, jedynka, N_0, wielowskaźnik i potęga zerowa |
| lie:def:ado-weight | waga słowa, nie dowolnego elementu U; J_0=U | słowo puste, N, rozpiętość w U |
| lie:lem:ado-weight-multiplication | indukcja leksykograficzna, brak spadku wagi, dwuliniowość | długość, inwersje, iloczyn podprzestrzeni, p,q |
| lie:prop:ado-weight-quotient | dwustronność, właściwość, zerowe przecięcie, baza i skończony wymiar | N>c, q_N, A_N, ograniczenia wykładników |
| lie:thm:ado-nilpotent | n=0 osobno, reprezentacja przez mnożenie, wierność przez 1, wspólne zerowanie N-krotnych iloczynów | V niezerowa skończenie wymiarowa, typy operatorów, wszystkie x_i |
| Synteza sekcji | odróżnienie wspólnego zerowania iloczynów od potęg | ustalony ideał w dalszej części |

Tabela dokumentuje uwzględnienie kryteriów w konstrukcji, nie odrębny czysty audyt ani formalny PASS DK-01. Bez przykładów poza uzgodnionym zakresem. Audyt naprawczy, dwa czyste odczyty i sceptyczny odbiór całego rozdziału pozostają otwarte. Pełny skan archiwów, globalny resolver, P2, CI/PDF i formalne E3/DG-01 otwarte. Bez aktywacji, zmian manifestów, rejestrów i inwentaryzacji aktywnej. Następnie grupa 3: lemat przedłużenia z ideału przez iloraz U(a)/I^k, z zachowaniem wierności na n i wspólnej nilpotentności. Integracja 18–20 niezależnie.
