# DA-19 — druga stabilizacja, partia 1/4

10.12.2026, DA-owner, podstawa odczytu 0bb4b7c3f839c9643e3be4cfbb52ea23092859a1, publikacja na b23eadb9a4d6f966eb863be2b41a544ea15de144, uzgodniono równoległy przyrost bez zmian w DA. Blob 56860a15abf65fb415871951b0532764cf5d28e6 niezmieniony. Aktualne AGENTS odczytane, zgodność standardów i rejestrów potwierdzona; plan oraz raporty 01a/01d. Odrębny drugi odczyt sekcji 1–2, wiersze 1–831; 7 dowodów, 20 grup.

| Jednostka / wiersze | R3 | S3 | Kontrola |
|---|---|---|---|
| 1–56, kontekst | PASS | PASS | dodatnie m,s, char. 0, komutowanie, zmienne, ewaluacja, efektywność oddzielnie |
| 57–74, rg-system | PASS | PASS | skończone F,H, puste zbiory, iloczyn i sprzeczność we wszystkich rozszerzeniach |
| 76–93, generowanie | PASS | PASS | wszystkie pochodne, radykalność dla każdej derywacji |
| 94–107, rg-system-ideal | PASS | PASS | nasycenie dowolnego ideału, wykładnik 0, h=0 |
| 109–156, rg-saturation | PASS | PASS | wspólny wykładnik, Leibniz dla h^(n+1), potęga dla radykalności, obie inkluzje i injektywność w zerowym ilorazie |
| 158–256, rg-universal-consequences | PASS | PASS | jądro ewaluacji, zbiór multiplikatywny, Zorn z pustym łańcuchem, iloczyny pochodnych w zredukowanym ilorazie, maksymalność i pierwszość, ciało ułamków, komutator, ewaluacja, g=1 |
| 258–298, rg-branching | PASS | PASS | rozłączne gałęzie, wszystkie rozszerzenia, złożone nasycenia, b już w H, zero |
| 300–318, topologia | PASS | PASS | dowolne przecięcia, skończone sumy zer nad ciałem, brak utożsamienia z domknięciem |
| 320–344, rg-elimination-ranking | PASS | PASS | oba aksjomaty, podział, bloki i wielowskaźniki |
| 346–405, rg-ranking-well-order | PASS | PASS | Dickson, skończony niepusty zbiór kandydatów, zachowanie pierwszej różnicy krotek, nieskończone poprzedniki |
| 407–432, ranga | PASS | PASS | zmienna wiodąca, stopień, separant, leksykograficzna ranga |
| 433–465, rg-partial-full-reduction | PASS | PASS | zero, stopień stałej, pusta rodzina, różne zmienne wiodące i antyłańcuchy Dicksona |
| 467–496, ograniczony ideał | PASS | PASS | zwykły podpierścień, generatory, pochodne dodatniego rzędu i separant poniżej lidera |
| 497–617, rg-reduction | PASS | PASS | pseudodzielenie w dziedzinie, niezmiennik Mf-g, malejąca największa zabroniona zmienna, częściowa autoredukcja i zachowanie stopni, R_{<w}, skończony test indeksów, pusta rodzina |
| 619–647, mnożniki | PASS | PASS | dopełnienie potęg, powtórzone czynniki, obie implikacje przynależności, niezerowa reszta |
| 649–687, rg-critical-pair | PASS | PASS | wspólna pochodna iff ta sama rodzina, maksimum współrzędnych, unikatowe minimum, nieporównywalność, znak |
| 689–712, rg-critical-cancellation | PASS | PASS | dodatnie rzędy, separanty i wyrazy poniżej w, skrócenie, ideał różniczkowy |
| 714–754, rg-coherence | PASS | PASS | zwykły ideał ograniczony, nasycenie w podpierścieniu, częściowa redukcja, jedna derywacja |
| 756–798, rg-coherence-test | PASS | PASS | czynniki w H i R_{<w}, dopełnienie potęg, wyłącznie warunek wystarczający |
| 800–831, pary redukcyjne | PASS | PASS | właściwa pochodna lub równe liderzy z różnymi stopniami, spadek rangi, równoważność na gałęzi A=0, c niezerowe lub e=0 |

Czysty odczyt: 0 nowych R3/S3/DG; bez zmian. 21/21 celów ref (7 lokalnych, 14 zewnętrznych): deklaracje potwierdzone w źródle i DA-02/10/11/12/14. 5/5 blobów zgodnych: DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539, DA-10 e4c376aaec2144df516310bf939f1e5b5745a743, DA-11 cb3f47ddc352d97de914262e9361d6b1440f5e9f, DA-12 145a959374721b5f81ff33cd1ec6c51665337f76, DA-14 7f1513a7f591a5a2e99f20a0dc3a1552f410f032. JS: 40/40 różnych etykiet, 22 dowody, prawidłowe zagnieżdżenie środowisk. Zgodność semantycznych zastosowań z wcześniejszymi odczytami, bez ponownego odbioru zależności.

Pierwsza stabilizacja 68/68 zachowana; druga 1/4 partii, 2/6 sekcji, 7/22 dowodów, 20/68 grup, 831/3091 wierszy; pełne rundy 1/2. Bez aktywacji, nowych przykładów, formalnych zmian rejestrów, CI/PDF. Brak checkoutu, wykonawczego CLI pilotażu i skanerów; produkcyjny resolver, pełne archiwa, ogólny właściciel Buchbergera otwarci. Następnie druga stabilizacja 2/4 — sekcja 3, 4 dowody.
