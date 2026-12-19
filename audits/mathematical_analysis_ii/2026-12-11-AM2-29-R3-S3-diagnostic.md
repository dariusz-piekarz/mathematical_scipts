# AM2-29 — diagnostyka R3/S3 (11.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Pierwsza część partii 8/10. Odczyt tekstu matematycznego AM2-29 (1–761) na blobie 35a935eaccc2ea3a39bd3d79272dbccfbaff94ea; zgodność źródła i planu przed zapisem na 5bd998e1a8f3c8302cdbc19ac4e89420088866ff. P=PASS dla osi w zakresie odczytanej jednostki tekstowej, D=defekt, jedno zgłoszenie na wiersz z D. Zakresy obejmują sformułowania, dowody, tekst ciągły i podpisy; dane TikZ i listingi wyłączone z odczytu semantycznego, nie uruchamiano. Nie jest to formalne DK-01 PASS ani ponowne DG-01/E3.

Rejestry global_detail_audit.json i example_detail_audit.json wskazują reviewed_blob 35a935eaccc2ea3a39bd3d79272dbccfbaff94ea (odczytane na 0bd85231c9703a55e78f1bd2a0c02faa255ad09b). Raport AM2-29-32-uzgodnienie-jednostek-i-zaleznosci-2026-12-04.md dokumentuje 4 dowody i 3 przykłady odebrane merytorycznie na tym blobie. Formalne DG-01 in_progress i E0 pozostają bez zmian. Po naprawach lokalna rewalidacja, bez powtarzania odebranych rachunków i stabilizacji. Zastosowano AGENTS.md i DK-01; nie deklaruje się ponownego pełnego audytu wszystkich dokumentów normatywnych i zależności.

R3: definicja skończonej całkowalności funkcji nieujemnej rozszerzonej wymaga jawnego uzupełnienia w 247–269 ze względu na majorantę w DCT (431–452). Nie zmieniać zakresu twierdzenia ani redukować do funkcji wszędzie skończonej; skończona całka pozwala na +∞ na zbiorze zerowym. Zapisano jedno zgłoszenie R3+S3 przy definicji, a powiązane doprecyzowanie hipotezy DCT jako S3. Odsyłacz AM1-35::ma1:ch:lebesgue-integral ma aktualnego właściciela AM1-36 (blob d05864848c4d212b856af5bd25075f0fb123787e, etykieta obecna). Uzgodnić resolver/aliasy podczas napraw, bez twierdzenia o awarii resolvera (nie uruchamiano). Pozostałe odsyłacze nie były ponownie uzgadniane z aktualnymi blobami właścicieli.

