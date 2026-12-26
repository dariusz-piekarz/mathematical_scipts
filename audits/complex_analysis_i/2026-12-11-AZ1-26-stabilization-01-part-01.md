# AZ1-26 — pierwsza stabilizacja, partia 1/3

11.12.2026. Wejście 4188bfcef7e445aeb5bcf4866ae830365fa438a9, blob f9832ecccabbd729c6cd0f473efa73ba0836d395. Odrębny odczyt wierszy 1–479, sekcje 1–3, po zamknięciu napraw. Zakres identyczny znak w znak z wersją po naprawie 1/3. Bez zmian TeX. 21 grup, 5 dowodów; R3 i S3 oddzielnie PASS w każdej grupie.

| Wiersze | Jednostka | R3 | S3 | Uzasadnienie odczytu DG-01 |
|---|---|---|---|---|
| 1–17 | cel | PASS | PASS | zakres i właściciele, nie zakłada twierdzenia Riemanna |
| 18–32 | kontekst | PASS | PASS | wspólny zakres notacji, dysk, okrąg jako grupa, moduł i sprzężenie |
| 34–51 | teza Schwarza | PASS | PASS | holomorficzność, f(0)=0, równoważności z punktem niezerowym |
| 52–85 | iloraz h i Taylor | PASS | PASS | wartość w zerze, promień wewnętrzny, bezwzględna zbieżność przesuniętego szeregu, reguła ilorazu |
| 87–105 | maksimum na mniejszych dyskach | PASS | PASS | ciągłość na domknięciu wewnątrz dziedziny, r→1 bez wartości brzegowych, rozróżnienie z=0 |
| 107–120 | równość | PASS | PASS | maksimum wewnętrzne, stała unimodularna, obie implikacje odwrotne |
| 122–141 | wyższe krotności | PASS | PASS | m całkowite dodatnie, zakres j, m! i wszystkie warunki równości |
| 142–174 | iloraz h_m | PASS | PASS | Taylor, przesunięcie indeksu i współczynnik c_m, przypadek f=0, holomorficzność |
| 176–204 | maksimum i równość wyższa | PASS | PASS | r^{-m}, granica przy r→1, m!, oba przypadki równości i odwrotność |
| 206–239 | Aut(D), grupa i obroty | PASS | PASS | składanie, neutralny, odwrotność obrotu, istniejąca teoria AZ1-25 |
| 240–254 | varphi_a | PASS | PASS | niezerowy mianownik, znak i odwrotność z AZ1-04 |
| 256–272 | klasyfikacja i parametry | PASS | PASS | równoważność, parametry tylko dla automorfizmu |
| 273–279 | dostateczność | PASS | PASS | zamkniętość grupy i uprzednio ustalone automorfizmy |
| 281–320 | konieczność i jednoznaczność | PASS | PASS | preobraz 0, F i odwrotność ustalają 0, iloczyn pochodnych, przypadek równości, właściwa kolejność składania, współczynnik 1-|a|² |
| 322–350 | stabilizator | PASS | PASS | podgrupa, homomorfizm, różnowartościowość przez wartość w 1/2, surjektywność na podgrupę |
| 352–363 | kontekst Schwarz–Pick | PASS | PASS | zakres parametrów oraz oba mianowniki |
| 365–388 | teza Schwarz–Pick | PASS | PASS | obie nierówności i wszystkie równoważności, wymóg różnych punktów |
| 389–412 | normalizacja i dwupunktowość | PASS | PASS | F_w(0)=0, oba skrajne automorfizmy, podstawienie varphi_w(z) |
| 414–430 | pochodna F_w | PASS | PASS | punkty ewaluacji i dodatnie czynniki, poprawny iloraz |
| 432–463 | równość i odwrotność | PASS | PASS | właściwy wybór w, zeta!=0, odwrócenie skrajnych czynników, stabilizator |
| 465–479 | przypadki graniczne w tekście | PASS | PASS | f stała, z=w i z!=w, jawne typy i uzasadnienia; pierwszy czysty odczyt E3 1+1, wykorzystano rachunkowy dowód z naprawy bez ponownego przeliczania |

## Zależności i statyka

Sześć blobów zgodnych z raportem naprawczym:
- AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85
- AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0
- AZ1-04 059e3ade09bfe6f1c89a98e166491d271a61fd65
- AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559
- AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c
- AZ1-25 8e0d4ffef53e6a087cfc66c2c046a9a17f108344

6/6 lokalnych i 22/22 kwalifikowanych wystąpień (11 celów) rozpoznanych na odczytanych źródłach. 10 etykiet w zakresie. Standardy i cztery rejestry zgodne blobami z poprzednim etapem. Nie uruchamiano produkcyjnego resolvera. Narastająco 21/21 grup w tej partii, 5/13 dowodów, 479/1213 wierszy, pierwsza stabilizacja 1/3 partii; pełne rundy 0/2. Bez aktywacji, nowych przykładów, zmian TeX, formalnych awansów, CI/PDF i ITER6. Pełne archiwa, centralne rejestry i resolver pozostają otwarte. Następnie pierwsza stabilizacja 2/3 — sekcja 4, sześć dowodów i styki DG-11/13/14.
