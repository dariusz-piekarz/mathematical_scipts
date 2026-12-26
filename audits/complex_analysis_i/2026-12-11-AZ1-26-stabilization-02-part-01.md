# AZ1-26 — druga stabilizacja, partia 1/3

11.12.2026. Wejście a1987d75865fe083ed6189fa41e6a7a2dc9bebcd, blob 39f3eac7553a2c262bbd8e58e89503203e320c42. Odrębny odczyt wierszy 1–479, 21 grup, 5 dowodów. Zakres identyczny znak w znak z pierwszym czystym odczytem. Bez zmian TeX. Sprawdzono niezależnie hipotezy, przypadki degeneracji, kolejność implikacji i złożeń oraz punkty ewaluacji pochodnych.

| Wiersze | Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|---|
| 1–17 | Cel | PASS | PASS | Nie zakłada twierdzenia Riemanna; odsyłacze do wcześniejszych właścicieli. |
| 18–32 | Kontekst | PASS | PASS | D(0,1), topologia, okrąg jednostkowy jako grupa, sprzężenie i moduł. |
| 34–51 | Lemat Schwarza | PASS | PASS | f(0)=0, niezerowy punkt równości, równoważność trzech warunków. |
| 52–85 | Iloraz h | PASS | PASS | W zerze c1=f'(0); przesunięcie szeregu zachowuje zbieżność bezwzględną; iloraz poza zerem poprawny. |
| 87–105 | Maksimum i granica | PASS | PASS | Dla każdego ustalonego z można wybrać r>|z|; domknięcie mieści się w dziedzinie; granica nie wymaga ciągłości na okręgu jednostkowym. |
| 107–120 | Równość | PASS | PASS | Oba warunki prowadzą do maksimum h wewnątrz dysku, odwrotność przez obrót. |
| 122–141 | Wyższe krotności | PASS | PASS | m=1 i f=0 dopuszczalne; warunki zanikania pochodnych nie wymagają dokładnej krotności. |
| 142–174 | Iloraz h_m | PASS | PASS | Współczynnik c_m, przesunięcie n−m, holomorficzność w zerze i poza nim. |
| 176–204 | Oszacowanie i równość | PASS | PASS | r^{-m}→1, m! poprawne; przypadki z=0 i z≠0; odwrotność dla eta z^m. |
| 206–239 | Grupa Aut(D) | PASS | PASS | Składanie jest działaniem, neutralny i odwrotność obrotu; typy zgodne. |
| 240–254 | Möbius | PASS | PASS | Mianownik nie znika, varphi_a(a)=0 i varphi_{−a}(0)=a, znak zgodny z AZ1-04. |
| 256–272 | Klasyfikacja | PASS | PASS | Parametry a i eta istnieją dokładnie dla automorfizmu; jednoznaczność i wzór na eta poprawne. |
| 273–279 | Dostateczność | PASS | PASS | Złożenie dwóch automorfizmów. |
| 281–320 | Konieczność | PASS | PASS | F=f∘varphi_{−a}; F^{-1} ustala zero; pochodne w zerze mają iloczyn 1; odwrócenie po prawej; varphi_a'(a)=1/(1−|a|²). |
| 322–350 | Stabilizator | PASS | PASS | Podgrupa domknięta na składanie i odwrotność; homomorfizm, jądro trywialne (wartość w 1/2), surjektywność na wskazaną podgrupę. |
| 352–363 | Kontekst Schwarz–Pick | PASS | PASS | Oba mianowniki niezerowe, nawet dla punktów równych. |
| 365–388 | Teza Schwarz–Pick | PASS | PASS | Nierówności dla dowolnych punktów, równość wymaga różnych punktów lub równości pochodnej. |
| 389–412 | Normalizacja | PASS | PASS | F_w ustala zero; zeta=varphi_w(z) należy do dysku i odwraca prawy czynnik. |
| 414–430 | Nierówność różniczkowa | PASS | PASS | Pochodna varphi_{−w}'(0)=1−|w|², pochodna varphi_{f(w)}'(f(w))=1/(1−|f(w)|²); oba czynniki dodatnie. |
| 432–463 | Równoważności | PASS | PASS | z≠w daje zeta≠0; z F_w=R_eta wynika f=varphi_{−f(w)}∘R_eta∘varphi_w; odwrotność przez stabilizator. |
| 465–479 | Przypadki graniczne w tekście | PASS | PASS | z=w zawsze daje równość dwupunktową; funkcja stała daje ostrość obu nierówności poza przekątną (różniczkowa w każdym punkcie). Drugi czysty odczyt jednostki E3 1+1; bez dodawania przykładów i powtarzania odebranych rachunków. |

## Zależności i zakres

6/6 blobów zgodnych z pierwszą stabilizacją: AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85, AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0, AZ1-04 059e3ade09bfe6f1c89a98e166491d271a61fd65, AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559, AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c, AZ1-25 8e0d4ffef53e6a087cfc66c2c046a9a17f108344. 6/6 lokalnych i 22/22 kwalifikowanych wystąpień (11 celów) rozpoznano na odczytanych źródłach. 10 etykiet w zakresie. Standardy i cztery rejestry zgodne blobami z poprzednim etapem.

R3/S3 osobno PASS, 0 nowych defektów. Druga stabilizacja: 21/41 grup, 5/13 dowodów, 479/1213 wierszy, 1/3 partii. Pełne rundy nadal 1/2. Bez zmian TeX, nowych przykładów, aktywacji, awansów formalnych, CI/PDF i ITER6. Pełne archiwa, centralne rejestry i produkcyjny resolver otwarte. Następnie druga stabilizacja 2/3 — sekcja 4, sześć dowodów, 10 grup, geometria hiperboliczna i zależności DG-11/13/14.
