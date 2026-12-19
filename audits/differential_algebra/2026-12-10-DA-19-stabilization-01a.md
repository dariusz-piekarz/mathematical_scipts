# DA-19 — pierwsza stabilizacja, partia 1/4

10.12.2026, DA-owner, podstawa `1f0708159958867969e0a958c5f08cfac2da5209`, niezmieniony blob `ecb6ef4bd37a631fc761e65087c4692a3cda1065`. Odczyt AGENTS, standardów, planu i rejestrów; zakres wiersze 1–831 (sekcje 1–2), 7 dowodów, 16 etykiet. Ponowny odczyt po naprawach 01–04, nie powtórzenie statusu naprawczego.

| Jednostka / wiersze | R3 | S3 | Kontrola dowodu i hipotez |
|---|---|---|---|
| 1–56, kontekst | PASS | PASS | dodatnie m,s, char. 0, komutowanie, ewaluacja K-algebr, odrębne warunki efektywności |
| 57–74, rg-system | PASS | PASS | F,H skończone, puste, h_H, sprzeczność we wszystkich rozszerzeniach |
| 76–93, generowanie | PASS | PASS | najmniejszy ideał, pochodne, radykalność oddzielnie dla każdej derywacji |
| 94–107, rg-system-ideal | PASS | PASS | typ I,h, wykładnik 0, nasycenie |
| 109–156, rg-saturation | PASS | PASS | różnica i mnożenie, reguła Leibniza, potęgi, obie inkluzje, zerowy iloraz |
| 158–256, rg-universal-consequences | PASS | PASS | jądro ewaluacji, zbiór multiplikatywny, Zorn wraz z pustym łańcuchem, pierwszość z lematem DA-11, przedłużenie komutujących derywacji do ciała ułamków, g=1 |
| 258–298, rg-branching | PASS | PASS | rozłączne gałęzie, wszystkie rozszerzenia, złożone nasycenie również dla b w H i zera |
| 300–318, topologia | PASS | PASS | sumy i przecięcia zbiorów zer nad ciałem, brak utożsamienia z domknięciem |
| 320–344, rg-elimination-ranking | PASS | PASS | typ porządku, zakres indeksów i rozbicie na bloki |
| 346–405, rg-ranking-well-order | PASS | PASS | Dickson, skończony zbiór kandydatów, minimum, leksykograficzna konstrukcja zgodna z derywacjami, nie zakłada skończoności poprzedników |
| 407–432, ranga | PASS | PASS | lider, stopień, separant, char. 0, obliczalność |
| 433–465, rg-partial-full-reduction | PASS | PASS | zero, pusta rodzina, pełna i częściowa autoredukcja, antyłańcuchy Dicksona |
| 467–496, ograniczony ideał | PASS | PASS | typ R_{<w}, generator zwykłego ideału, wzór na dodatnie pochodne z DA-14 przy ogólnym porządku |
| 497–617, rg-reduction | PASS | PASS | pseudodzielenie w dziedzinie, niezmiennik, spadek największej zabronionej zmiennej, zachowanie częściowej redukcji w fazie algebraicznej, stopnie większych zmiennych, ograniczenie do R_{<w}, efektywność i przypadek pusty |
| 619–647, mnożniki | PASS | PASS | sumowanie wykładników po krokach, dopełnienie L, obie implikacje testu nasycenia |
| 649–687, rg-critical-pair | PASS | PASS | wspólna pochodna iff ta sama rodzina, maksimum współrzędnych, znak i nieporównywalność |
| 689–712, rg-critical-cancellation | PASS | PASS | dodatnie pochodne, skrócenie wyrazu wspólnego, ograniczony pierścień i ideał różniczkowy |
| 714–754, rg-coherence | PASS | PASS | nasycenie w odpowiednim podpierścieniu, trójkątność, częściowa autoredukcja, przypadek jednej derywacji |
| 756–798, rg-coherence-test | PASS | PASS | ograniczona redukcja, mnożniki w H, dopełnienie potęg, wyłącznie warunek wystarczający |
| 800–831, pary redukcyjne | PASS | PASS | właściwa pochodna i równe liderzy z różnymi stopniami; warunek A=0, c niezerowe lub e=0, obie implikacje |

Wynik: czysty odczyt partii, 0 nowych R3, 0 S3, 0 DG; bez zmian źródła. Wszystkie 21 różnych celów ref (7 lokalnych, 14 zewnętrznych) rozpoznane; 5/5 blobów zależności zgodnych: DA-02,10,11,12,14. Kontrola statyczna środowisk PASS. Nie wykonano produkcyjnego resolvera, pełnego przeszukania archiwów ani CLI pilotażu z powodu braku checkoutu; ogólny właściciel Buchbergera pozostaje otwarty. Nie ponawiano odbioru zależności. Pełny DG-01/DK-01/E3 oraz CI/PDF i aktywacja otwarte. Pierwsza stabilizacja: 1/4 partii, 2/6 sekcji, 7/22 dowodów, 831/3091 wierszy. Pełne rundy 0/2. Następnie sekcja 3, 4 dowody.
