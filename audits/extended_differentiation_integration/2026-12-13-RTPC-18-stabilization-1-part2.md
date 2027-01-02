# RTPC-18 — stabilizacja 1, sekcje 3–4 i lokalny odbiór hesjanu (13.12.2026)

Kontynuacja partii 1 stabilizacji. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, DG-01, DK-01, E3, CI, standard terminologiczny, plan globalny, inwentaryzacja i trzy rejestry odczytane. Lokalny plan RTPC nadal nieodnaleziony; punkt wznowienia w raporcie.

Wejście 4e11d30924c1a017488536e77a3880a0a35209f2. Sekcje 3 i 4 przed zmianą identyczne tekstowo z 94558461f89cbe9777ae56a9b5d097eae015e099 oraz 23ea875265a2c3776cf24935239342da114cc684. Zależności: AM2-18 2b379ccb347a4134b74dba32e96bb8d3051a77ab, AM2-20 143531a9e67d455726f1647c4b9876e46f5cc620, AM2-07 13e140daaaa524211beae9b4283cf534bfff0951 — zgodne z M verified, E3, CI/PDF/S PASS; RTPC-17 72208e8feab3dc4efc91b63307376c4ea37b93b6 — M verified, E3; FA-11 cb593cb1da27f83de06925d4bd3b02a64386f88d, FA-13 a929412e3ed8784163d6fd3101c468d518a836a3 — sprawdzono konkretne tezy źródłowo, nie awansowano statusów. AM1-23 885a39e2f6698e1b258f9590b93ccdb2d410676c nie ma ma1:thm:taylor-peano; prawidłowy cel jest w AM1-24, blob 03c805050d997f7be0ed0976e51a13b12e5ef838, potwierdzony w katalogu i źródle. Odsyłacz tematyczny poprawiony bez zmiany dowodów; nie przypisano aktualnemu AM1 historycznego statusu na podstawie samego dopasowania ścieżki.

## Odczyt jednostek

| Jednostka | R3 | S3 | Wynik |
|---|---|---|---|
| ex:hessian15 | PASS | PASS | Czysty odczyt po lokalnej poprawce z partii 1; typ A*, tożsamość dla wszystkich u,v, istnienie i jednoznaczność z FA-13, (A*)*=A. Rachunek niezmieniony; bez ponownego przeliczania. |
| thm:taylor15 | PASS | PASS | Krzywa na otwartym zbiorze parametrów, pochodne przez ograniczoną ewaluację i regułę łańcuchową; indukcja m→m+1 z przyrostu iloczynu i wartości na końcach. Obie reszty na U-x, oszacowania normy całki, wagi i suprema, Hölder i Lipschitz, małe o z ciągłości w x, h=0. |
| cor:taylor2-15 | PASS | PASS | m=2 i rozdzielenie stałej pochodnej; M kontroluje resztę po rzędzie pierwszym, nie resztę po drugim. Dwa brakujące prefiksy (R) dodane czysto technicznie, bez zmiany treści lub hipotez. |
| prop:extremum15 | PASS | PASS | Definicje lokalnego minimum/maksimum i określoności w tekście, rozdzielone hipotezy istnienia pochodnych, dwustronne ilorazy i punktowy Taylor AM2-18. Stała c/4 i odwrotna implikacja wzrostu kwadratowego z podstawienia tv; przypadek E={0}. |
| rtpc:cor:finite-dimensional-minimum | PASS | PASS | Dodatniość minimum ciągłej formy na niepustej zwartej sferze, skalowanie, zastosowanie warunku wystarczającego; osobno przestrzeń zerowa. |
| ex:positive-hessian15 | defekt szczegółowości | defekt kontekstu | Rachunek kontrprzykładu poprawny według partii 4, ale samosprzężoność operatora diagonalnego nie wynika z oszacowania normy; uzupełniono argument przez iloczyn skalarny i bezwzględną zbieżność, jawne Q:H→R, normę i indeksy, h,k∈H. Po poprawce wymagany czysty odczyt, nie powtórzenie niezmienionego rachunku. |
| lem:neumann15 | PASS | PASS | Zupełność L(E), potęga zerowa i q=0, oszacowanie sumy geometrycznej i reszty, obustronna tożsamość teleskopowa, przejście do granicy. Także E={0}. |
| prop:inverse-operator15 | defekt szczegółowości | PASS przed poprawką | Odwracalność, otwartość, norma i reszta poprawne; brak jawnego uzasadnienia stosowalności rekurencyjnej reguły składania nad C, gdy wskazane reguły RTPC-17 są rzeczywiste. Dodano argument przez ograniczenie skalarów, C-liniowość złożonej pochodnej i indukcję po klasie C^m z wykorzystaniem gładkości ciągłego mnożenia dwuliniowego. Czysty odczyt po poprawce otwarty. |

Wprowadzenia bez etykiet: definicje ekstremów i określoności, punktowy Taylor, algebra operatorów i GL(E) przeczytane. Jednoznaczność odwrotności z B=BAC=C; ograniczoność odwrotności bijekcji z FA-11; przypadek przestrzeni zerowej wyodrębniony. Nie powtarzano dowodów właścicieli AM2. Poprawki techniczne odsyłacza tematycznego AM1 i prefiksów całek nie zmieniają matematyki jednostek; pozostałe poprawki dotyczą wyłącznie ex:positive-hessian15 i prop:inverse-operator15.

Zapis 5e77c0e98c59e3756b9aab085ede56ac5f380541, wyjście 4ad7eaa5f0f741afe90a6b6664eb8477e5ce49df. Odczyt po zapisie potwierdził sekcje 1–2, 5–7 identyczne z wejściem, 28 etykiet w tej samej kolejności, 18 proof, poprawne środowiska. Nie uruchomiono produkcyjnego resolvera, CLI, CI/PDF. Nie zmieniono formalnych statusów.

## Stan

Stabilizacja 1: teoria 14/21, przykłady 2/6, razem 16/27 (59,26%). Zakres sekcji 1–4: 16/18 czystych. Dwie poprawione jednostki oczekują czystego odczytu. Stabilizacja 2 i sceptyczny odbiór pozostają otwarte. Nie powtarzano odbiorów AM2 ani rachunków przykładów bez rzeczywistej potrzeby.

Następnie: czysty odczyt ex:positive-hessian15 i prop:inverse-operator15 po poprawkach; pierwsza stabilizacja sekcji 5–7 (6 jednostek teorii i 3 przykłady), z weryfikacją faktycznych zależności i bez ponawiania odebranych rachunków.
