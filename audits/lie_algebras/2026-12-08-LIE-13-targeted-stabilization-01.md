# LIE-13 — pierwszy odczyt stabilizacyjny (08.12.2026)

Odczyt na 24415d10de1146e9e155a2c525fa630219875db4, chapters/pl/lie_algebras/13-charaktery-formalne-reprezentacji.tex, blob 2724674d68c5462a79866207f1c88cd988eea182. W trakcie wykryto S3: symbol ścisłego porządku wag prec występował we wzorze przed zdefiniowaniem. Definicję przeniesiono przed wzór z jawnym zakresem mu,lambda w P, bez zmiany matematycznej treści. Commit 48f1e10471f211d00ec7ed69e78c27fb85527a0f, aktualny blob dec2c032ad114e5119a1e1f56224bc9791876515. Porównanie całych bloków 4 proof i 1 przyklad: identyczne. Jedynie teza lematu o trójkątności wymaga nowego czystego odczytu.

| Jednostka (wiersze) | R3 | S3 | Pierwszy odczyt i uzasadnienie |
|---|---|---|---|
| 1–8 kontekst | PASS | PASS | K, g, h, Phi, Delta, h_i i P z 10, W na h*, działania i przestrzenie wagowe, L(lambda) z 12. |
| 11–18 definicja charakteru | PASS | PASS | Wolna grupa abelowa ze skończonym nośnikiem, mnożenie dwuliniowe i 1, wszystkie wagi w P z 10; V=0. |
| 20 izomorfizm Laurenta | PASS | PASS | Indeksy całkowite, bijekcja baz i zgodność dodawania wykładników. |
| 22–31 teza działań | PASS | PASS | Wspólny kontekst, trzy działania, przestrzeń sprzężona, niezmienniki, augmentacja. |
| 32–46 dowód działań | PASS | PASS | Rozkład sumy prostej; dobrze określony tensor, komutatory na różnych czynnikach znikają, znak i kolejność na sprzężonej poprawne. Bazy identyfikują składowe i ich wymiary, także puste; korzenie całkowite przez reprezentację dołączoną, s_i permutują P, W zachowuje mnożenie, augmentacja. |
| 50–59 teza trójkątności | PASS | defekt naprawiony; odczyt otwarty | Definicja prec wcześniej niż użycie; zakres P, krotności jako wymiary i skończony nośnik. Stabilizacja tej tezy 0/2+1. |
| 60–62 dowód trójkątności | PASS | PASS | R(lambda) rozkłada się na przecięcia ze składowymi; argument ilorazowy 12 obowiązuje dla R; generator zachowany, brak nowych wag, skończony wymiar. Dowód identyczny. |
| 64–67 teza bazy | PASS | PASS | Krata i grupa Weyla odpowiadają wspólnemu kontekstowi, baza abelowa indeksowana P+. |
| 68–76 dowód bazy | PASS | PASS | E rzeczywista, zanurzenie P dzięki bazie, całkowity niezerowy wyznacznik także w R. Wysokość wymierna i dyskretna; nieujemność z 12. Maksimum nośnika dominuje przez odbicie; ujemne współczynniki dopuszczone, po odjęciu nie ma nowych wag tej samej wysokości; skończoność poziomów i liczby maksimów. Niezależność z najwyższego współczynnika. Dowód identyczny. |
| 78–81 teza jednoznaczności | PASS | PASS | U,V w tej samej algebrze i wspólnym pierścieniu. |
| 82–84 dowód jednoznaczności | PASS | PASS | Weyl 11 i klasyfikacja 12, niezależność charakterów; zero jako pusta suma. |
| 88–102 przykład sl2 | PASS | PASS | Wspólny K, h=Kh, omega(h)=1, dodatni korzeń e, x formalne. Wagi modelu 12, m,a,b,k,i,j całkowite, warunki przecięcia przedziałów oraz dwa zakresy k; poza zakresem lub parzystością zero. b=0 i a=0, zamiana czynników zgodna z działaniem. Zachowano CH-01–04 bez ponownego wykonywania. Pierwszy czysty odczyt 1/1. |
| 104 zakończenie | PASS | PASS | Warunkowa procedura rozkładu, brak założenia wzoru Weyla. |

4/4 dowodów pierwszy czysty odczyt 1/2, 1/1 przykład pierwszy czysty odczyt 1/1; 12/13 jednostek teorii/przykładu czyste, jedna teza otwarta. Zależności: 04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; 05 7316c39e9fb5d1f93f24a03157fad02509676d0c; 06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3; 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 11 3a92b587b657eb784db0c6d2c47bf63244fa4994; 12 9bc75d67cb910f72920df49aa20a638275be8075. 6/6 zgodne przed zapisem. 16/16 celów ref jednoznacznych w odczytanych źródłach, 7 etykiet, środowiska zrównoważone. Bez wykonawczego P2, CI/PDF, pełnego resolvera i formalnych awansów. DK-01 pozostaje otwarta. Następnie pierwszy czysty odczyt poprawionej tezy, druga stabilizacja pozostałych jednostek, odrębny sceptyczny odbiór przykładu. Manifest po stabilizacji; zbiorczy odbiór techniczny odroczony do usunięcia blokady AA.
