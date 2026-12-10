# AZ1-26 — przegląd materiałowy i przydział

11.12.2026. Wejście fb2833dc27f9b575d17006aa497ac2319f365dd6, gałąź az1-integration-2026-12-08. AGENTS i dokumenty §1, DK-01, pilotaż, plan oraz rejestry odczytano. AZ1-25 lokalnie odebrany technicznie; bez ponawiania dowodów. Pozycja drukowana 20, zakres istniejącego planu: Schwarz–Pick, przypadki równości, wyższy rząd, automorfizmy, metryka Poincarégo, Borel–Carathéodory.

## Inwentaryzacja

Odczytano i przeszukano wszystkie 19 aktywnych plików AZ I oraz docs/pl/complex_analysis_materials/zespolone-funkcje-elementarne.tex (521e6759d66da03ec403c7adf3875abc88ba1a58) pod kątem Schwarz, Carathéodory, Poincaré, pseudohiperboliczna i automorfizmów dysku. W AZ1-04 istnieją elementarne automorfizmy, ich własności i zapowiedź klasyfikacji; AZ1-25 odsyła do przyszłego lematu Schwarza. W pozostałych przeszukanych źródłach brak dopasowań. Drzewo 7448 wpisów, nieucięte, nie zawiera pliku AZ1-26. Wyszukiwanie GitHub Schwarz, Borel Carathéodory i pseudohiperboliczna zwróciło 0 wyników; ograniczone do domyślnej gałęzi, nie dowodzi kompletnego przeszukania archiwów. Pełny semantyczny skan archiwów i źródeł innych skryptów pozostaje otwarty. Nie zgłaszamy braku duplikatów globalnie.

## Właściciele i zależności

| ID | Blob | Wykorzystanie |
|---|---|---|
| AZ1-01 | 99a844b81bb8d224104e155350ca3988dcb67e85 | az1:ch:complex-plane, dysk i metryka euklidesowa |
| AZ1-02 | 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0 | az1:thm:complex-derivative-rules |
| AZ1-04 | 059e3ade09bfe6f1c89a98e166491d271a61fd65 | az1:def:mobius-disk-phi, az1:thm:mobius-disk-phi, az1:cor:mobius-disk-transitivity |
| AZ1-08 | 364977f823fb630b0b4527625b960e003c1d8ba8 | az1:thm:cauchy-estimates, jeśli potrzebne |
| AZ1-09 | a4d65eb2a4b36b2d7c34be313b291b8da818c559 | az1:thm:taylor-disk, az1:thm:local-zero-factorization, az1:def:zero-multiplicity |
| AZ1-10 | fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c | az1:thm:maximum-modulus, az1:cor:maximum-modulus-boundary |
| AZ1-25 | 8e0d4ffef53e6a087cfc66c2c046a9a17f108344 | az1:thm:biholomorphism-characterization, az1:thm:biholomorphism-composition |

AZ1-04 zachowuje definicję i dowody wzorów dla varphi_a(z)=(z-a)/(1-bar(a)z), odwrotność varphi_{-a}, pochodną i przechodniość; nie odwracać znaku w konwencji. AZ1-26 dowodzi klasyfikacji wszystkich automorfizmów, nie tylko Möbiusowskich, przez lemat Schwarza dla automorfizmu ustalającego zero i jego odwrotności. AZ1-10 zachowuje zasadę maksimum, AZ1-09 faktoryzację zer. AZ1-26 jest właścicielem nowych wyników w ustalonym zakresie. Nie wykorzystywać twierdzenia Riemanna (późniejszy rozdział) ani wyników zależnych od Schwarza–Picka.

## Plan pisania

1. Lemat Schwarza dla f:D→D z f(0)=0, obie nierówności i oba przypadki równości, wersja z zerem rzędu co najmniej m, w tym f identycznie zero; iloraz przedłużony przez Taylora, maksimum na kołach promienia r<1, przejście r→1. Bez założenia ciągłości na brzegu dysku.
2. Automorfizmy D: definicja grupy przez wcześniejszy biholomorfizm, jednoznaczne parametry a=f^{-1}(0), eta∈S^1, stabilizator zera, wykorzystanie przechodniości z AZ1-04.
3. Schwarz–Pick: postać dwupunktowa i różniczkowa z normalizacją varphi_{f(w)}∘f∘varphi_{-w}; przypadki równości tylko dla różnych punktów lub pochodnej w jednym punkcie; automorfizmy jako przypadki równości. Uwzględnić funkcje stałe.
4. Metryki: jawnie rozróżnić d_D^pseudo=|varphi_w(z)| i d_D^hip=2 artanh(d_D^pseudo), normalizacja odpowiadająca gęstości 2/(1-|z|²) (krzywizna -1; dowód krzywizny nie należy do tej partii). Wykazać dobre określenie, symetrię, dodatnią określoność, niezmienniczość, wzmocnioną nierówność trójkąta pseudo, nierówność dla hip, topologię, zupełność i kontraktywność. Powiązać długość krzywych kawałkami C¹ z metryką poprzez radialne oszacowanie i automorfizmy; jeżeli używana teoria długości wymaga zewnętrznego odsyłacza, ustalić go przed pisaniem tej sekcji. Nie utożsamiać metryki euklidesowej i obu metryk dysku.
5. Borel–Carathéodory: jawne hipotezy dla dysku o promieniu R i poddysku r<R; redukcja przez odjęcie f(a), przekształcenie do dysku i Schwarz, oddzielić przypadek zerowego maksimum części rzeczywistej. Nie narzucać istnienia wartości brzegowych bez założenia.

R3/S3 od tworzenia każdej jednostki. Bez nowych przykładów i rysunków bez zgody; przypadki równości i brzegowe jako składniki dowodów. Plan pięciu sekcji to organizacja zatwierdzonego zakresu, nie dodatkowa kampania. Zgodnie z aktualnym standardem metryk (a09487138bef62b7716ad6de62d533ed31a3e01a) stosować jawne indeksy i różne oznaczenia.

Przydział właściciela AZ I: wyłącznie drafts/pl/complex_analysis_i/26-lemat-schwarza-i-geometria-dysku.tex i jego lokalne raporty/plan. Szkic jeszcze nie istnieje; nie zmieniono aktywnych źródeł, katalogu, rejestrów i ITER6. Nie nadano statusów i nie uruchomiono CI. Następnie tworzenie sekcji 1–2, po sprawdzeniu niezmienności zależności i braku równoległego szkicu.
