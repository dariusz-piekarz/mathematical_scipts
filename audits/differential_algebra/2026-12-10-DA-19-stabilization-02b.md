# DA-19 — druga stabilizacja, partia 2/4

10.12.2026, DA-owner, podstawa odczytu `1c6b81e7f3c0cf2029766da37e4bd0b3854f1637`, blob `56860a15abf65fb415871951b0532764cf5d28e6` bez zmian. Aktualne AGENTS, standardy, plan i rejestry odczytane, porównano raporty 01b, 02a i repair-02. Odrębny drugi odczyt sekcji 3, wiersze 833–1441, 609 wierszy, 4 dowody, 12 grup. Treść sekcji zgodna z odczytem 01b (porównanie zakresów przez API z pominięciem końcowego białego znaku).

| Jednostka / wiersze | R3 | S3 | Kontrola |
|---|---|---|---|
| 833–846, kontekst | PASS | PASS | char. 0, R, porządek, zwykłe generowanie i pusty iloczyn |
| 848–878, rg-regular-system | PASS | PASS | trójkątność, częściowa redukcja H, separanty, koherencja, oba nasycenia, dopuszczona sprzeczność, brak obowiązku wszystkich I_A w H |
| 880–942, równoważność koherencji | PASS | PASS | skończony zapis, każda zmienna czynników także przy zerowym iloczynie, u_A dla niepustego zbioru kandydatów, maksimum v<w, dopełnienie potęg w obie strony |
| 944–1035, rg-prolonged-coherence | PASS | PASS | nieporównywalność indeksów, dodatnie pochodne, indukcja na różnicy, D_j(R_{<v}) w R_{<v'}, różniczkowanie generatorów i współczynników, h², dopełnienie potęg bez skracania przez zero |
| 1037–1180, rg-rosenfeld | PASS | PASS | h=0, lokalizacja i usuwanie mianowników, minimalna największa zmienna wiodąca pochodnych dodatniego rzędu, wspólny lider, odwracalność separantów, niezależność G_l i H od v, T=B[v], podstawienie i sprzeczność z minimalnością lub przynależnością algebraiczną |
| 1182–1189, uwaga | PASS | PASS | dobre uporządkowanie, nie skończoność wszystkich poprzedników |
| 1191–1218, rg-lazard-algebraic | PASS | PASS | jawny wynik zewnętrzny, char. 0, skończone X, różne zmienne wiodące, separanty w U, przypadek całego pierścienia; wykorzystano wcześniejszy odczyt tekstu w repair-02, nie deklaruje się nowej weryfikacji PDF |
| 1220–1239, Y0 i R0 | PASS | PASS | dokładnie częściowo zredukowane wielomiany, A i H należą, brak założenia stabilności różniczkowej |
| 1241–1321, rg-finite-algebraic-ring | PASS | PASS | porównanie współczynników, wspólny wykładnik nasycenia także dla g=0, rozszerzenie i kontrakcja, hipotezy Lazarda w P0, niezerowy najwyższy współczynnik potęgi nad pierścieniem zredukowanym, Rosenfeld |
| 1323–1406, rg-regular-radical | PASS | PASS | różniczkowość bez założenia radykalności, częściowa reszta, dopełnienie mnożnika i puste H, nasycenie, potęgowanie w ilorazie, radykalność b, obie implikacje testu i sprzeczność |
| 1408–1414, zakres wyniku | PASS | PASS | radykalność nie oznacza pierwszości, możliwość całego pierścienia |
| 1416–1441, mnożniki i dalszy test | PASS | PASS | injektywność w obu właściwych ilorazach, brak wniosku o dowolnych współczynnikach wiodących, skończone powiększenie X0 |

Czysty odczyt: 0 nowych R3/S3/DG; bez zmian. 11/11 lokalnych celów ref, 40/40 różnych etykiet, 22 dowody w rozdziale, 4 w partii, zbilansowane i poprawnie zagnieżdżone środowiska (kontrola statyczna JS). 5/5 bezpośrednich blobów zgodnych: DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539, DA-10 e4c376aaec2144df516310bf939f1e5b5745a743, DA-11 cb3f47ddc352d97de914262e9361d6b1440f5e9f, DA-12 145a959374721b5f81ff33cd1ec6c51665337f76, DA-14 7f1513a7f591a5a2e99f20a0dc3a1552f410f032. Nie ponawiano odbioru zależności.

Pierwsza stabilizacja 68/68 zachowana; druga 2/4 partii, 3/6 sekcji, 11/22 dowodów, 32/68 grup, 1440/3091 wierszy zakresów (bez separatora 832); pełne rundy 1/2. Bez aktywacji, nowych przykładów, formalnych zmian rejestrów i CI/PDF. Brak checkoutu, wykonawczego CLI pilotażu i skanerów; produkcyjny resolver, pełne archiwa, ogólny właściciel Buchbergera otwarci. Następnie druga stabilizacja 3/4 — sekcja 4, algorytm Rosenfelda–Gröbnera, 3 dowody.

Uzgodniono HEAD publikacji `fc32393a017c3cb823e0810d83d7d5e6a7d43a9c`, bez zmian w DA ani standardach.
