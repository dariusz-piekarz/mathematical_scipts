# AZ1-02 — druga stabilizacja punktowa kryterium Wirtingera

Wejście d13c83adc48ce7c1d99fe9c1312a637da2746d03, źródło 1f18f8213b47507ba248a7efe6deb56025efd2e1. Odrębny ponowny odczyt nowego bloku po zapisaniu pierwszej stabilizacji. Porównanie z terminologicznie poprawionym źródłem f2c245e01972b9add1219a0def85cb523f60731e potwierdza identyczność całego tekstu po usunięciu nowego bloku.

| Jednostka | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Wniosek az1:cor:wirtinger-holomorphic | PASS | PASS | Rozdzielono p ustalone i z kwantyfikowane na U. Wzór na pochodną jest warunkowy; nie utożsamia pochodnych Wirtingera z niezależnymi zmiennymi. Globalne założenie wystarcza w każdym punkcie, nie wymaga spójności U ani ciągłości Df. |
| Dowód | PASS | PASS | Przejście od twierdzenia o rozkładzie różniczki do kryterium nie wymaga dodatkowego lematu. Definicja O(U) daje dokładnie globalną równoważność; brak cyklu zależności. |
| Uwaga w tekście ciągłym | PASS | PASS | Odsyłacz do wcześniejszego kontrprzykładu, p=0, obie pochodne cząstkowe istnieją i są zerowe. Nie ma pochodnej zespolonej; uwaga dotyczy punktu, nie rozstrzyga twierdzeń o słabszych hipotezach na całym U. |

Statycznie 17 unikatowych etykiet, 8/8 lokalnych odsyłaczy i 8 kwalifikowanych wystąpień; test dostosowany. AZ1-03 odwołuje się trzykrotnie wyłącznie do niezmienionego az1:thm:complex-derivative-rules. Drugi czysty odczyt 3/3, źródło niezmienione. CI 48177736896 oba zadania completed/success; PDF pozostaje do oględzin. Sceptyczny odczyt osobno. Bez nowych formalnych statusów.
