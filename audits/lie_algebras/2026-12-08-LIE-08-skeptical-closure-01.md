# LIE-08 — odrębny sceptyczny odbiór dowodu 4 (08.12.2026)

Odczyt 8a420f4bad380b73f94e2dd999a8927be98bc7ad; źródło chapters/pl/lie_algebras/08-sprzezonosc-i-klasyfikacja-algebr-liego.tex, blob c99722dfcdc570c0ab5cd510a81f5022ef14cf40. Poprzedni raport: 2026-12-08-LIE-08-targeted-stabilization-03.md. Siedem zależności zgodnych z poprzednim raportem.

## Dowód 4 — aa:cor:lie-rank-invariant

- Nie zakładamy niezależności rzędu przy dowodzie sprzężoności: twierdzenie poprzedzające działa dla każdej toralnej osobno. Ograniczenie automorfizmu daje izomorfizm toralnych.
- Pullback przez odwrotność jest bijekcją przestrzeni funkcjonałów; stosując automorfizm i jego odwrotność do równania wagowego, otrzymujemy równość odpowiednich przestrzeni wagowych, nie tylko inkluzję.
- Ślad iloczynu sprzężonych operatorów ad jest niezmienny. Niezdegenerowanie ograniczenia formy Killinga zapewnia jednoznaczność reprezentanta t_alpha. Normalizacja przez alpha(t_alpha) jest legalna na mocy twierdzenia o trójce sl2; mianownik zachowuje wartość. Parowania Cartana zachowują kolejność argumentów.
- Sprawdzono rzeczywistą realizację bez zakładania zanurzenia K w R. W LIE-05 wybrana baza z korzeni daje bazę h_i przez niezdegenerowanie i niezerowe przeskalowania. Wpisy gamma(h_i) są całkowite; macierz B jest sumą iloczynów tych współrzędnych. Po przeniesieniu bazy oba modele mają identyczne wektory kolumnowe i identyczną dodatnio określoną metrykę B^{-1}. Identyczność współrzędnych nad R zachowuje definicję bazy układu korzeni, w tym całkowite rozwinięcia z jednolitym znakiem.
- Niezależność od dowolnej bazy układu wynika z przechodniości grupy Weyla na bazach jako zbiorach (LIE-01); izometria zachowuje parowania, a zmiana kolejności jest jednoczesną permutacją indeksów, nie niezależnymi permutacjami wierszy i kolumn. Nie użyto klasyfikacji algebr Liego w dowodzie jej niezmiennika.

Werdykt: PASS, dowód 4 po 2+1; bez korekt TeX. Z poprzedniego raportu zachowano 4/4 sceptyczne odbiory pozostałych dowodów i 3/3 przykłady po 1+1. Całość merytorycznie domknięta (5/5, 3/3). Formalne E3, DG-01 oraz odbiór techniczny pozostają otwarte.

## Manifest
Zaktualizowano wpis rozdziału 08 na podstawie bajtów UTF-8 źródła: SHA-256 52ae6295718cfe7fbc8a8f79559d531712decba93696b2fc66697d9de4cdb451, 21964 bajtów (zgodność rozmiaru z drzewem Git). Pozostałe wpisy zachowano; sprawdzono ich rozmiary w drzewie. Nie wykonano lokalnego generatora ani kompilacji; wykonawczą walidację pozostawiono CI.
