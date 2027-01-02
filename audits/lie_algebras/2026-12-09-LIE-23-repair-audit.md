# LIE-23 — pełny audyt naprawczy (09.12.2026)

Właściciel: LIE-owner. Review_id LIE-23-repair-audit-2026-12-09. Odczyt 5/5 sekcji, 19/19 jednostek etykietowanych, 18/18 dowodów, tekst ciągły. Wejście 8457e19b15e5342ac9cd7e0e0e5a11cc32a1adb4. Nie wykryto fałszywej tezy ani błędnego koła. Wprowadzono 19 lokalnych zmian (w tym przeniesienie definicji śladu, dwie operacje). Zmiany dotyczą jawności typów, kwantyfikacji, transportu i języka. Zachowano wszystkie etykiety, zakres planu i tezy matematyczne. Nie jest to pierwsza czysta stabilizacja.

## Zmiany
1. wstęp: typ formy, algebra endomorfizmów, ograniczenie skalarów, zespolenie, składanie i inwolucja.
2. G1: ślad przed użyciem.
3. G1: usunięcie powtórzonej definicji śladu.
4. G1: termin operatorowy z jawną równością T*=-T.
5. G2: konwencja liniowości.
6. G2: dziedzina, istnienie i jednoznaczność operatora sprzężonego, jawny zakres x.
7. G2: skończoność widma.
8. G2: niezależność S od t.
9. G2: kwantyfikacja t i x.
10. G2: wybór wektora dla każdej wartości własnej.
11. G2: jawny niezerowy wektor w dowodzie odwrócenia widma.
12. G3: własność formy rzeczywistej po transporcie.
13. G3: jawne uzasadnienie istnienia tau.
14. G4: ścisła definicja relacji także dla sprzężeń antyliniowych.
15. G4: jednoznaczny zakres indeksów i rozkładów.
16. G4: zakres form w dowodzie.
17. G5: jawne wejście lematu.
18. G5: usunięcie nieużywanego F0, wyjaśnienie celu korekty.
19. G5: konkretne rozszerzenie skorygowanego izomorfizmu i transport konkretnego sprzężenia.

## Jednostki po korektach
| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| lie:lem:killing-automorphism-invariance | PASS | PASS | Ślad i sprzężenie ad; typ ciała i automorfizmu. |
| lie:def:cartan-involution | PASS | PASS | Symetria Bθ z zachowania κ, warunek dodatniości i zerowy przypadek. |
| lie:prop:cartan-decomposition | PASS | PASS | Projekcje ±, reguła znaków, ortogonalność i obie określoności. |
| lie:prop:cartan-adjoint | PASS | PASS | Znak −ad_{θx}, niezmienniczość κ i definicja operatora sprzężonego. |
| lie:cor:cartan-negative-killing | PASS | PASS | Identyczność dokładnie przy ujemności, p=0. |
| lie:lem:automorphism-eigenspace-bracket | PASS | PASS | Spektralne rozłożenie nad K, rzeczywistość i niezerowość widma, nawias także poza widmem. |
| lie:thm:spectral-automorphism-powers | PASS | PASS | Dobre określenie P_t i S, rzeczywiste współczynniki, multiplikatywność, odwracalność; pierwiastek z AL-15. |
| lie:lem:spectral-automorphism-involution | PASS | PASS | Wybór niezerowego wektora, odwrócenie widma i dwukrotna antyliniowość. |
| lie:prop:compact-conjugation-adjoint-automorphism | PASS | PASS | F*=τF^{-1}τ; typ i zachowanie nawiasu. |
| lie:lem:commuting-compact-conjugation | PASS | PASS | A*=A; P i S, transport zwartości i oba iloczyny równe S. |
| lie:thm:cartan-involution-existence | PASS | PASS | Zespolenie i identyfikacja a; τ' zachowuje a, Bθ=Hτ' na a. |
| lie:thm:cartan-compact-conjugation-correspondence | PASS | PASS | Dwa kierunki, poprawne znaki części urojonej, odwrotność i k⊕ip. |
| lie:thm:cartan-involution-conjugacy | PASS | PASS | B1(x,Ay)=B2(x,y), dodatniość, F=A^{-1/2}. |
| lie:cor:cartan-decomposition-dimensions | PASS | PASS | Obrazy przestrzeni własnych, niezależność wymiarów i sygnatura przez rzuty. |
| lie:thm:compact-real-form-conjugacy | PASS | PASS | Hτ(z,A^{-1}w)=Hσ(z,w), λ>0, F=A^{1/2}. |
| lie:prop:real-form-from-compact-involution | PASS | PASS | σ_η i punkty stałe, półprostota oraz θη. |
| lie:thm:real-form-compact-involution-existence | PASS | PASS | Transport τ0 i σ, E=σ'τ, ograniczenie na u. |
| lie:thm:real-form-compact-involution-classification | PASS | PASS | Oba kierunki, korekta f przez Q, konkretne F zachowuje τ i sprzęga η. |
| lie:cor:real-simple-classification-reduction | PASS | PASS | Prostota nieabelowa, rozłączność przypadków i izomorfizmy składników. |

Tekst ciągły: wstęp i konteksty G1–G5 (6/6) odczytane, R3/S3 osobno PASS po zmianach: typy, ciała i konwencje składania; a i κ; l, h i sprzężenie operatorowe; zwarte sprzężenie; relacja sprzężoności; g,u,τ i identyfikacja zespolenia. Brak odrębnych przykładów. 

## Zależności i technika
- `chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex`: 62c47b460862349d6fae32fa07697839883cb791
- `chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex`: 38b59ecd39ae7f09516d79fa3bb283cba368c11e
- `chapters/pl/linear_algebra/15-rozklady-macierzy.tex`: b499617f174ee6ddab712ca76043b1c55a67c90e
- `drafts/pl/lie_algebras/22-zespolenie-i-formy-rzeczywiste.tex`: 3581d3b675c49809f6590b6f228e3fc5ba1f09fe
34/34 różnych celów odsyłaczy występują dokładnie raz w źródle i czterech źródłach zależności. 20 etykiet zachowanych, środowiska zrównoważone. Weryfikacja statyczna źródłowa; nie wykonano resolvera na zintegrowanym skrypcie, P2, CI/PDF, pełnego skanu historii, aktywacji ani formalnych E3/DG-01/DK-01. Nie powtarzano odbiorów zależności. Następnie pierwsza czysta stabilizacja LIE-23, druga i sceptyczny odbiór.
