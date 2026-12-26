# AZ1-26 — druga stabilizacja 3/3 i domknięcie rundy

11.12.2026. Wejście 9b9e10fd185c4007fdd82343082c8283a1d46d33, blob 39f3eac7553a2c262bbd8e58e89503203e320c42. Odrębny drugi odczyt wierszy 1008–1213: 206 wierszy, 10 grup, dwa dowody. Cały blob identyczny z wersją odebraną w pierwszej rundzie. Bez zmian TeX. Sprawdzono niezależnie hipotezy, znaki, przypadki degeneracji, stosowalność twierdzeń i wszystkie przejścia w oszacowaniach.

| Wiersze | Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|---|
| 1008–1021 | Kontekst dysku | PASS | PASS | R rzeczywiste dodatnie; niepusty, ograniczony obszar; domknięcie i brzeg. |
| 1022–1044 | Teza | PASS | PASS | M_R skończone, nie musi być dodatnie; r w [0,R), oba współczynniki poprawne, brak wymogu przedłużenia f na brzeg. |
| 1045–1063 | Maksima, A i g | PASS | PASS | Zwartość dysku wewnętrznego również dla r=0; A nieujemne przez wartość w a, Re g<=A. |
| 1064–1079 | A=0 | PASS | PASS | Gdy g niestała, obraz otwarty zawiera dysk wokół zera, sprzeczność z Re g<=0; stała musi być zerowa. |
| 1080–1111 | A>0 i h | PASS | PASS | 2A-g nie znika; rozwinięcie kwadratów daje 4A(A-Re g)>=0; |h|<=1, a h(a)=0 wyklucza osiągnięcie 1 wewnątrz. |
| 1112–1129 | Normalizacja | PASS | PASS | H(zeta)=h(a+R zeta) jest holomorficznym samoodwzorowaniem D ustalającym zero; Schwarz daje |h(z)|<=|z-a|/R. |
| 1130–1150 | Oszacowanie g | PASS | PASS | Rozwiązanie równania względem g, 1+h nie znika, dolne ograniczenie modułu mianownika, monotoniczność t/(1-t), r=0. |
| 1151–1169 | Oszacowanie f | PASS | PASS | Oba przypadki A, nierówność trójkąta i -Re f(a)<=|f(a)|, współczynnik nieujemny, poprawne przekształcenie 1+2r/(R-r)=(R+r)/(R-r). |
| 1170–1183 | Wniosek brzegowy | PASS | PASS | Ciągłość na domknięciu, holomorficzność wewnątrz, r<R, poprawny zakres maksimum na okręgu. |
| 1184–1213 | Dowód wniosku | PASS | PASS | B skończone i rzeczywiste; E=exp(f) spełnia hipotezy zasady maksimum na brzegu; |E|=exp(Re f); monotoniczność rzeczywistej exp; M_R<=B oraz M_R>=Re f(a)>-∞; zastosowanie twierdzenia z nieujemnym współczynnikiem. |

## Zależności i domknięcie

Bezpośrednie zależności sekcji 5: AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0, AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2, AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c; 3/3 zgodne blobami, 6/6 kwalifikowanych wystąpień (5 celów) oraz 2/2 lokalnych rozpoznano. Wszystkie 10 bezpośrednich zależności rozdziału na gałęzi AZ I zgodne z pierwszą rundą; standardy i cztery rejestry również niezmienione. Zachowano wcześniejsze odczyty sekcji 1–4.

Druga stabilizacja kompletna: 41/41 grup, 13/13 dowodów, 5/5 sekcji, 1213/1213 wierszy, R3/S3 osobno PASS, 0 nowych defektów w drugiej rundzie. Pełne rundy 2/2 na aktualnym blobie. 21 etykiet, 14 lokalnych i 43 kwalifikowane wystąpienia (26 celów) rozpoznane narastająco; nie jest to produkcyjny resolver. Bez nowych przykładów, aktywacji, formalnych awansów rejestrów, CI/PDF i zmian ITER6. Sceptyczny odbiór jeszcze otwarty. Pełne archiwa, centralne rejestry i produkcyjny resolver pozostają otwarte. Następnie sceptyczny odbiór — sekcje 1–3, pięć dowodów, niezależna próba obalenia tez i sprawdzenie hipotez oraz przypadków równości, potem sekcje 4–5.
