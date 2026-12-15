# RTPC-29 — audyt naprawczy, partia 3 (15.12.2026)

Podstawa ITER6 6ca6e8e4b2b006901981d2cc303181a35b88df1f, blob 0f12b4f46eb1b25495e536f57f6f878c2d886222; nowy blob 9a1b9fc470290c26f1a53bba02f01607712654c8. Zakres: wyłącznie sekcja 4; sekcje 1–3 niezmienione znakowo.

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| rtpc:thm:bilinear-stieltjes | PASS po naprawie | PASS po naprawie | Rozdzielenie wahania V(t) od V(b), norma parowania i definicje RS/KS przed użyciem, jawne typy i jednoznaczne ciągłe liniowe przedłużenie, przybliżenia, oszacowanie błędu i przypadek jednopunktowy. Druga część nie wymaga ciągłości f. |
| rtpc:cor:bilinear-stieltjes-parts | PASS po naprawie | PASS po naprawie | Jawne odwrócone parowanie F×E→Z, istnienie obu całek, teleskopowanie z lewymi i prawymi znacznikami, przypadek jednopunktowy. |
| Uwaga o RNP | PASS po naprawie | PASS po naprawie | Rozróżnienie uniwersalnej gwarancji reprezentacji od istnienia gęstości konkretnej miary; RNP nie jest założeniem konstrukcji całki; odsyłacz do półwariacji. |
| rtpc:cor:vector-stieltjes-density | PASS po naprawie | PASS po naprawie | Borelowska miara bazowa i jej uzupełnienie, wybór borelowskiego przedstawiciela w, zgodność uzupełnień na D={norma w>0}, przedstawiciel f i niezależność klasy produktu, ważona całkowalność, operator liniowy pod całką, granica w L1. |

Zależności: RTPC-22 0fd7a8e40ecd2149f495e405b1580a33b9b29aff (Bochner i operator ograniczony), RTPC-27 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77 (wariacja miary generowanej przez gęstość, półwariacja), RTPC-28 3d30a3f4e98962fb85c78245c078327b4952cc22 (RNP i borelowski przedstawiciel). Użyto wcześniej rozliczonych lokalnych jednostek i twierdzenia skalarnego RTPC-11. Nie powtarzano sekcji 1–3.

Kontrola statyczna: niezmienione 11 etykiet, sekwencja środowisk, zbilansowane klamry. Bez CI/PDF. Kumulatywny odbiór naprawczy: R3 i S3 osobno 13/13 jednostek, 9/9 dowodów, 4/4 sekcji. Nie stwierdzono formalnych środowisk przykładów; E3 wymaga jeszcze ustalenia rachunków i konstrukcji pełniących ich funkcję, nie jest automatycznie PASS. Nie zaliczono audytu naprawczego do dwóch czystych odczytów.

**RTPC-29 — Następnie:** pierwsza czysta stabilizacja sekcji 1–2 (pięć jednostek, dwa dowody); w tej rundzie rozliczyć także rzeczywiste przykłady i rachunki pełniące ich funkcję. Bez ponawiania naprawionych jednostek jako odrębnego audytu R3/S3.