| Wiersze | R3 | S3 | Uzasadnienie / naprawa |
|---|---|---|---|
| 1–23 | P | D | n∈N_+, λ_n jako zupełna miara Lebesgue’a, funkcje skalarne rzeczywiste/nieujemne rozszerzone; odsyłacz ma1:ch:lebesgue-integral należy obecnie do AM1-36, nie historycznego AM1-35. |
| 24–52 | P | D | A∈L(R^n), f:A→[0,∞) mierzalna względem śladu σ-ciała, h∈(0,∞), j∈N_0, A_j⊂A; konwencja 0·∞=0 w tym rachunku, λ_n i rozłączne przedziały. |
| 53–74 | P | D | m∈N_+, f:A→[0,∞], s_m:A→[0,∞), podłoga ⌊·⌋:R→Z, skończony zbiór wartości; kwantyfikacja dla x∈A i granica m→∞, także f(x)=∞. |
| 76–101 | P | D | Funkcja charakterystyczna χ_{Q_wym∩[0,1]}:[0,1]→{0,1}, miara λ_1, t∈[0,∞), {f>t}={x∈A:f(x)>t}; rozróżnić podział wartości i warstwy. |
| 102–118 | P | D | Q=[0,1]^2, f:Q→R, m∈N_+, N=2^m, j=0,…,N−1, A_j⊂Q mierzalne, c_j∈R, s_m:Q→R; granica po m i dołączenie punktu (1,1) do A_{N−1}. |
| 119–214 | P | D | Podpis: jawnie Q, f i funkcja prosta dla N=4, podstawy A_j i bryły w R³. Dane TikZ 120–143 oraz listing 148–213 nieoceniane wykonawczo; bez renderowania. |
| 215–229 | P | D | n∈N_+, L(R^n) jako σ-ciało Lebesgue’a, λ_n:L(R^n)→[0,∞], a_j,b_j∈R, a_j≤b_j, j=1,…,n; dopuszczalne zerowe boki. |
| 230–246 | P | D | A mierzalny, f względem σ-ciała śladowego; m∈N_+, A_j∈L(R^n), A_j⊂A parami rozłączne, c_j∈(0,∞), nierówność punktowo na A, χ_{A_j}:A→{0,1}; supremum w [0,∞], funkcja zerowa oddzielnie. |
| 247–269 | D | D | Definicja całkowalności dotyczy funkcji rzeczywistych, a dalej majoranta g:A→[0,∞] może być rozszerzona. Jawnie zdefiniować całkowalność nieujemnej funkcji rozszerzonej jako skończoność jej całki (bez utożsamiania jej z funkcją wszędzie skończoną); f:A→R, f^±:A→[0,∞), B⊂A mierzalny, χ_B na A. Zachować zakaz ∞−∞. |
| 270–285 | P | D | A∈L(R^n), f:A→R lub [0,∞], f̃:R^n→ta sama przeciwdziedzina, x∈R^n; mierzalność na A względem śladu, całki po A i R^n; jawnie wariant nieujemny/całkowalny. |
| 286–306 | P | D | B borelowski w przeciwdziedzinie f, f^{-1}(B)⊂A, f̃^{-1}(B)⊂R^n, nieujemne funkcje proste na obu dziedzinach i ich przedłużenia; f^± oraz \|f\|, zachowanie całkowalności. |
| 308–337 | P | D | n∈N_+, A⊂R^n Jordan (także ∅), f:A→R ograniczona, ciągłość względna, Q domknięty niedegenerowany i closure A⊂int Q, f̃:Q→R; jawnie mierzalność ograniczenia f̃ na A przed zastosowaniem twierdzenia o zerowym przedłużeniu. |
| 339–371 | P | D | f:(0,1]→R, I_A(f) dla ograniczonej funkcji na ograniczonym zbiorze Jordana; Q=[0,1]^n, χ_{Q_wym^n∩Q}:Q→{0,1}, podprostokąty niedegenerowane, gęstość względna. |
| 372–380 | P | P | Jawny kontekst A mierzalnego w R^n, bez ograniczoności i warunku skończonej miary, λ_n ograniczona do A. |
| 381–405 | P | D | f,g:A→R całkowalne, α,β∈R, nierówność f≤g λ_n-p.w. na A; przestrzeń funkcji rzeczywistych i reguły punktowe, g−f z nieujemnością p.w. |
| 406–419 | P | D | Ciąg (f_j)_{j∈N_+} mierzalnych funkcji na A, f:A→[0,∞], supremum po j∈N_+, monotoniczność dla każdego j i x. |
| 420–430 | P | D | f_j:A→[0,∞], j∈N_+, liminf punktowo na A, mierzalność funkcji granicznej i nierówność w rozszerzonej półprostej. |
| 431–452 | P | D | f_j,f:A→R, j∈N_+, g:A→[0,∞], jawnie ∫_A g dλ_n<∞ (spójnie z naprawą 247–269); wspólny zbiór wyjątkowy N⊂A, λ_n(N)=0, norma L¹ i zbieżność po j. |
| 454–468 | P | D | A_j,A∈L(R^n), j∈N_+, χ_{A_j},χ_A:R^n→{0,1}; f:R^n→R w pierwszym wariancie, f:R^n→[0,∞] w drugim; kwantyfikacja i równość w [0,∞] w drugim wariancie. |
| 469–485 | P | D | f\|_{A_j} na A_j, przedłużenia na R^n, reguła 0·∞=0 w produktach charakterystycznych, majoranta \|f\| na R^n, wszystkie j; nie utożsamiać monotoniczności zbiorów z samą zbieżnością p.w. |
| 487–514 | P | D | f:A→R całkowalna, ε,δ>0, B⊂A mierzalny, m∈N_+, {\|f\|>m}⊂A, funkcje odcięte na A; wybór m zależny od ε i granica m→∞. |
| 517–534 | P | D | F⊂R, λ_1(F)=1/2, n∈N_+, A⊂R^n, rzut π_1:R^n→R, wnętrze/brzeg w R^n, jawny przypadek n=1. |
| 535–560 | P | D | F_j⊂[0,1], j∈N_0, k=1,…,j, A_j⊂[0,1]^n, χ_{A_j},χ_A na wspólnej dziedzinie (np. [0,1]^n lub R^n), majoranta χ_{[0,1]^n}; granica j→∞, n=1 jawnie przy definicji A_j. |
| 562–580 | P | D | n∈N_+, j∈N_+, f_j:Q→[0,∞), x=(x_i)_{i=1}^n∈Q, 0∈R^n, majoranta na Q i λ_n-p.w.; przy x=0 brak skończonej granicy, lecz punkt zerowy. |
| 581–591 | P | D | h_j:R^n→{0,1}, j∈N_+, nośniki w R^n, przypadek n=1 bez iloczynu, całki po R^n; stała 1 na R^n. |
| 592–601 | P | D | A⊂R^n mierzalny, f:A→[0,∞], t∈[0,∞), zbiory poziomowe i nadpoziomowe jako podzbiory A, H^k i zakres k w odpowiednim wymiarze. |
| 602–618 | P | D | Jawnie A∈L(R^n) w sekcji 6 (warunek ustalono dla wcześniejszej sekcji 4), mierzalność f względem śladu; funkcja rozkładu [0,∞)→[0,∞], borelowskość i miara λ_1 na parametrze t. |
| 619–637 | P | D | n∈N_+, Q=[0,1]^n, x=(x_i), f:Q→[0,1], t∈[0,∞); jawny pusty przekrój dla t≥1; funkcja (1−t)^n na [0,1], zgodność całek na przedziale. |
| 638–658 | P | D | n=2, f:[0,1]^2→[0,1], B⊂R³; przekrój B_t={(x,y):(x,y,t)∈B}⊂R², t∈[0,1], przypadek t=1 singleton; odróżnić przekrój od nadpoziomu i miary λ_2/λ_3. |
| 659–729 | P | D | Podpis i opis interakcji: f na [0,1]^2, B⊂R³, t∈[0,1], B_t=[0,1−t]^2 i pole (1−t)^2, t=0,4 na rysunku. Dane TikZ 660–679 i listing 691–727 nieuruchamiane. |
| 730–752 | P | D | A∈L(R^n), rozkład (A_j)_{j∈N_+} parami rozłączny z A_j⊂A, f:A→[0,∞] albo f:A→R całkowalna; całki po A_j, suma rozszerzona albo szereg rzeczywisty bezwzględnie zbieżny. |
| 753–761 | P | P | Zapowiedź dalszych rozdziałów bez nowego twierdzenia; zakres miary Hausdorffa w dalszym materiale, bez wprowadzania geometrii riemannowskiej. |

## Liczniki

AM2-29: 32 jednostek zakresowych, 29 tylko S3, 1 R3+S3, 30 zgłoszeń.

Kampania łącznie: 912 jednostek, 841 zgłoszeń (830 tylko S3, 11 R3+S3); diagnostyka 29/40, naprawy 0/841, rewalidacja 0/841. Partia 8/10 otwarta w zakresie AM2-30–32. Bez zmian TeX, nowych przykładów, nowych statusów audytowych, CI/PDF/WebGL.

Ponowna kontrola przed aktualizacją gałęzi na c87792d4d6abb0c6fe649b086e60a37f66dadf9c: plan i źródło zgodne, brak konkurencyjnego raportu; zachowano równoległe zmiany innych zakresów.
