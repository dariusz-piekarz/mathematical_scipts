# DA-19 — druga stabilizacja, partia 3/4

11.12.2026, DA-owner, podstawa odczytu `163751b4dab67379bad440ec7772459dfa0991c5`, blob `56860a15abf65fb415871951b0532764cf5d28e6` -> `0cc20f83bf66833406860002b2fd9b0dcec46f74`. Aktualne AGENTS, standardy, plan, rejestry, raporty 01c, 01d, 02b i repair-03. Odrębny drugi odczyt sekcji 4, wiersze 1443–2198, 756 wierszy, 3 dowody, 14 grup. Weryfikacja publikacji na podstawie udokumentowanego odczytu repair-03, bez nowego odczytu PDF.

| Jednostka / wiersze | R3 | S3 | Kontrola |
|---|---|---|---|
| 1443–1462, kontekst | PASS | PASS | efektywność i komutowanie, wariant pełnych par |
| 1464–1493, rg-autoreduced-ranks | PASS | PASS | rangi stałych i zera, leksykograficzny porządek z odwróconym prefiksem, autoredukcja jednomianów |
| 1495–1596, rg-interleaved-reduction | PASS | PASS | oba rodzaje pseudodzielenia, niezmiennik, stopnie wyższych zmiennych, spadek największej zabronionej zmiennej, rangi dzielników i ograniczony ideał |
| 1598–1654, rg-queue-state | PASS | PASS | typy danych, kolejność par, singleton, F_G uwzględnia większe elementy par redukcyjnych |
| 1656–1700, rg-three-branches | PASS | PASS | znikanie wyrazu najwyższego stopnia, trzy rozłączne przypadki, odwracalność d, konsekwencje we wszystkich rozszerzeniach |
| 1702–1791, reguły kolejki | PASS | PASS | S3-34 zachowany, test przed pobraniem, zera i stałe, aktualizacja trzech gałęzi, zachowanie wszystkich nowych par, autoredukcja rang |
| 1793–1852, N1–N6 | PASS | PASS | ograniczone ideały ze stałymi, różnica między N2 i N3, zgodność z I1–I6 na podstawie repair-03 |
| 1853–1866, q w I(G) | PASS | PASS | N2, N4, N5, oba rodzaje par i równania, odwracalność na zbiorze rozwiązań |
| 1868–1926, końcowa redukcja | PASS | PASS | największa zabroniona pochodna, spadek rangi i sprzeczność, zachowanie rang, zakończenie, cytowane Propozycje 29–35 |
| 1928–1975, test sprzeczności | PASS | poprawiono | wybór X0 dopasowany jawnie do hipotez skończonego pierścienia, lokalizacja, h=0, stała w bazie Gröbnera |
| 1977–2017, rg-algorithm | PASS | PASS | jawny wynik zewnętrzny, wariant pełnych par, pusty rozkład |
| 2018–2088, silniejszy N3 | PASS | PASS | ograniczone inkluzje, skończony zapis i dobór d, rozliczenie par już rozwiązanych, niepobranych, nowych i pobranych, q=0 i osobliwe gałęzie |
| 2090–2123, rg-global-queue-invariant | PASS | poprawiono | jawne granice iteracji, indukcja, zachowanie przecięcia, sprzeczność, przejście do L, duplikaty |
| 2125–2198, zakończenie | PASS | PASS | trzy poziomy porządku, skończenie rozgałęzione drzewa równań i stanów, brak pierwszości i minimalności |

S3-35 (1930–1932): X0 jawnie wybieramy spośród zmiennych częściowo zredukowanych względem końcowego zbioru A-bar, zawierających wszystkie zmienne A-bar i S-bar. Istnienie wynika z regularności i skończoności, stosujemy dokładnie wybór z rg-finite-algebraic-ring i rg-regular-radical. Wcześniejszy opis nie określał tego ograniczenia. S3-36 (2092): zamiast nieokreślonego „na każdym etapie” jawnie „przed pierwszą iteracją i po każdej pełnej iteracji”; w trakcie usunięcia G przed dodaniem potomków przecięcie nie musi być zachowane. Dowód już był indukcją po liczbie iteracji. Obie poprawki lokalne, bez zmiany dowodów, 0 nowych R3, 2 S3, 0 DG. Odczyt 12/14 grup czysty; dwie poprawione grupy wymagają dwóch czystych odczytów po ostatniej zmianie (AGENTS §5.1, nowy materiał), bez ponawiania pozostałych jednostek. Historyczna pierwsza runda zakończona na poprzednim blobie, na aktualnym 66/68 grup ma ważny pierwszy odczyt, drugi 44/68; globalne pełne rundy aktualnego źródła chwilowo 0/2. Druga stabilizacja odczyt 3/4 partii, 4/6 sekcji, 14/22 dowodów, 46/68 grup, 2196/3091 wierszy; 2/4 partii w pełni czyste. Wśród 14 odczytanych dowodów 13 ma czysty drugi odczyt wraz ze sformułowaniem, globalny niezmiennik wymaga lokalnej rewalidacji. Nie resetuje się niezmienionego zakresu.

Kontrola statyczna JS: 40/40 różnych etykiet, wszystkie 22 bloki proof bajtowo identyczne, 10/10 lokalnych celów ref, poprawne zagnieżdżenie środowisk, 3091 wierszy. Odwrócenie obu podmian przywraca dokładnie źródło wejściowe. 5/5 bezpośrednich blobów zgodnych: DA-02 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539, DA-10 e4c376aaec2144df516310bf939f1e5b5745a743, DA-11 cb3f47ddc352d97de914262e9361d6b1440f5e9f, DA-12 145a959374721b5f81ff33cd1ec6c51665337f76, DA-14 7f1513a7f591a5a2e99f20a0dc3a1552f410f032. Nie ponawiano odbioru zależności.

Bez aktywacji, nowych przykładów, formalnych zmian rejestrów i CI/PDF. Brak checkoutu, wykonawczego CLI pilotażu i skanerów; produkcyjny resolver, pełne archiwa, ogólny właściciel Buchbergera otwarci. Następnie pierwszy lokalny czysty odczyt S3-35/36, następnie odrębny drugi lokalny odczyt, potem druga stabilizacja partii 4/4 (sekcje 5–6, 8 dowodów).

Uzgodniono HEAD publikacji `737d9a18118729420027f7135fc43fbad871a1d0`, bez zmian w DA ani standardach.
