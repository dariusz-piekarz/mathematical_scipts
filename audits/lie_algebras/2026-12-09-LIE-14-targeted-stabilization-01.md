# LIE-14 — pierwszy odczyt stabilizacyjny i lokalne doprecyzowania (09.12.2026)

Odczyt ddab67e6e4a67e67056cbd41e862e07568e527ae, korekta 720d98b0d2f07fc1f24b12efdf44ad98b3a77561. chapters/pl/lie_algebras/14-mianownik-weyla.tex, blob 1e069a43086f0a842902ed556657481bd5ff5ae9 -> 9701535887b55b1c76f65f20bda54bd4ddfcb965. Zależności: 01 b7c0d58b4fd43c8f4153a76b6f66a038e907389a; 04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; 05 7316c39e9fb5d1f93f24a03157fad02509676d0c; 06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3 (dodatkowy jawny odsyłacz do bazy); 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 12 9bc75d67cb910f72920df49aa20a638275be8075; 13 dec2c032ad114e5119a1e1f56224bc9791876515. Poprzednie 6/6 zgodne; odczytano dodatkową zależność 06. 

| Jednostka (wiersze) | R3 | S3 | Wynik odczytu |
|---|---|---|---|
| 1–7 | PASS | poprawka | h_alpha rzeczywiście określony w 04, aa:tw:root-sl2-triple, nie w tezie realizacji; wskazano właściciela oraz lemat o bazie h_i w 06. Same obiekty i hipotezy nie zmienione. Lokalny czysty odczyt po korekcie otwarty. |
| 9–13 | PASS | PASS | Baza wag daje zanurzenie i izomorfizm do R^r, model z dowodu realizacji, zgodność odbić na bazie korzeni i zachowanie P; wysokość określona na bazie; regularność i stabilizator przed użyciem, działanie pierścieniowe przez automorfizmy. |
| 17–20 | PASS | PASS | i w pełnym zakresie, W skończona i 1 neutralny. |
| 21–31 | PASS | PASS | Dodatni współczynnik poza i z redukowalności układu w sensie braku wielokrotności korzeni; inwolucja daje bijekcję, krok zmiany znaku istnieje, sprzężenie izometrii zachowuje odbicie, usuwany jeden czynnik. Puste słowo dopuszczone; niepuste minimalne słowo daje ujemny obraz. |
| 33–36 | PASS | PASS | Mu w P, regularność warunkowa, nu w P+, stabilizatory określone. |
| 37–41 | PASS | PASS | Maksimum istnieje na skończonej niepustej orbicie; ujemna całkowita wartość na h_i daje wzrost wysokości. Regularność zachowana; dodatni iloczyn skalarny z każdym dodatnim korzeniem wymusza zachowanie dodatnich korzeni przez w^-1; trywialny stabilizator i sprzężenie. |
| 45–48 | PASS | PASS | Rho w h*, przynależność do P jako wniosek, jednoznaczna różnica nu-rho. |
| 49–54 | PASS | PASS | Permutacja korzeni daje s_i rho=rho-alpha_i; porównanie wzoru na odbicie i niezerowość alpha_i dają rho(h_i)=1; baza h_i i całkowitość współrzędnych dają przesunięcie P+. |
| 56–63 | PASS | PASS | Wyznacznik rzeczywistej izometrii ±1, suma skończona, wnu w P, warunki addytywne. |
| 65–68 | PASS | PASS | Baza grupy addytywnej antyniezmienników, nie baza pierścienia. |
| 69–79 | PASS | PASS | Bijektywna zamiana u=gw, znak odwrotności, współczynniki w Z; na ścianie c=-c, zatem 0; regularne orbity mają trywialny stabilizator i rozłączne nośniki, współczynnik dominujący 1, zero jako pusta kombinacja. |
| 83–90 | PASS | PASS | Wszystkie czynniki w Z[P] dzięki rho i korzeniom w P; skończony iloczyn. |
| 91–108 | PASS | PASS | Automorfizmy permutują czynniki, pojedynczy znak; rozwinięcie po podzbiorach, niepusty podzbiór ma dodatnią wysokość. Każda orbita nośnika regularna; dominująca nu=rho+lambda i nu<=rho wymuszają ell(lambda)<=0, a 12 daje ścisłą dodatniość dla lambda niezerowej. |
| 110–125 | PASS | poprawka | Dane A1/A2, wyprowadzenie współrzędnych i odbić, pośrednie mnożenie, domknięcie orbity i znaki zgodne z DEN-01/02. D w poprzednim dowodzie było lokalne, więc jawnie wprowadzono D w przykładzie. Czysty odczyt po korekcie otwarty. |
| 127 | PASS | PASS | Niezerowość z najwyższego współczynnika, L(lambda) wskazany, zapowiedź nie jest użyta w dowodzie. |

5/5 dowodów po pierwszym czystym odczycie, teoria 13/14 jednostek, jedna jednostka kontekstowa po korekcie; przykład po lokalnym doprecyzowaniu 0/1 czystych odczytów. Korekty nie zmieniają dowodów ani rachunków. Zachowano DEN-01/02 bez powtórzeń. 15/15 celów ref jednoznacznych w odczytanych źródłach, 8 etykiet. Wstępny skan nie zawierał 06; po odczycie 06 dodatkowy cel potwierdzony. DK-01 nadal otwarta. Bez wykonawczego P2, pełnego resolvera, CI/PDF i formalnych awansów. Uzgodnienie po wcześniejszej naprawie M/E/inwentaryzacji: 754578d, c544963, ddab67e; nowe bloby i niniejszy raport wymagają aktualizacji wpisów. Następnie lokalny czysty odczyt kontekstu i przykładu, drugi odczyt potrzebnego zakresu teorii, bez powtarzania odebranych rachunków; zakres formalnego odbioru zgodnie z §5.1. Blokada techniczna AA odroczona.
