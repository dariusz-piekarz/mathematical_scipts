# MMT-21 — audyt kontrolny źródeł

Stan po korektach: b0598e7e7ac5eb71efc3dbe624322bd9fe8b0313.
Blob MMT-21: 21406181215908835e31d9621b42be4f36fb21d2.
Blob MMT-18: 8d11081b5c871147c4ecc6f769a8ffabb2a44615.

## Kontrola matematyczna
- Sprawdzono lemat o rozszerzaniu kodu beta: wspólne ograniczenie a+c, istnienie dodatniej wspólnej wielokrotności, parami względnie pierwsze moduły, indukcyjny niezmiennik CRT i odczyt reszt. Nie używa się uprzedniej totalności silni ani kodów list.
- Sprawdzono bazę i krok reprezentacji funkcji p.r., zgodność dwóch ciągów przez indukcję oraz równania rekursji.
- Ujednolicono język opisu weryfikatora z MMT-18: nie wybieramy ponownie programu w MMT-21. Dopisano zachowanie poprawności kodowania niepustej listy oraz lokalnych testów modus ponens i generalizacji po przesunięciu indeksów.
- Uzupełniono szczegółowość kompilatorów atomowych: konstruktor dowodu dodawania i mnożenia, nierówności numerałów przez injektywność następnika, porządek przez świadka, irrefleksyjność i asymetrię. Sprawdzono przejście od dowodów porównań wartości do atomów przez kongruencję.
- Sprawdzono indukcję po ustalonej formule ograniczonej, dwa kompilatory, wybór gałęzi za pomocą charakterystyki i niezmiennik ograniczonego przeszukiwania. Doprecyzowano bazę pustej alternatywy z dowodem negacji 0=S(0), podstawianie bez przechwytywania i kolejność wprowadzania kwantyfikatorów egzystencjalnych w formalnej Sigma_1-zupełności.
- D2 wynika z totalności i poprawności konstruktora modus ponens; D3 z formalnej Sigma_1-zupełności dla zdania Bew_T o ustalonym kodzie. Sprawdzono zgodność z definicjami D1–D3 w MMT-20 i użyciem w MMT-22.
- Po korektach nie stwierdzono dalszych usterek w przeglądzie źródeł. Argumenty o wewnętrznych operacjach nadal mają postać metamatematycznego dowodu konstrukcyjnego, nie pełnego listingu formalnych wyprowadzeń PA.

## Integralność
MMT-21: 8 etykiet, 24 wystąpienia odsyłaczy; MMT-18: 13 etykiet, 31 wystąpień odsyłaczy. Wszystkie cele istnieją i są jednoznaczne w 16 rozdziałach MMT. Brak duplikatów etykiet w MMT, błędów zagnieżdżenia środowisk w obu sprawdzonych plikach i nowych ćwiczeń.

Wynik: audyt kontrolny źródeł MMT-21 oraz ponowna kontrola zmiany prezentacji w MMT-18 zakończone. Nie wykonano kompilacji PDF, CI ani weryfikacji Lean. Następny etap: MMT-22.
