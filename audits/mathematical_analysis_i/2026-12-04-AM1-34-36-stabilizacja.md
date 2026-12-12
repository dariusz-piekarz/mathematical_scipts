# AM1-34–36 — kontrola stabilizacyjna i dane wykresów

| Rozdział | Blob | Stabilizacja |
|---|---|---|
| AM1-34 | 2aad88b9c12019f7f642796ebf8730125891ff18 | 1/2 |
| AM1-35 | 2a1c2ccb96f98816403e0d8bf409d16651a0cdd8 | 0/2 po korekcie |
| AM1-36 | 0b6c415a0fe3b86b172209ed1e81e2fc82afa4db | 2/2 + kontrola sceptyczna tego samego audytora |

AM1-34: ponowna kontrola treści matematycznej na niezmienionym blobie, z celowym ponownym odczytem definicji i dowodu wielomianowości oraz ortogonalności. Istnienie przedłużenia T_n wynika z rekurencji, jednoznaczność z tożsamości wielomianów na przedziale. Sprawdzono przykłady śródtekstowe: wartości Gamma i Beta, normalizację Fresnela, P/Q dla całkowitych argumentów, trzy elementarne I_z, równania Lamberta, przypadek k=0 Jacobiego, 12 wielomianów stopni 1–3 oraz dwie redukcje hipergeometryczne. Brak środowisk przyklad; licznik jawnych przykładów 0 nie oznacza braku przykładów śródtekstowych.

Kontrola numeryczna AM1-34: wyodrębniono wszystkie 5208 par współrzędnych z 23 środowisk tikzpicture. Dla wykresów poza Lambertem (5006 punktów) obliczono niezależne wartości przy zapisanych argumentach, korzystając z kwadratury Simpsona, szeregów, rekurencji, aproksymacji Lanczosa, sumowania Eulera i Eulera–Maclaurina oraz numerycznego odwrócenia funkcji amplitudy Jacobiego (moduł 0.8, parametr 0.64). Maksymalna różnica 5.020221e-6 (dzeta/eta), poniżej tolerancji 5.1e-6 uwzględniającej błąd numeryczny. Dla dwóch gałęzi Lamberta początkowe badanie reszty y exp(y)-x nie uwzględniało propagacji zaokrągleń; odtworzono równomierne siatki od -1/e do odpowiednio 2 i -0.07 i rozwiązano równanie przez bisekcję na właściwej gałęzi. Wszystkie 202 pary zgodne z zaokrągleniem obu współrzędnych do 5 miejsc, maksymalny błąd x 4.963e-6, y 4.948e-6. Wynik wszystkich 23 źródeł wykresów: PASS w ramach kontroli numerycznej, nie certyfikowanej arytmetyki przedziałowej. Nie renderowano PDF.

AM1-35: ponowna kontrola kryterium Jordana po usunięciu powtórzenia. Wydzielono a=b, gdy wszystkie warunki zachodzą i wszystkie wartości są zerowe, ponieważ przywoływane kryterium Lebesgue'a zakłada a<b. Commit d75c67e7ff004921871c87344129dc4595df9623. Pozostałe odczytane wcześniej argumenty pozostają bez zmian. Stabilizacja resetowana po korekcie; potrzebne dwa czyste odczyty.

AM1-36: drugi pełny odczyt 4 dowodów. Kontrola sceptyczna: w metodzie środkowej czynnik 1/24, w trapezach 1/12 i znak dla wypukłych, w Simpsonie skok K'''=4h/3, wartości brzegowe i norma całkowa h^5/90, w Gaussie cztery różne zera g' nawet dla x poza przedziałem węzłów i stała 1/135. Kontrprzykład dla estymatora Richardsona, warunki gładkości i błąd zaokrągleń poprawne. Bez zmian. Dwa jawne przykłady i jeden rysunek pozostają poprawne źródłowo.

Bez nowych przykładów. Niezależny odbiór, formalne E3/DG-01 oraz CI i PDF pozostają otwarte. AM2 bez zmian.
