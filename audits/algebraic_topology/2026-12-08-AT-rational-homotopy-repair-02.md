# AT — wymierna teoria homotopii: audyt naprawczy 02

Data 08.12.2026. Wejście 9a8461e011b84876b24d96c09eee0fecfbd50ad4, blob d52d2d9408d024628000919664c9789a164ef281. Zakres: sekcje 4–5. Odczyt naprawczy, nie stabilizacja.

| Jednostka | Wynik |
|---|---|
| thm:at-rat-minimal-existence | Uzupełnienie obrazu w H^n, następnie zabicie jądra H^{n+1}: poprawna indukcja. Dopisano stopnie, reprezentanty, niezmienność niższej kohomologii, obraz d i zgodność sumy rosnącej. |
| cor:at-rat-space-model | Jawne zastosowania Hurewicza i współczynników uniwersalnych. |
| thm:at-rat-minimal-rigidity | Ciąg dokładny poprawny; doprecyzowano część liniową, izomorfizmy jąder i ilorazów, wzór odwrotności i oba złożenia. |
| fact:at-rat-sullivan-comparison | FHT 14.12 i wniosek, 15.11 i uwaga 1, 17.10, 17.12, 17.15. Uściślono skończony typ, kierunek parowania, kontrawariantność i homotopię morfizmów. |
| lem:at-rat-power-model | Zweryfikowano stopień, parzystość, brak dzielników zera i obraz d. Doprecyzowano minimalność oraz przeniesienie mnożenia do PL. |
| ex:at-rat-odd-sphere | Baza 1,x, x²=0, d=0. Jedyny generator stopnia m; wymierna grupa Q w stopniu m. |
| ex:at-rat-even-sphere | d(x^j y)=x^{j+2}, j≥0, baza 1,x; generatory w m,2m−1. |
| ex:at-rat-projective | d(x^j y)=x^{j+k+1}; baza 1,x,...,x^k; generatory w 2,2k+1; k=0 bez generatorów. Dopisano przejście Z→Q. |
| thm:at-rat-product | Sprawdzono cztery znaki Leibniza modulo 2 i dwa znoszące się znaki d². Dopisano kontrakcję i hipotezy Künnetha. |
| ex:at-rat-s2-product | H^4 ma bazę [x1x2], obraz d rozpięty przez x1²,x2². Dwa generatory w stopniach 2 i 3. |
| def:at-rat-formality, cor:at-rat-examples-formal | Doprecyzowano ciąg quasi-izomorfizmów i morfizmy dla sfer, modeli potęgowych i iloczynów. |

Źródła: FHT Rational Homotopy Theory (2001), tw. 14.12 i wniosek, 15.11 z uwagą 1, 17.10, 17.12, 17.15, https://djvu.online/file/de1o1UEQ3Qp4m. Hatcher Algebraic Topology §3.2, https://pi.math.cornell.edu/~hatcher/AT/ATch3.2.pdf, tw. 3.15 s.216 i tw. 3.19 s.220 (tekst i strony PDF sprawdzone). Dokładny numer wyniku o reprezentantach z FHT §12(c) do potwierdzenia. Cztery przykłady sprawdzone rachunkowo w odczycie naprawczym; nie jest to czysty odbiór 1+1. Nowe cele odsyłaczy sprawdzone na bazie 3c6e084: AT-03 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1, AT-06 e4e8fee73a5edffeaa50fbe308e8e6fb59e60416, AT-08 a0b3aa521a2b6eba7f6ddd57062f4decd47dc606. Pełna kontrola archiwów otwarta. Statycznie: 7 sekcji, 13 dowodów, 7 przykładów, 43 zachowane etykiety, 15 różnych zewnętrznych celów ref, poprawne parowanie środowisk. Sekcje 1–3 i 6–7 identyczne bajtowo. Nie uruchomiono CI ani kompilacji, nie zmieniono rejestrów i katalogu. Audyt naprawczy 5/7, stabilizacje i czysty odbiór przykładów otwarte. Następnie sekcje 6–7.
