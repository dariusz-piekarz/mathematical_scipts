# AZ1-22 — druga stabilizacja, partia 2

12.12.2026. HEAD 559975163082b1528a53850aadc89016ce7989fd. Źródło niezmienione: 8fd491133c4462f3b0939d95c2fedd8037502c88. Lokalna kontrola poprawionego odsyłacza PDE-07::ex:pde7-regular: przykład zawiera definicję Diraca, eq:pde7-regular wewnątrz tego przykładu definiuje dystrybucję regularną; w sekcji 3 pozostaje prawidłowym celem. Znak i normalizacja laplasjanu potencjału zachowane. Stabilizacja II sekcji 1–2: 6/6 PASS, bez powtarzania pięciu wcześniej czystych dowodów.

Drugi odczyt sekcji 3–4, wiersze 711–1479 (769 wierszy), cztery dowody i pozostałe jednostki:

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Kontekst sekcji 3 | PASS | PASS | lokalność, zwarty K, ograniczenie miary |
| az1:thm:local-riesz-decomposition | PASS | PASS | skończona miara Radona przez regularność i przecięcie z K; MCT; różnica rzeczywistych klas L¹ bez ∞−∞; przedłużenie testów, równość dystrybucji, Weyl i iniektywność; rzeczywistość h przez ciągłość; punktowa równość z jednoznaczności reprezentanta; jednoznaczność h również przy biegunach |
| Końcowy kontekst sekcji 3 | PASS | PASS | zakres dysków, klasa różnicy zamiast odejmowania wartości nieskończonych |
| Definicja Greena, [g], q_w | PASS | PASS | zakres zmiennych i brzegu, normalizacja −Δ, wartość na przekątnej, dodatni argument logarytmu |
| az1:thm:disk-green-complex | PASS | PASS | wzór PDE-03 również przy w=a, regularność i laplasjan, algebraiczna tożsamość kwadratów, dodatniość, symetria, borelowskość, zerowy brzeg, jednoznaczność przez Weyla i Poissona |
| Miara długości łuku i p_V | PASS | PASS | obraz znormalizowanej miary, uzupełnienie, typ i dodatniość jądra, masa 1 |
| az1:lem:disk-poisson-log | PASS | PASS | E pusty, jednolite oszacowanie B_E przez sinus i log, całkowalność, w wewnątrz i na zewnątrz, przypadek w na brzegu przez aproksymację z zewnątrz i wspólną całkowalną majorantę; punkt wyjątkowy miary zero |
| az1:thm:local-poisson-green | PASS | PASS | większy dysk zwarty w U, rozkład Riesza, Tonelli i całkowalność danych na okręgu, borelowskie ograniczenia miar, usunięcie przekątnej produktowej, Fubini, ograniczony J_z, masa na brzegu wyłączona z całki Greena, przypadek w=z i brak ∞−∞, poprawny czynnik 2π |
| Końcowe przejścia sekcji 4 | PASS | PASS | znak, średnia w środku, brak ciągłości u na brzegu |

Osiem bezpośrednich blobów sekcji 3–4 zgodnych z raportem stabilizacji I: ME-20 72a7b0cd58580c2b23bfeb020cca0fb2004cd96c; ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b; AZ1-21 989ee77f4feaa99b345173c047a2871ef1a37d2b; PDE-07 dfd8c662d38147ae1a02d655aafdb2d69e24dc22; PDE-03 2312e3e42efd784285c58712f17341ed886f5893; AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf; AZ1-20 1393eb8b87ef2386463e5034baa3a3abf2ec9288; ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f. Wszystkie 18 różnych kwalifikowanych celów oraz 16 wystąpień lokalnych ref w sekcjach 3–4 istnieją. Kontrola statyczna, nie produkcyjny resolver. Brak zmian źródła i nowych przykładów.

Stabilizacja I 13/13, II 10/13 (4/5 sekcji), zero otwartych poprawek w odczytanym zakresie. Nie nadano formalnego DG-01/E3, nie uruchomiono CI/PDF ani pełnej kontroli archiwów. Następnie drugi odczyt sekcji 5 (3 dowody i pozostałe jednostki teoretyczne), potem sceptyczny odbiór. Przydział bez zmian.
