# AT-15–16 — odbiór techniczny i formalny, 2026-12-06

Wykorzystano istniejące dowody merytoryczne, bez powtarzania audytów niezmienionych rozdziałów.

- AT-15: raporty iteracji 102 (naprawa), 103 (1/2), 104 (2/2 i sceptyczny odbiór), 104-supplement (osobne potwierdzenie końcowego bloba). Blob końcowy d00d768b58af272678c52565ab3b8ce4b3f75bb9. Przejście z 565acb31247fb62652efeb7c8ef7e3578c39eb72 jest udokumentowaną korektą redakcyjną bez zmiany matematyki. Porównano drzewa commitów 850f56d6b603249b600a737c97927e24145fd8c3, a1c367f6375aba21f4fd6533e2b62d158e48b3f9 i bieżącej gałęzi; zależności AT-05/06/08/11/12/13/14 identyczne. 8 dowodów, 7 przykładów, 12 etykiet, 15 celów odsyłaczy.
- AT-16: raporty iteracji 112, 113, 114, wszystkie na blobie 6ef572193d6e13c706d8b0c51e3a4039ce8c2901, z dowodami 2+1 w obu rejestrach. 10 dowodów, argument ilorazowy w uwadze, 5 przykładów, 11 etykiet, 18 celów odsyłaczy; dziewięć zależności zgodnych.

## CI i PDF

Przebieg 47583931450, commit 0da76675cae108fea80ccac812285ddba3043f64, job 145874470133: SUCCESS. Dwukrotna kompilacja zakresu AT-01–16, bramki nieokreślonych odsyłaczy i overfull hbox oraz publikacja artefaktu PASS. Porównanie drzew tego commitu i bieżącej gałęzi: 19/19 identycznych blobów (16 rozdziałów, preambuła książki, workflow, plik stylu). Preambuła i workflow sprawdzone; nie ponawiano CI bez zmiany wejść.

Pobrano rzeczywisty artefakt 15959008178, audit_at_15_16.pdf, 284 strony, SHA256 8f29a3c7a7fbee717cb242408eca433ec2753cff76738941b9037de5d356b665. Log drugiego przebiegu nie zawiera niezdefiniowanych odsyłaczy/cytowań ani przepełnionych hbox. Wizualna kontrola wszystkich 26 stron zmienionego zakresu (AT-15 s.259–269, AT-16 s.270–284), poprzez render PyMuPDF i arkusze stron; dodatkowo w powiększeniu s.261,277,281 z trzema schematami. Czytelny skład, bez widocznych kolizji, obcięć, brakujących znaków i nieprawidłowości w rysunkach; poprawne numery i odsyłacze. Odbiór techniczny pary PASS. Nie jest to wizualny odbiór wszystkich 284 stron ani kompletnego tomu.

Na tym samym commitcie globalny audyt AT (47583931447) zgłosił 198 błędów i 6 ostrzeżeń, w tym terminologię poza AT-15–16; w logu nie znaleziono błędów z nazwami plików AT-15–16. Cross-volume (47583931438) nie przeszedł testu metryki nakładania treści (0.249 zamiast >0.4); bramki aplikacji również nie wszystkie zielone. Nie nadawano całemu skryptowi PASS i nie osłabiano bramek. Odrębny lokalny odbiór AT-15–16 opiera się na udokumentowanym 2+1 i powyższym CI/PDF. Globalny odbiór po uzgodnionym zakresie pozostaje otwarty. Bez zmian TeX i nowych przykładów.
