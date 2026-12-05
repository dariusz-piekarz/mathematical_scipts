# AM1 — integracja, etap 1 (05.12.2026)

Podstawa 60c013b944b7471bdfc018daf0572733374868ef; projekt szeregów 2c4c23711480a30ca6ec8c8eaf83bdcd06bb7743, aproksymacji e072bef375296b2a8b2b7f8e2ed9ec65f3662bb5; odbiór 2+1: audits/mathematical_analysis_i/2026-12-05-AM1-szeregi-aproksymacja-stabilizacja.md.

- AM1-18: 61b585fe2af4a3753679e4d8f7e4445cf19a7034 → d7729f36ef223841b960698843b81bd1262d8693
- AM1-22: 2a5919bcd4239d01d5cfbbe4420aa5283688aba5 → e9a72dcd38f3bbfc8cbead917d136d2fdcf82277
- AM1-30: f19a65822a1afaf68b2cb40dfa955afd4cb06c30 → 4d45e4b3626276896b1ff750475574ce7a362344
- AM1-33: e38a9145ec2f903dbd3f8ac3de9a71d8980b2a2e → 34cf004e79f95367e2dede975ae88e464025457a

- AM1-18: dodano odebrany blok aproksymacji przed dalszymi zastosowaniami oraz odsyłacze tematyczne do późniejszych twierdzeń, bez zmiany dowodów.
- AM1-22: dodano blok różniczkowania na końcu rozdziału, po Lagrange'u.
- AM1-30: dodano blok całkowania po wzorze Newtona–Leibniza, przed reprezentacjami całkowymi logarytmu i arcusa tangensa.
- AM1-33: w tej samej transakcji usunięto dwie przeniesione deklaracje i zastąpiono ich treść odsyłaczami do AM1-30. Wniosek parametryczny zachowany. Etykiety zachowane; aliasy historyczne AM1-32 i AM1-33 oraz alias RTPC przekierowane bez łańcuchów.
- AM2-12 zachowano do czasu odbioru docelowej kopii w AM1, zgodnie z regułą niewycofywania przed odbiorem. Jest to stan przejściowy: sześć wspólnych etykiet w różnych tomach; rozwiązywanie wewnątrz tomu pozostaje jednoznaczne, odwołania z innych skryptów wymagają kontroli. AM2-10 zachowuje lokalną deklarację, a jego historyczny kwalifikowany odsyłacz obsługuje alias do AM1-30.
- Dostosowano test wcześniejszej renumeracji do jawnego rejestru nowych i przeniesionych etykiet (bez fałszywych historycznych aliasów). Test rysunku wskazuje nowego właściciela.
- W czterech zmienionych źródłach: zachowano wszystkie 92 poprzednie etykiety, dodano 19, brak duplikatów wewnątrz tej czwórki, struktura środowisk zagnieżdżona poprawnie; wstawione bloki są identyczne z odebranymi projektami. Nie wykonano pełnych testów lokalnych, pełnego przeszukania archiwów, CI ani PDF. Formalne statusy otwarte; dowody wcześniejszego odbioru zachowane.
- Rejestr migracji: catalog/am1_series_calculus_approximation_integration.json. Następnie odbiór AM1 i dopiero wycofanie źródła AM2-12 po aktualizacji zależności, następnie AM1-35 i AM2-10/12 oraz końcowa kontrola.
