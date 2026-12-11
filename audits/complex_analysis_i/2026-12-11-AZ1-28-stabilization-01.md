# AZ1-28 — pierwsza stabilizacja teorii

11.12.2026, wejście a8e9d71423b9fcfe46fe1afe86f9e0cb07796e89, źródło wejściowe 1742e3ec6c7b404829194c9e798fea0eeb6393ab. Odrębny odczyt 1008/1008 wierszy po naprawach 01–02. Jedna mechaniczna korekta językowa przed zamknięciem odczytu: w w. 719–720 usunięto nadmiarowe „a” po „Z kolei”. Porównanie całych ciągów znaków po odwrotnej zamianie potwierdza, że jest to jedyna różnica źródła; bez zmiany formuł, twierdzeń, dowodów, odsyłaczy i liczby wierszy. Ponownie odczytano akapit 713–739 po korekcie. Nie resetuje ona stabilizacji matematycznej zgodnie z AGENTS §5.1. Pierwszy odczyt czysty merytorycznie, nie jest recenzją niezależnej osoby.

| Zakres (wiersze po korekcie) | R3 | S3 | Uzasadnienie odczytu |
|---|---|---|---|
| 1–66 | PASS | PASS | Metryki i domknięcia w C, definicja obszaru, właściwości, jednospójności z ustaleniem dowolnego punktu bazowego, O i O*, pierwiastki dla funkcji bez zer; typy obu odwrotności, pochodna niezerowa z reguły łańcuchowej. |
| 67–103 | PASS | PASS | Rodzina dopuszczalna ma jawny obszar i punkt, obraz w D, normalizację; automorfizm phi_b z mianownikiem niezerowym, pochodne w 0 i b poprawne. |
| 105–178 | PASS | PASS | Właściwość zapewnia b spoza U; g²=z-b wymusza iniektywność i rozłączność g(U),-g(U); g niestała na obszarze; otwartość daje pominięte koło; odwrotność ma mianownik >=epsilon, afiniczna normalizacja daje moduł <=2/3. |
| 183–268 | PASS | PASS | Supremum po niepustej rodzinie, Cauchy daje skończoność, niezerowa pochodna dodatniość; obroty zachowują rodzinę, Montel daje granicę w O(U), Weierstrass pochodną M, Hurwitz iniektywność, maksimum modułu wyklucza brzeg D. |
| 270–354 | PASS | PASS | Pominięty b nie jest 0, |b|<1; phi_b∘F bez zer, pierwiastek g ma obraz w D i jest iniektywny; c²=-b, G dopuszczalne; wzór na |G'| poprawny, ścisły wzrost dla 0<|b|<1. F jest biholomorfizmem na obraz. |
| 359–390 | PASS | PASS | T=H∘F^{-1} typowany, T(0)=0, pochodna dodatnia; klasyfikacja wymusza obrót o współczynniku 1. |
| 392–409 | PASS | PASS | Jednospójność daje własność pierwiastków na mocy AZ1-07, istnienie i jednoznaczność z wcześniejszych jednostek. |
| 411–489 | PASS | PASS | Osobno C (kontrakcja liniowa, drogowa spójność) i właściwy obszar (kontrakcja przeniesiona przez F^{-1}, obraz w D, wszystkie warunki brzegowe homotopii); dowolny punkt bazowy; Liouville wyklucza C w tezie mapowania. |
| 491–550 | PASS | PASS | q=h'/2, Schwarz dla phi_{1/2}∘q, mianownik niezerowy; oszacowanie 3|z|/(2-|z|) i 3/7<1/2 poprawne. |
| 553–634 | PASS | PASS | Droga na domkniętym kole, ciągłość pochodnej, Newton–Leibniz składowo; nierówność modułu z sum Riemanna i dolna granica 1/2. Rouché: ścisłość na brzegu, dokładnie jedno zero p, dysk promienia 1/8 zawarty w obrazie. |
| 636–764 | PASS | PASS | Maksimum m na zwartym kole promienia 1/2 dodatnie, punkt wewnętrzny, delta>0 i f'(a)≠0; r-|z|>delta, |f'|<2|f'(a)|; delta|f'(a)|>=|f'(0)|/4, normalizacja h, promień obrazu >=|f'(0)|/32. U_0 oraz W, odwrotność J; V otwarty, spójny i zawiera a; ograniczenia wzajemnie odwrotne. |
| 766–808 | PASS | PASS | Landau bez wymogu gałęzi odwrotnej, wynika z Blocha przez zawieranie; nie utożsamia optymalnych stałych. |
| 810–863 | PASS | PASS | Zbiory promieni niepuste, dodatnie, sup w [0,+∞]; równoważność istnienia obszaru i prawej odwrotności dla ustalonego dysku, J iniektywne, V obszar i odwrotność f|_V; środek egzystencjalny w definicji B_f. |
| 865–931 | PASS | PASS | Niepusta N, infima rozszerzone; B>=1/32, B_f⊆L_f, infima zachowują nierówność; identyczność I daje lambda(I)=1 przez punkty w+t eta, także przy w=0. |
| 933–1008 | PASS | PASS | Normalizacja przez f'(0)≠0, afiniczny A bijektywny, równość zbiorów promieni w obie strony, supremum przy dodatnim skalowaniu także +∞; rho<sup daje większy promień i ograniczenie biholomorfizmu do przeciwobrazu mniejszego dysku, osobno Landau. Nie twierdzimy osiągania supremów. |

## Zależności i kontrola statyczna
Odczytano tezy wszystkich 16 różnych celów kwalifikowanych, 22 wystąpienia. 10/10 blobów zgodnych z raportami repair-01/02:
- AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85
- AZ1-07 0d5943891f4f73a96bde6b81d0f84c0c32684ed4
- AZ1-08 364977f823fb630b0b4527625b960e003c1d8ba8
- AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c
- AZ1-11 d65646d3192f9a5a5396e7f7d8767c84af357ffe
- AZ1-17 aa153a8726c57a1bdf4af6525a0ca5960f13293b
- AZ1-25 8e0d4ffef53e6a087cfc66c2c046a9a17f108344
- AZ1-26 39f3eac7553a2c262bbd8e58e89503203e320c42
- AZ1-27 36f80c73dc9607692892084528bd825f78ac022e
- AM1-30 7e8832a7597bcdcaaddbc15163292db7c4708b11

Pełny odczyt dowodu kryteriów AZ1-07 potwierdza brak cyklu: implikacje 1–5 i od jednospójności udowodnione bez Riemanna, odwrotność zapowiedziana jako przyszły wynik. Odsyłacz AM1-30::ma1:thm:newton-leibniz ma identyczną składnię jak w aktywnym AZ1-27; aktualny ITER6 do uzgodnienia przed aktywacją. Statycznie 19/19 unikatowych etykiet, 11/11 odsyłaczy lokalnych, 22 wystąpienia kwalifikowane; środowiska zagnieżdżone poprawnie. 10 dowodów formalnych, brak środowisk przykładów. Argument z identycznością i przypadek C to części dowodów; nie są oddzielnymi przykładami. Kontrola E3/DG-01 i DK-01 formalnie pozostaje otwarta. Bez wykonawczego resolvera, pełnego przeszukania archiwów, CI/PDF i aktywacji; nie zmieniono ITER6. Następnie drugi odrębny czysty odczyt całego rozdziału i sceptyczny odbiór.
