# AF-28 (docelowy AF-19) — własności aproksymacji
Przed: fa6e38c367e70ee3e72eb67e154cd4ed2b601997.
Po: 9ec8ba034a71c7cda2dff250daa7c13a28f88e43.

- Ręcznie sprawdzono istniejące dowody AP, BAP, MAP, kryterium
  skończonych zbiorów, zbieżności w SOT i jednostajnej na zbiorach
  zwartych, sekwencyjnego BAP, przykładów przestrzeni ciągowych,
  Hilberta i C([0,1]), operatorów zwartych i aproksymowalnych,
  trwałości własności. Ujednolicono sumy rozłączne i język.
- Dodano pełny dowód kryterium Grothendiecka przez ślad:
  kompakt K zawarty w domkniętej otoczce wypukłej ciągu zerowego,
  reprezentacja sprzężonej c₀(X) i przeskalowanie par o sumowalnych
  iloczynach norm, separacja w topologii zbieżności zwartej,
  test na operatorach rzędu jeden. Dowód w obu kierunkach.
- Pełna równoważność AP przestrzeni X z aproksymowalnością
  każdego operatora zwartego o wartościach w X: kierunek odwrotny
  przeprowadzono przez zwarty operator z ℓ¹ i iloraz przez jądro.
- Pełny dowód AP przestrzeni sprzężonej implikuje AP przestrzeni
  oraz charakterystyki AP przestrzeni sprzężonej przez
  aproksymowalność wszystkich operatorów zwartych o dziedzinie X.
  Wykorzystano dokładne twierdzenie Schaudera OP-04 oraz jawne
  przejście z T'' do obrazu kanonicznego dzięki Goldstine'owi.
  Odwrotny kierunek wykorzystuje zwarty operator do c₀ i
  kontrprzykład śladowy; nie zakłada lokalnej refleksywności.
- Druga kontrola matematyczna sprawdza gęstość, granice i obie
  role dziedziny/przeciwdziedziny oraz wszystkie hipotezy
  reprezentacji. W historycznej uwadze pozostawiono jawnie
  oznaczone pozazakresowe konstrukcje Enflo i Figiela–Johnsona,
  nie przedstawiając ich jako udowodnione.
- DG-01, E3, S3, R3: 0/338 uwag standardów, pełny odczyt,
  poprawa przepełnienia w dowodzie kryterium. 12/12 testów.
  Kompilacja starego kontekstu AF-01–13,26–28: 113 stron,
  rozdział s.105–113; 268 odsyłaczy i 119 zakładek; obejrzano
  wszystkie strony rozdziału. Brak przepełnień i nierozwiązanych lokalnych odsyłaczy.
  Produkcyjny CI na nowej treści oczekuje.

Poprzednie naprawy CI: AF26 na dd9b4e1d — run 52086343821,
artefakt 17967275014, PASS; AF27 na tym samym SHA — run
52086343788, artefakt 17966444253, PASS. Weryfikacja pełnego
starego AF nadal blokowana przez przepełnienia w HA, nie
przez TOC AF. Rejestry AF06–13 i lokalny AF26 uaktualniono
na 04612cd0; kolejne wpisy po finalnej migracji.
