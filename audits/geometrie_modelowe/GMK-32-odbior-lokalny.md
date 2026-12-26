# GMK-32 — odbiór lokalny
Baza: 768dc7c4b9d32aa145e92b89bc8b643593f24ecc, draft/geometrie-modelowe.
Zakres: nowy rozdział 32, master 01–32, aktualizacja planu. Źródła GMK-01–31 bez zmian.

## Audyty naprawcze, E3/DG-01 i R3/S3
Dwa niezależne odczyty (matematyczny oraz semantyczny, hipotezy i ilustracje). Brak błędnych twierdzeń. Uzupełniono definicje i doprecyzowano:
- naturalna topologia niezależna od ramy, współrzędne barycentryczne i ich transformacja; zależność znaków od wnętrza, brzegu i półpłaszczyzn;
- współrzędne jednorodne i normalizacja, trójki o sumie zero jako wektory kierunkowe, równania prostych i test wyznacznikowy współliniowości bez iloczynu skalarnego;
- środkowe, środek ciężkości i podział 2:1, jednokładność afiniczna trójkąta środkowego, barycentrum ważone i grupowanie;
- skierowany podział boków, twierdzenie Cevy z przypadkiem wspólnego punktu i trzech równoległych prostych, dokładny warunek sumy współrzędnych i położenie przecięcia w odcinkach przy dodatnich stosunkach;
- Menelaos przez wyznacznik, porównanie znaków obu twierdzeń, jawne przykłady, niezmienniki afiniczne; ścinanie pokazuje, że obrazy wysokości, symetralnych, dwusiecznych oraz symedian z reguły nie mają ich dawnej roli.
R3/S3 PASS. E3: 16000 dokładnych całkowitoliczbowych konfiguracji Cevy (4225 równoległych), 12000 Menelaosa i barycentrów. PASS. Testy liczbowe nie zastępują dowodów.
DG-01: 6 ilustracji, współrzędne w ramie, znaki, środkowe i trójkąt środkowy, oba przypadki Cevy, Menelaos, wpływ ścinania. Sprawdzone rzeczywiste współrzędne, etykiety i rzuty; uprecyzyjniono zapis liczb dziesiętnych oraz położenie etykiety X.

## Suma kontrolna zmienionych źródeł (SHA256)
6536f43193d68814aaf6f4a2ee95451b767b32d64155af821348cd2968369c88  32-trojkat-afiniczny-wspolrzedne-barycentryczne.tex
faae3181587f9c122ea15cf71d81dc661700b8e021fdbe221dc56e89951c29c3  podglad-01-32.tex
bca296f7900b621d1fed01c0d91c5ff6d32270a7db936646daf7c049539d8d74  plan_geometrii_plaszczyzn_i_kleina.md

## Odbiór techniczny
Reader: 32 dokumenty, 1574 jednostki, 531 etykiet, 546/546 poprawnych odsyłaczy źródłowych, brak ostrzeżeń, duplikatów i brakujących celów.
PDF: 315 stron, GMK-32 od s. 307. Wszystkie 779 linków wewnętrznych poprawne, brak widocznych komend LaTeX i zakazanej terminologii, brak ostrzeżeń o odsyłaczach i Overfull. Ogląd wszystkich nowych stron oraz sześciu ilustracji. Bez aktywacji na ITER6 i bez produkcyjnego CI.
Następny: GMK-33 — wyznacznik, pola i klasyfikacja stożkowych.
