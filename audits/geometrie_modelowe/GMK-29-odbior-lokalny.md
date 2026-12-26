# GMK-29 — odbiór lokalny i audyt części hiperbolicznej
Baza: 7998f96b65d022e617f68f6bf6600f6cc608ee65, draft/geometrie-modelowe.
Zakres: nowy rozdział 29, master 01–29, plan oraz delty 21–23, 25, 27. Inne rozdziały niezmienione.

## Audyty naprawcze, E3/DG-01, R3/S3
Dwa niezależne odczyty matematyki oraz hipotez, semantyki i samodzielności rozdziału 29; dwa odczyty uzupełnień po audycie pokrycia. Poprawki wszystkich zgłoszonych lokalnych luk:
- Trójkąty idealne i mieszane: jednoznaczność położenia idealnych wierzchołków, miara pola, granica rosnących wielokątów, zanikanie kątów przy wierzchołkach idealnych, rozróżnienie kątów zwykłych i idealnych. R3/S3 PASS.
- Wielokąty: triangulacja również niewypukłych figur, kąt wewnętrzny, wzór niedomiaru, czworokąty Saccheriego/Lamberta. R3/S3 PASS.
- Wielokąty foremne: środek, apotema, kąty, długości, monotoniczność i warunek (p−2)(q−2)>4; globalna realizacja regularnego parkietażu przez odbicia, konstrukcja abstrakcyjnej przestrzeni komórkowej z lokalnymi modelami, jednolity promień otoczeń, pokrycie i jednospójność. Jawnie doprecyzowano Hausdorffa, przeliczalność i lokalną skończoność. R3/S3 PASS.
- Parkietaż Fareya przez rekurencję mediant, wyznacznik i malejące odstępy. R3/S3 PASS.
- Uzupełnienia: okręgi, styczne z punktu, wspólne styczne i ich długości, potęga punktu i miejsce równej potęgi, Ptolemeusz, równoważne kryterium cykliczności uogólnionej, kąt oparty na średnicy, Pitot z dowodem odwrotności przez maksymalne koło (w tym przypadek przeciwnych gradientów) i pełne kryterium analityczne. Dwukrotny niezależny audyt potwierdził też tę odwrotność. R3/S3 PASS.
- Audyt pokrycia i spójności 21–29: uzupełniono definicje funkcji hiperbolicznych i ich odwrotności, terminologię, trójkąt równoramienny, wysokość i rzuty w trójkącie prostokątnym, hiperboliczne twierdzenie Stewarta oraz odcinek koła. Bez powtarzania rozdziałów, które już pokrywały dany temat. Domknięcie porównawcze w GMK-30.
- E3: 12000 zestawów dla wielokątów foremnych i czworokątów Saccheriego, 5×10 poziomów Fareya; 12000 zestawów dla wspólnych stycznych, potęgi punktu, Ptolemeusza i kryterium kątowego. PASS. Testy liczbowe nie zastępują dowodów.
- DG-01: 11 ilustracji w nowym rozdziale, z uwzględnieniem przypadków idealnych, krzywizny łuków, właściwych typów stycznych i modelu, prawidłowe oznaczenia oraz zakres skończonego fragmentu parkietażu.

## Suma kontrolna zmienionych źródeł (SHA256)
510ecb924dc3b505c434f3764aa7b01d5cf0940af41f88d60fe127f2d6c01940  21-trzy-modele-i-pomiar-hiperboliczny.tex
c2c768a8a8d0eac84aa143f9574119b7c6423f7c3064fe5e3209af0237ba47cf  22-proste-rownoleglosc-i-odbicia-hiperboliczne.tex
51c422789a658828b2d4e972268708c8c17b34019c1247f8d182979d56d20b49  23-okregi-horocykle-i-hipercykle.tex
1a2f39e862fa6cbc3764a9c1bbd1b094dc589e780dcbe1bfdb0487c4317b5817  25-trojkaty-i-trygonometria-hiperboliczna.tex
0ecd338cfdbd4d48ea6525342f99b89d28af5a3530083d375e0e72c0769d4ffb  27-srodkowe-wysokosci-i-wspolpekowosc-hiperboliczna.tex
944ef424370e4f009924af8f7e438184248d679085bd0f8a59c3c4ec2dcf70e8  29-trojkaty-idealne-wielokaty-i-parkietaze.tex
9781bbafb2aa78badb76d393351a4c1efe7c0e1979ccde7bf359c63f24b176db  podglad-01-29.tex
e6c04745223986c220b38e9638a4c3c69ee390bd0e1568d5bd198c609412add6  plan_geometrii_plaszczyzn_i_kleina.md

## Odbiór techniczny
Reader: 29 dokumentów, 1417 jednostek, 480 etykiet, 432/432 odsyłaczy źródłowych, brak ostrzeżeń, duplikatów i brakujących celów.
PDF: 282 strony, GMK-29 od s. 266, 637 prawidłowych linków wewnętrznych, brak widocznych komend LaTeX i niepożądanej terminologii, brak ostrzeżeń odsyłaczy i Overfull. Ogląd wszystkich nowych stron. Bez produkcyjnego CI i aktywacji na ITER6.
Następny: GMK-30 — te same pytania, trzy odpowiedzi (porównanie trzech geometrii).
