# GLR-02 — lokalny odbiór techniczny po S3/R3

- Wejście: commit 4b03af1fae084448a97c4b79ebf236fde192588d, blob GLR-02 8929d832d2faaaada4c07be93761fcd6bc169010; źródło sprawdzone przez git hash-object.
- Próbny PDF GLR-01–02: trzy przebiegi pdfLaTeX z polskim babel, 7 stron A4. SHA-256 b971ec2af74f901f69ebb2bb38bbc60ae46c0c0fcdd921ea11ed3cac55728542. GLR-02 to strony 5–7. W finalnym logu nie znaleziono ostrzeżeń ani przepełnień. Obejrzano wszystkie trzy strony rozdziału: wzory bez ucięć, brak osieroconej końcówki na pustej stronie.
- Izolowany Reader: 7/7 wystąpień rozpoznanych (2 wewnętrzne, 5 zewnętrznych). Dwa odsyłacze wewnętrzne mają istniejące cele w PDF. Na niezmienionych GLR-03 i GLR-08 ponowne indeksowanie z aktualną dwójką nadal rozpoznaje odpowiednio 4/4 i 8/8 wystąpień.
- R3/S3 i lokalny odbiór zamykają odroczoną część pracy. Nie aktywowano skryptu w produkcji i nie wpisywano formalnego PASS do centralnego rejestru.
