# AT-29 — domknięcie pierwszej stabilizacji §§5–9 i czystego audytu przykładów 6–9
2026-12-07. Odczyt odrębny od audytu naprawczego. Blob 400bb4a5ef0e78c255f877a791a3f17040a11d41 → fade9a2a8ba7745083508b5b40317a8842b7b02e (commit d8653940f75332a9de9086b0a3076bd8deacb7f1).
- §5 PASS: względne HLP dla par CW pozwala porównać dwa podniesienia z ustalonym początkiem; odwrócenie kontrakcji daje przekrój zgodny na brzegu. Lematu komórkowego o kocyklu i realizacji zmian nie udaje się dowodzić samą relacją ∂²=0; pozostaje jawnie przyjęty. Współczynniki lokalne i zależność kolejnych przeszkód od rozszerzeń prawidłowe.
- §6 PASS: dokładność daje beta rho=0, stąd kwadrat Sq¹ jest zerowy; w formule Adema górny indeks dwumianowy nieujemny dla dopuszczalnych j. Trzy podstawienia zgodne z konwencją. Poprawiono tytuł, nazwy homomorfizmu i odsyłacz; §1 wyłącznie korekta terminologiczna.
- §7 PASS: pary stożków są r-spójne; ekscyzja w stopniu q<2r daje izomorfizm dla k=q−1≤2r−2, a epi dla k=2r−1. Identyfikacja z zawieszeniem poprzez sklejenie stożków, zredukowane zawieszenie przez iloraz ściągalnego podkompleksu. Poprawiono nazwy twierdzeń.
- §8 PASS warunkowy: przesunięcie dokładnych trajektorii i odcięcie na stałym przedziale daje błąd wykładniczy niezależnie od R; waga na nośniku jest jednostajnie ograniczona. Przyjęty operator Q_R jawnie liniowy, ograniczony i o obrazie w dopełnieniu jądra; D_R Q_R=id daje Q_R D_R=id na tym dopełnieniu. Ważone oszacowanie Sobolewa i ograniczona pochodna logarytmiczna wagi wystarczają do oszacowania nieliniowości. Dla promienia a_R=2CC_0 exp(−cR) warunek 2CKa_R<1 zapewnia zachowanie kuli i kontrakcję. Pełność, orientacje i jednostajny prawy odwrotny pozostają nieudowodnionymi zależnościami.
- §9 PASS: rozdzielono definicję, udowodnione wyniki oraz zewnętrzne zależności. Poprawiono nazewnictwo.
## Czysty audyt przykładów (procedura 1+1)
6. PASS. Wykorzystano wcześniejsze rachunki modulo 2; obie strony relacji na t³ zerowe, nie jest to dowód uniwersalny.
7. PASS. Parzystość stopni i wzór Cartana zapewniają zadany wzór, także m=0.
8. PASS. Przykład nie stosuje wniosku sformułowanego dla r≥2 do r=1.
9. PASS merytoryczny. Dodatni promień i ściśle malejąca wysokość dla s<1; dla s=1 iloraz osobno każdej składowej brzegu daje sferę. Listing bez zmian, test w przeglądarce odłożony.
## Technika
13/13 etykiet zachowanych, 8/8 unikatowych zwykłych celów lokalnych, 10 dowodów, 9 przykładów i 2 listingi. Zapis źródła i ponowny odczyt blobu potwierdzone. CI poprzedniego źródła: globalne AT 47878948158 PASS, polska terminologia 47878948274 PASS, bramka notacji 47878948192 FAIL, aplikacja 47878948186 anulowana; lokalne AT i AT-DG-AG w toku w chwili odczytu. CI nowego blobu niepotwierdzone. Nie wykonano PDF ani testów przeglądarki.
Postęp: naprawczy 9/9; pierwsza stabilizacja 9/9; czysty audyt przykładów 9/9. Druga stabilizacja i sceptyczne odbiory 0/9, E3/DG-01 formalnie otwarte. Następnie druga stabilizacja §§1–5.
