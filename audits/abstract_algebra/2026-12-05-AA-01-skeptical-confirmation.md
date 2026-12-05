# AA-01 — sceptyczne potwierdzenie (+1), E i DG-01, 05.12.2026

Źródło e9ff5505eae1f7b39d5f686122f8afc7f0f5ba5e, AA-02 9d6d012c509a7a3317407a92ddfc9506624284f1; zgodność z dwoma raportami stabilizacyjnymi sprawdzona. Odrębny odczyt przez asystenta, nie niezależna recenzja człowieka.

## Dowody
1. Neutralny i odwrotność: dwustronne aksjomaty, skracalność bez przemienności.
2. Potęgi: ujemne wykładniki i zero, przemienność potęg różnych elementów tylko przy gh=hg; brak cyklu w dowodzie.
3. Kryterium podgrupy: skończoność i niepustość, uzyskanie e przez działanie w grupie otaczającej, także gdy wykładnik odwrotności jest zerem.
4. Znak: najpierw inwersje, potem multiplikatywność, bez zakładania niezależności rozkładu; n=1 i n≥2 rozróżnione.
5. Przecięcia: pusta rodzina daje G.
6. Generowanie: G należy do rodziny podgrup, obie inkluzje uzasadnione, pusty zbiór generatorów dopuszczalny.
7. Rząd: dzielenie z resztą dla całkowitych wykładników, przypadek nieskończony.
8. Klasyfikacja cyklicznych: dobrze określona suma klas także przy d=1, bez użycia późniejszych twierdzeń o ilorazach.
9. Podgrupy Z: H={0} oddzielone, minimalny dodatni element bez Bézouta.
10. Podgrupy cyklicznych: przeciwobraz, k=0 wykluczone dopiero w przypadku skończonym, bez Lagrange'a lub późniejszego wzoru na rząd potęgi.
11. Bézout: jedna liczba zerowa dopuszczalna, argument minimalności nie zakłada tezy.
12. Rząd potęgi: d>0, ujemne i zerowe k, n=1, użycie wcześniej wykazanego Bézouta.

## Przykłady i uwagi
Monoidy N i funkcji: brak odwrotności konkretnego elementu, przypadek jednoelementowy. Grupy liczbowe: znaki i domknięcie. S3: konwencja składania, oba iloczyny i liczność. A4: rozłączne typy, parzystość, kompletność. GL/SL: charakterystyka 2 i n=1. D4: niezależność wyboru osi, obrazy niewspółliniowe, osiem różnych symetrii i górna granica osiem. Suma i iloczyn podgrup: przemienność użyta we właściwym miejscu; HK nie zawiera odwrotności st. Z/12Z: wszystkie podgrupy i generatory, d=1 i d=12. Uwagi: łączność nie implikuje przemienności; zapowiedź kontrprzykładu A4 w AA-02 nie jest przesłanką żadnego dowodu AA-01.

Wynik merytoryczny: PASS obu standardów, 12 dowodów, 8 przykładów, 2 uwagi. Nie znaleziono koniecznej korekty ani cyklu logicznego. Procedura 2+1 domknięta.

## CI
Po aktualizacji manifestu commit 6e308f5eba13ff4db363db4853241584b047214f: run 47517063694 Algebra books validation PASS, job 145664866034: manifesty, regresje, kompilacja do stabilizacji aux, upload artefaktu PASS. Log: 3724 testy, końcowy abstract_algebra.pdf 206 stron. Wstępne ostrzeżenia o odsyłaczach wystąpiły przed końcową stabilizacją; kontrola logu w workflow PASS. Notacja run 47517063723 PASS. Artefakt 15931513087 istnieje, niewygasły. Wcześniejszy run 47517012857 FAIL przed aktualizacją manifestu; wcześniejsze algebra split i application również FAIL, nie przypisuje się im późniejszego PASS bez sprawdzenia. Wizualny odbiór PDF nie wykonany. Formalne E3/DG-01 pozostają otwarte. Bez zmian TeX.
