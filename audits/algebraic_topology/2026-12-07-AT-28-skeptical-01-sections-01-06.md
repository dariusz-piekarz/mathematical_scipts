# AT-28 — sceptyczny odbiór teorii §§1–6 i przykładów 1–6
2026-12-07. Odczyt źródła 4f7b9bce8a18a5bec2c6a9931d5eb16663557e82 (wiersze 1–532) oraz pełnych trzech modułów wspólnych; odrębny od dwóch stabilizacji. Bez zmian TeX.

## Teoria
- §1 PASS. Klasa całkowita hiperpłaszczyzny zależy od zanurzenia; normalizacja formy Kählera jest konieczna do zejścia izomorfizmu do Q. Orientacja zespolona i zwartość są zapewnione; przypadek n=0 nie wymaga dodatniego stopnia.
- §2 PASS. Gładkość przekroju dotyczy podschematu; Bertini i geometryczne twierdzenie o dołączaniu komórek są jawnymi wynikami zewnętrznymi. Brak komórek względnych stopnia <n uzasadnia dokładnie izomorfizm dla q<n−1 i monomorfizm na granicy. Spójność Y wynika z H^0; dla n=2 w homotopii otrzymuje się tylko surjekcję pi_1. Nie rozszerzać twierdzenia na dowolny dzielnik ani stopień n. Otwarta wcześniejsza korekta „projektową” → „rzutową” w module wspólnym.
- §3 PASS. Sprawdzono, że komutator na L^rv ma wartość n−k−2r; współczynnik r(n−k−r+1) ma właściwy znak, wymusza brak prymitywnych wektorów ponad stopniem n oraz zakończenie łańcucha. Ortogonalność różnych łańcuchów wykorzystuje adjunkt i ker Lambda, a symetria indeksów daje surjektywność, nie tylko iniektywność. Tożsamości Kählerowskie i harmoniczne reprezentanty są jawnie przyjęte; przejście Q→R jest wiernym rozszerzeniem skalarów dla skończonych przestrzeni.
- §4 PASS. Na nieprymitywnych składnikach r≥1 wykładnik r+n−k+1 nie przekracza długości n−k+2r, więc jądro jest dokładnie prymitywne; obrazy nie znoszą się dzięki ortogonalności. Formuła Weila zastosowana do sprzężenia a ma czynnik i^(p−q), a znak (−1)^(k(k−1)/2); iloczyn z (n−k)! daje dodatnią normę. Kontrola granicznych k=0 i k=n nie ujawnia sprzeczności. Nie przypisuje się rozdziałowi samodzielnego dowodu punktowej formuły Weila.
- §5 PASS. Ext jest torsyjne dzięki skończonej generowalności; parowanie UCT i PD indukuje unimodularność na wolnej części, bez założenia braku torsji. Część rzeczywista H^(2,0)+H^(0,2) jest dodatnia dla dowolnego b+bar b, nie jedynie dla wybranych wektorów bazy; H^(1,1) prymitywne ujemne, kierunek Kählerowski dodatni. Znaki zgodne z orientacją zespoloną.
- §6 PASS. Podniesienie zmiany współrzędnych przez A(z) jest odwracalne lokalnie, zgodność sklejeń wynika z gęstości dopełnienia E. Normalna tautologiczna i konormalna O(1) dają E²=−1 również lokalnie. Mayer–Vietoris po dodaniu kołnierzy, restrykcja e=(0,−eta), względna orientacja U i stopień jeden dają rozkład całkowity oraz zachowanie grup w pozostałych stopniach. Ortogonalność wynika z projekcji stałej E→p; liczby Bettiego i sygnatura dotyczą części wolnej.

## Przykłady — sceptyczny odbiór 1–6
Wykorzystano poprzednią kontrolę rachunkową; nie przeliczano od podstaw ani nie powtarzano testów listingu.
1. PASS. P² i P¹ spełniają hipotezy; izomorfizm w stopniu 2 wynika z naturalności c1, nie ze słabego Lefschetza.
2. PASS. Punkt bazowy i gładki przekrój powierzchni zapewniają właściwy przypadek epimorfizmu pi_1; nie twierdzi się iniektywności.
3. PASS. Orientacja zespolona normalizuje całkę h²; macierz (1) i liczby Hodge'a są zgodne.
4. PASS. Wolna baza z Künnetha i orientacja iloczynowa uzasadniają macierz hiperboliczną; sygnatura jako para (1,1) jest zgodna z twierdzeniem.
5. PASS. H i E to klasy kohomologii, nie niejawne transformaty właściwe; H nie jest Kählerowska przez całkę po E. Dodatnia kombinacja form z obu czynników ograniczona do gładkiego modelu incydencyjnego uzasadnia H−epsilon E dla 0<epsilon<1.
6. PASS. Indukcja używa całkowitych przeciwobrazów poprzednich klas również dla punktów nieskończenie bliskich; przypadek r=0 jest dozwolony. Listing implementuje macierz diagonalną i zgodne niezmienniki; sprawdzenie uruchomienia pozostaje techniczne.

## Stan
Moduły sprawdzone: slabe_twierdzenie_lefschetza.tex 1089e360ef97a08724f5538fa42d0edd69d7a179; rozdmuchanie_punktu_normalna.tex 325196761a3ad18a89f0c023f50d3af1b382a335; rozdmuchanie_punktu_kohomologia.tex 1c9a253d7031c8f84afbd08f44a1e5763ef9bac9. Pozostałe zależności wymagają końcowej kontroli aktualności. Naprawczy i obie stabilizacje teorii 12/12; sceptyczny odbiór teorii 6/12; czysty audyt przykładów 11/11; sceptyczny odbiór przykładów 6/11. E3 i DG-01 formalnie otwarte. CI, PDF, resolver, listingi i wspólna korekta terminologiczna otwarte. Następnie §§7–12 i przykłady 7–11.
