# RTPC-28 — audyt naprawczy sekcji 2, partia 4 (15.12.2026)

Przydział RTPC-DK01-28-2026-12-15. Kontynuacja raportu 2026-12-15-RTPC-28-section2-part3.md, bez ponawiania dowodu podstawowego. Blob wejściowy bd89cec8400a85623949cb79daa2e08f2cb493ef, końcowy bf1a3a43a32ba9c5fdaf16ae6d5db6951a97b95a; commit 78d9f4341d0933b47e3e59909c6647c2d0b75024.

## thm:rnp-lipschitz15b — alternatywny dowód implikacji (3) => (1)

R3 — naprawy kompletności: bezwzględna ciągłość wariacji wynika z hipotez, a nie z istnienia gęstości. Dla zmiany miary jawnie wybrano przedstawiciela będącego punktową granicą mierzalnych funkcji prostych, sprawdzono całkowalność i przeniesienie tożsamości z funkcji prostych na granicę L1. Uzupełniono rozkład atomowy: dodatnie atomy modulo zbiory zerowe, rozłączanie reprezentantów, przypadki pustego i skończonego zbioru indeksów, całkowalność gęstości części atomowej. Jawnie ograniczono przestrzeń mierzalną i miary do części bezatomowej. Konstrukcja podziałów wykorzystuje kontrakcje uśrednień i lemat dzielenia miary, zapewniając maksimum miar komórek <= M 2^{-n} na poziomie n+1 oraz skoki norm L1 >= epsilon/2. Uzasadniono podział przedziału na komórki dodatniej długości, zachowanie przyrostów i gęstość zbioru końców. Po przeskalowaniu stosuje się warunek (3) i wcześniejszy lemat Newtona–Leibniza do przedstawiciela v pochodnej. Uśrednienia po przedziałach wraz z singletonem {0} zbiegają do v w L1: dopisano konstrukcję ciągłej aproksymacji funkcji charakterystycznych, przypadki brzegowe, moduł ciągłości oraz pełne oszacowanie przez kontrakcje. Otrzymana sprzeczność i połączenie obu części dają gęstość względem wariacji, następnie względem pierwotnej miary.

S3 — doprecyzowano dziedziny, typy miar, atomów, indeksy i kwantyfikację, definicję rozdrobnienia, komórki zerowe, funkcje proste, zapis całek Bochnera, przedstawiciela pochodnej, operator uśredniania i moduł ciągłości. Nie zmieniano strategii dowodu ani etykiet.

Kontrola statyczna: jeden proof, środowiska zbilansowane, etykiety identyczne, tekst poza dowodem niezmieniony. Siedem celów ref/eqref potwierdzonych w RTPC-28, RTPC-22 (0fd7a8e40ecd2149f495e405b1580a33b9b29aff) i RTPC-27 (9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77). Bez uruchamiania pełnego resolvera i CI/PDF.

Stan: 14/36 jednostek w całości objętych audytem naprawczym, 13/27 dowodów, 1/5 przykładów. Oba dowody charakteryzacji RNP odczytane i naprawione; nie jest to czysty odczyt stabilizacyjny, 0/2. E0, DG-01 in_progress, formalizacja otwarta.

**RTPC-28 — Następnie:** audyt naprawczy sekcji 2, partia 5 — dziedziczenie RNP oraz kontrprzykłady krzywych Lipschitza w przestrzeniach C([0,1]) i L1. Bez ponawiania obu dowodów charakteryzacji RNP.
