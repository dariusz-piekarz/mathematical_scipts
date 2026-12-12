# HA — rewalidacja E po migracjach i korektach (2026-12-04)

Punkt odniesienia: rejestr E z 30 listopada (18 E3, 7 E2). PDF i aplikacja z commitu 551a485 przeszły (46378582369 i 46378582346), ale od tego czasu zmieniły się źródła i zależności.

## Zgodność zakresu przykładów
Porównano treść środowisk przyklad i różnice w liniach dla HA-13, 14, 15, 17, 20, 21, 22, 23, 24, 25. Przed dzisiejszą edycją środowiska były identyczne. Zmiany dotyczyły zapisania dziedzin całek, argumentów funkcji i w HA-24 terminologii zanurzenia. DT-10: terminologia zanurzenia; DT-12: jawna dziedzina całki splotu; ME-23: dziedzina całki po SO(n). Nie stwierdzono zmiany wyniku rachunków w tych różnicach. To kontrola zgodności, nie trzy nowe niezależne audyty.

HA-09: zależności ME-24 i ME-25 przeniesiono odpowiednio do GMT-01 i GMT-02 bez zmiany blobów dc0617f5844848512a5423e7b171c7326691ae9f i 3cc5e673bc5ea8f56ccdfecd205765d024695342. Zachowano historyczne dowody odbioru. HA-14,17,21–24: poprzedni E3 dotyczył starszych blobów; do ponownego potwierdzenia bieżącego składu i zgodności zależności. Nie stwierdzono potrzeby rozbudowy ich przykładów na podstawie różnic.

## Dzisiejsze edycje
- HA-16, 95dc1aa: przykład Gaussa przeniesiony bezpośrednio za dowód twierdzenia o wygładzaniu; poprawiono literówkę „unitarą”. Blob 101d554d874e5cceb26bf690ec8acfb074940af0.
- HA-18, 18ead36: przykład jądra Bessela przeniesiony za dowód twierdzenia o własnościach jądra. Blob 51165d73668ae2ef817451f126598bf39246681e.
- HA-20, 7eec136: warunek nośnika atomu zapisany zgodnie z definicją jako znikanie prawie wszędzie poza Q. Blob af64cebbbf17b0c57e9efbcbd895cf5086bcf9aa.
- HA-25, e637740: rozróżniono miarę liczącą na G od znormalizowanej miary liczącej na grupie dualnej, o masie 1/5 na charakterze. Blob 6577497a7241eed38a42f28498e07ccb90bcce42.

## Pierwszy odczyt na bieżącym blobie
HA-13: 7a20667c25aef469f05b0ef871f84c6b2ce504a2; DT-10 c404a71c4f029968538eab07a92fd5a4ef14516e. Ponownie odczytano przykład, zweryfikowano normę mnożnika przez otwarte otoczenie e_j, tożsamości sum kwadratów i antysprzężoność, oraz nieciągłość iloczynu z Gaussowskim testem. Trzy dopisane obszary całkowania w pozostałej części rozdziału nie zmieniają obliczeń.

HA-15: 5e3a4b0e2429ce34cc1146ccde5ab920bcfefbe5; HA-12 3b8bb463b893f29c303bc55f1ceb3b873984fcdb. Ponownie odczytano przykład. Dla x=−s dolny koniec całkowania to max(0,ε−s), dla x=1+s górny koniec min(1,1+s−ε) w zakresie 0<ε<s+1. Dla ε≥s+1 całka jest zerowa. Supremum to log((s+1)/s)/π; nieograniczoność istotna nie przeczy słabemu typowi. Zmiany poza przykładem dotyczą jawnego zapisu parowania L².

HA-25: 6577497a7241eed38a42f28498e07ccb90bcce42; ME-23 f83ad003be4d8b242756024dbeb59d978f9173a1. Ponownie odczytano oba przykłady po korekcie. W S3 złożenia transpozycji są różne, a splot funkcji jednopunktowych daje iloczyn w grupie. W Z/5Z cztery składniki splotu to δ2−δ4+2δ3−2δ0. Iloczyn transformat wykorzystuje ω^(−5k)=1. Suma modułów do kwadratu wynosi 25, norma kwadratowa na G wynosi 5, a miara dualna przypisuje 1/5 każdemu charakterowi. Nie znaleziono nowego błędu w tych przykładach ani w zmienionym fragmencie całki po grupie dualnej.

## CI
Na e637740 integracja DT/HA 47299058372 PASS i terminologia 47299058167 PASS. Pełny PDF 47299058124 oraz aplikacja 47299058159 uruchomione; wynik i kontrola wizualna jeszcze niepotwierdzone. Nie przyznano nowego E3.
