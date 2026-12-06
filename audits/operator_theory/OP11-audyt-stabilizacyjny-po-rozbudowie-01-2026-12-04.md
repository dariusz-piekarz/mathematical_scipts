# OP11 — pierwsza czysta stabilizacja matematyczna, 04.12.2026

Blob ff793d0b3d53ea8c56258a70e54d5f4fd59e875b, niezmieniony od 9677cc09c16fe6554bc2ec640a061d9d5042246f.

Kontrola dowodów: w twierdzeniu Riesza–Schaudera odwracalność zwartego K w nieskończonym wymiarze przeczy niezwartości identyczności; dla lambda!=0 alternatywa Fredholma zapewnia skończony wymiar jądra i indeks zero. Minimalna zależność wektorów własnych oraz wybór wektorów w M_n przez lemat Riesza dają separację obrazów >epsilon/2. Izolacja i przeliczalność wynikają ze skończoności widma poza dyskiem o dodatnim promieniu. W dowodzie stabilizacji lambda^{-m} A^m jest identycznością minus operator zwarty; każdy obraz jest domknięty i kowymiar równy wymiarowi jądra. Brak stabilizacji jąder przeczyłby zwartości przez separację obrazów; równość kowymiarów wymusza stabilizację obrazów. Przecięcie N i R jest zerowe przez N_{2m0}=N_{m0}, równość wymiarów daje sumę całego X, a twierdzenie o odwzorowaniu otwartym ograniczoność rzutów i odwrotności ograniczenia A do R. W lokalnym rozwinięciu rezolwenty znaki odpowiadają konwencji (zI-K)^{-1}; skończony szereg na N jest obustronną odwrotnością, część na R holomorficzna z szeregu Neumanna (także przypadek R=0). Minimalność m0 zapewnia niezerowość najwyższego współczynnika przez propagację równości jąder. Widmo istotne {0} wynika z niezmienniczości przy zaburzeniu zwartym.

Przykłady: diagonalny — oszacowanie ogona, jądra potęg, gęstość obrazu przez c00 i brak przeciwobrazu ciągu 1/n poprawne. K=2P+Q — Q²=0 i PQ=QP=Q, oba iloczyny jawnej rezolwenty dają I; A=-Q+2(I-P), A^m=2^m(I-P) dla m>=2; jądro A ma wymiar jeden, jądra A^m wymiar dwa, obraz R, biegun rzędu dwa. Volterra — indukcja na trójkącie przez Fubiniego, dokładne normy potęg, zbieżny obustronny szereg rezolwenty, iniektywność przez różniczkowanie i niegęsty obraz z ewaluacji w 0. Nie stwierdzono nowych usterek matematycznych.

Cross-check AF30 i 22 odsyłaczy oraz 9 etykiet z raportu rozbudowy zachowują ważność na identycznym blobie. Zależność od CA pozostaje otwarta zgodnie z planem.

CI źródłowej rewizji:
- Mathematical analysis I validation 47299639658: completed/skipped
- Mathematical analysis II validation 47299639683: completed/skipped
- Polish mathematical terminology 47299625772: completed/success
- Operator theory - migrated AF30 audit 47299625707: in_progress/brak wyniku
- Operator theory book 47299625742: in_progress/brak wyniku
- Mathematical notation and terminology gate 47299625746: completed/failure
- Mathematical library application checks 47299625737: completed/cancelled

Diagnostyka bramki standardów, job 144927616121: self-tests PASS, 2 unresolved findings / 129 candidates. Oba zgłoszenia dotyczą embedding-context w HA18 (wiersze 109 i 1463), nie OP11. Nie modyfikowano HA ani reguł CI; wymagają odrębnej kontroli kontekstu. Licznik matematyczny 1/2, odbiór techniczny i wizualny PDF pozostają otwarte. Nie wykonano lokalnej kompilacji.
