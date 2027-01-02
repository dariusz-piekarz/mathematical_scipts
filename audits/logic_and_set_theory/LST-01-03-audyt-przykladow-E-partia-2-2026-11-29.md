# LST-01–03 — druga partia audytu szczegółowości przykładów

29.11.2026. Zakres: wyodrębnione i śródtekstowe przykłady, kontrprzykłady, uwagi i ilustracje; nie pełny audyt wszystkich dowodów. Ponowny odczyt wykonany przez tego samego asystenta. Nie jest to sceptyczne potwierdzenie niezależnego recenzenta.

| Rozdział | Blob bez zmian | Przykłady | Uwagi | Czyste audyty po przebiegu |
|---|---|---:|---:|---:|
| LST-01 | 9a8da2e9e28037c860e549f004823728b9144568 | 20 | 7 | 2/3 |
| LST-02 | 6a55f9ca1931744afceba197a0225dd74bc3fdf0 | 28 | 12 | 1/3 |
| LST-03 | 59b3626ff1dd36bd10194762026ecb9bdd66c8b5 | 15 | 8 | 1/3 |

LST-01: sprawdzono odróżnienie składni od semantyki, rozbiór formuły, przypadki implikacji, negację koniunkcji, oba kierunki parzystości, tablice XOR i DNF/CNF, przykłady pustej i sprzecznej listy przesłanek oraz skończone wsparcie nieskończonego łańcucha. Zależności i źródło zgodne z pierwszym czystym audytem. Brak koniecznych poprawek.

LST-02: sprawdzono wartości predykatów, wybór dziedziny, istnienie i jednoznaczność, zmienne wolne i związane, przechwycenie, puste zakresy, oba rodzaje negacji i zamiany kwantyfikatorów oraz szczegóły wszystkich arytmetycznych dowodów przykładowych, w tym niewymierność pierwiastka z 2 i indukcję. Brak koniecznych poprawek.

LST-03: sprawdzono członkostwo i zawieranie, wszystkie cztery operacje przedziałowe wraz z końcami, dwa nawiasowania różnicy, zbiory potęgowe i przypadki z powtarzającymi się indeksami, konwencję pustego przecięcia, liminf i limsup oraz przykład Russella. Brak koniecznych poprawek.

Sprawdzono źródło dwóch rysunków TikZ (drzewo składniowe i przecięcie zbiorów), strukturę środowisk, unikalność etykiet i 31 odsyłaczy (23 lokalne i 8 zewnętrznych, liczone per rozdział). Zależności zgodne z ostatnią partią: MOD-24 5015a7b838bebef105ccbe915c2e986e801e0c46; MOD-25 e485fa9f7d45f8ec1bfb1ddc560a7d6a426fa40d; LST-25 19c0e18ad9ced232d7346dc19302e7ab8507e2fb; entrypoint 3c07ca3ad34aefc1994b19a80032cbbc561476d2. Dla LST-01 zachowano mapę zależności pierwszego czystego odczytu. Dla LST-02 uwzględniono LST-01, MOD-25 i entrypoint, dla LST-03 LST-01, LST-02, LST-25 i entrypoint. Sprawdzono zgodność źródeł i etykiet, nie pełne treści rozdziałów zależnych.

Faktycznie wykonano 12/12 grup testów w JavaScript (9245 iteracji kontrolnych): 8 wartościowań spójników i reguł wnioskowania, 2048 wartościowań wszystkich 256 funkcji trzech argumentów dla DNF/CNF, 510 wartościowań i kontrmodeli łańcucha, 31 predykatów jednoargumentowych, 689 relacji dwuargumentowych wraz z pustymi dziedzinami, 201 liczb całkowitych, 201 kroków sum indukcyjnych, 201 punktów w rachunkach przedziałowych, 512 trójek zbiorów, 4680 przypadków rodzin skończonych i dopełnień względnych, 64 pary zbiorów potęgowych, 100 par indeksów ogonów. Testy skończone uzupełniają kontrolę matematyczną, nie zastępują dowodów ogólnych.

Wszystkie trzy rekordy pozostają E2. Brak zmian w źródłach rozdziałów. CI i wizualna kontrola PDF nie zostały wykonane, odroczono je do partii po stabilizacji 2+1. Kolejna partia: sceptyczna kontrola LST-01 (jeśli możliwy jest wymagany tryb potwierdzenia) oraz drugi czysty odczyt LST-02 i LST-03.
