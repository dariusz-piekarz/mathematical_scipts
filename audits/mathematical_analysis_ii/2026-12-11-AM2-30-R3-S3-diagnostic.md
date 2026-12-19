# AM2-30 — diagnostyka R3/S3 (11.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Druga część partii 8/10. Odczyt tekstu matematycznego AM2-30 (1–1580) na blobie 41c3fdc8c4243461c7390879b9b590f94d4c3e2c; zgodność źródła i planu przed zapisem na 1ef6d8edf32642cda7ee026e0075ae75f7daf4d2. P=PASS dla osi w zakresie odczytanej jednostki tekstowej, D=defekt, jedno zgłoszenie na wiersz z D. Zakresy obejmują sformułowania, dowody, tekst ciągły i podpisy; dane TikZ i listingi wyłączone z pełnego odczytu semantycznego, poza odczytaniem parametru ds w ostatnim listingu; nie wykonywano renderowania ani kodu. Nie jest to formalne DK-01 PASS ani ponowne DG-01/E3.

Rejestry global_detail_audit.json i example_detail_audit.json wskazują reviewed_blob 41c3fdc8c4243461c7390879b9b590f94d4c3e2c (odczytane na 4369284c484d4cfff285de9ad767344ba1348cf2). Raport AM2-29-32-uzgodnienie-jednostek-i-zaleznosci-2026-12-04.md dokumentuje 5 dowodów i 17 przykładów odebranych merytorycznie na tym blobie. Formalne DG-01 in_progress i E0 pozostają bez zmian. Po naprawach lokalna rewalidacja, bez powtarzania odebranych rachunków i stabilizacji. Zastosowano AGENTS.md i DK-01; nie deklaruje się ponownego pełnego audytu wszystkich dokumentów normatywnych i zależności.

R3: w 912–932 przy dokładnym stosunku pól komórki dla Φ(u,v)=(u,uv) jawnie wymagać h>0, aby λ_2(Q)=4h²>0, oraz zawierania komórki w dziedzinie dyfeomorfizmu. Nie zmieniać rachunku. Tonelli i Fubini poprawnie uwzględniają uzupełnioną miarę i wyjątki prawie wszędzie; zachować rozróżnienie niemierzalnego przekroju i przypisania wartości zero funkcji przekrojowej. Zachować warunek zerowości obu dopełnień w podstawieniu poza wyjątkami oraz jednoznaczne zakresy kątów i krotność. Zależności i odsyłacze nie były ponownie w pełni uzgadniane z aktualnymi blobami właścicieli, resolver nieuruchamiany.

| Wiersze | R3 | S3 | Uzasadnienie / naprawa |
|---|---|---|---|
| 1–16 | P | D | Ustalić wymiary naturalne dodatnie, λ_k na σ-ciele Lebesgue’a w R^k, funkcje skalarne rzeczywiste lub nieujemne rozszerzone, znaczenie całek na odpowiednich dziedzinach. |
| 17–42 | P | D | Prostokąt Q=[a,b]×[c,d] w R², f:Q→R ograniczona, podziały obu osi, Δx_i,Δy_j>0, znaczniki ξ_i,η_j w komórkach, skończone zakresy i,j; grupowanie dla znaczników produktowych. |
| 43–64 | P | D | Q=[0,1]^2, f:Q→R, B⊂R³, x∈[0,1], przekrój B_x⊂R² w zmiennych y,z, A:[0,1]→[0,∞), Δx>0; miary λ_2 przekrojów i λ_3 bryły. |
| 65–82 | P | D | Przekrój przy y∈[0,1], funkcja pola B(y) odróżniona od zbioru B, całki po Q oraz [0,1]; przypadek funkcji zmieniającej znak dotyczy bilansu, nie pola geometrycznego. |
| 83–149 | P | D | Podpis: Q=[0,1]^2, B⊂R³, płaszczyzna x=1/2, przekrój w R² o polu A(1/2). Dane TikZ 84–102 i listing 110–148 nieuruchamiane. |
| 150–166 | P | D | Funkcja nieujemna mierzalna lub rzeczywista mierzalna na przestrzeni produktowej, całka modułu po całej dziedzinie, wyjątki p.w.; nie utożsamiać istnienia dwóch skończonych całek iterowanych z całkowalnością. |
| 167–185 | P | D | m,n∈N_+, x∈R^m, y∈R^n, E_x⊂R^n,E^y⊂R^m, f̃:R^{m+n}→R lub [0,∞]; mierzalność względem σ-ciała śladowego i uzupełnionej miary produktowej. |
| 187–207 | P | D | f_x:R^n→[0,∞], f^y:R^m→[0,∞], zbiory wyjątkowe N_x⊂R^m,N_y⊂R^n odpowiednio λ_m-,λ_n-zerowe; funkcje całek przekrojowych na pełnych przestrzeniach z wartością 0 na wyjątkach, równość w [0,∞]. |
| 209–231 | P | D | f:R^{m+n}→R, całkowalne przekroje p.w., ich funkcje całkowe R^m→R i R^n→R, oddzielne zbiory wyjątkowe; zastosowanie Tonellego do \|f\| przed sprawdzeniem skończoności. |
| 232–264 | P | D | E mierzalny w R^{m+n}, χ_E na całej przestrzeni, f:E→[0,∞] albo f:E→R całkowalna, przekroje f_x:E_x→przeciwdziedzina, miary i całki przekrojowe z osobnymi wyjątkami; zastosowanie do przedłużeń przez zero. |
| 265–280 | P | D | a,b∈R, E⊂R², α,β:[a,b]→R ciągłe z nierównością punktową; x∈[a,b], E_x=[α(x),β(x)] (także singleton), f na E; całka wewnętrzna z regułą wyjątków p.w. z poprzedniego wniosku. |
| 281–308 | P | D | E⊂R², x,y∈[0,1], przekroje pionowe i poziome, f:E→R; λ_2(E), całki jednowymiarowe po [0,1], funkcja pierwotna na odpowiednim przedziale. |
| 309–334 | P | D | Podpis: E⊂R², przekroje dla x,y∈[0,1], ich końce; dane TikZ 310–328 bez renderowania. |
| 335–355 | P | D | D⊂R² zwarty, f:D→R, f̃:R²→R, ograniczoność i skończona miara D dla całkowalności; x,y∈[0,1], podstawienie u=y² na [0,1]. |
| 356–374 | P | D | D,D'⊂R², D'=D∩{\|x\|≥1/2}, y∈R, przekrój D'^y⊂R, przypadek y=1/4 (singletony), całki po wskazanych przedziałach i symetria. |
| 375–392 | P | D | m,n∈N_+, Q_1,Q_2 domknięte prostokąty współrzędnościowe z dodatnimi bokami, Q⊂R^{m+n}; f(x,·):Q_2→R dla każdego x∈Q_1, F:Q_1→R; jawne odróżnienie I_Q od całki Lebesgue’a i zgodność. |
| 393–424 | P | D | P_1,P_2 podziały siatkowe, Q_{1,i}⊂R^m,Q_{2,j}⊂R^n, skończone indeksy i,j, m_ij,M_ij∈R; L,U na odpowiednich prostokątach, F ograniczona, kwantyfikacja ε i wspólny przedział Darboux. |
| 426–432 | P | P | W kontekście Q i f z poprzedniego stwierdzenia ciągłość wszystkich przekrojów oraz rozróżnienie od Fubiniego. |
| 433–451 | P | D | V⊂[0,1] niemierzalny względem λ_1, E⊂R² mierzalny względem λ_2, x∈R, E_0=V; funkcja miary przekroju uzupełniona wartością zero, nie przypisywać λ_1(V) wartości. |
| 452–474 | P | D | Q=[0,1]^2, f:Q→{0,1}, zbiór nieciągłości względnej D(f), f(0,·):[0,1]→{0,1}, x∈(0,1]; całkowalność względem λ_1 i λ_2 oddzielnie. |
| 475–498 | P | D | f:(0,1)^2→R, x,y∈(0,1), osobne ciągłe przedłużenia przekrojów na [0,1], pochodne cząstkowe w otwartym kwadracie; granice końcowe nie wymagają wspólnego przedłużenia do (0,0). |
| 499–511 | P | D | Podzbiór {(x,y):0<x<1,0<y<x/2}⊂R², f^±:(0,1)^2→[0,∞), Tonelli na nieujemnych funkcjach; zamiana x,y jako permutacja zachowująca miarę, obie części nieskończone. |
| 512–537 | P | D | d∈N_+,d≥2, permutacje zbioru {1,…,d}, f:R^d→[0,∞] lub całkowalna rzeczywista, f_i:R→[0,∞), i=1,…,d, x∈R^d; skończoność wszystkich czynników, reguła iterowania z wyjątkami. |
| 538–553 | P | D | d∈N_+,t>0, S_d(t)⊂R^d, u∈(0,t), przekroje w R^{d−1}, baza d=1; u=0,t oraz poza przedziałem nie wpływa na całkę, nie definiować S_{d−1}(0) przez niepodaną konwencję bez wyjaśnienia. |
| 554–577 | P | D | S⊂R³, współrzędne x,y,z∈R, moment jako całka z funkcji S→R, przekroje i rzut do R²; granice całek zewnętrznych oraz symetria. |
| 578–606 | P | D | Podpis: S⊂R³, (x,y) w rzucie, wyróżniony odcinek w kierunku z; dane TikZ 579–600 bez renderowania. |
| 607–630 | P | D | d∈N_+, U⊂R^d otwarty, Φ:U→R^d różniczkowalna w u∈U, h∈R^d z u+h∈U; DΦ(u)∈L(R^d,R^d), o(\|\|h\|\|_2) wektorowe, A∈GL(d,R), jednostkowy sześcian. |
| 631–677 | P | D | Φ:R²→R², kwadrat [0,1]^2, A∈M_2(R), wektory kolumnowe, pole λ_2; podpis dotyczy liniowej siatki. Dane TikZ 643–668 bez renderowania. |
| 678–698 | P | D | d∈N_+, U,V otwarte w R^d, Φ dyfeomorfizm C¹ (jawnie odwrotność C¹), E∈L(R^d) z E⊂U, f na Φ(E) względem σ-ciała śladowego, DΦ(x)∈L(R^d,R^d), całki po E i Φ(E). |
| 699–713 | P | D | Warunki wystarczające dla mapy Φ klasy C¹ na otwartym U, różnowartościowość, det DΦ(x)≠0 dla wszystkich x∈U, przeciwdziedzina V=Φ(U) przy wniosku o dyfeomorfizmie; f:Φ(E)→R mierzalna, funkcja po podstawieniu na E, równość całek modułu także ∞. |
| 714–748 | P | D | u∈U, r>0 z Q_r⊂U, Q_r=u+[-r,r]^d, λ_d(Q_r)>0, J:U→(0,∞) ciągła, x∈Q_r, granica r↓0; jawnie średnia J na Q_r i funkcja stała na Φ(Q_r). |
| 749–763 | P | D | Φ:U→V jak wcześniej, K⊂U zwarty i Jordan (także pusty), f:Φ(K)→R ciągła względnie; funkcja złożona z jakobianem na K i całki względem λ_d / odpowiednie I_K. |
| 764–786 | P | D | Brzegi ∂_U K, ∂_VΦ(K), ∂ w R^d; lokalne kule domknięte w U, lokalna Lipschitzowskość, zerowość obrazów, zwartość i mierzalność Jordana obu zbiorów; ciągłość względna funkcji na odpowiednich dziedzinach. |
| 787–819 | P | D | d∈N_+, U,V,U_0,V_0⊂R^d otwarte, λ_d obu dopełnień zero, Φ C¹ i ograniczenie bijektywne C¹ z C¹ odwrotnością, f:V→[0,∞] lub f:V→R całkowalna, g:U→odpowiednia przeciwdziedzina; 0·∞=0 i mierzalność rozszerzenia przez zupełność. |
| 820–843 | P | D | Φ:R²→R², (u,v)∈R², U_0={u≠0}, V_0={x≠0} w R²; f:R²→[0,∞), przeciwobraz kwadratu, całki po [-1,1]^2; odróżnić zerowość wyznacznika i zerowość pominiętych zbiorów. |
| 844–863 | P | D | d∈N_+, A∈GL(d,R), b∈R^d, Φ:R^d→R^d, E⊂R^d mierzalny, AE+b zdefiniowany, a_i>0, i=1,…,d, y∈R^d, B(0,1) otwarta kula euklidesowa, v_d∈(0,∞). |
| 864–882 | P | D | U=(1,2)×(0,1), Φ na dodatniej półpłaszczyźnie U'={(u,v)∈R²:u>0}, obraz V'={(x,y)∈R²:x>0}, odwrotność i ograniczenie do U, E=Φ(U), f:E→R, całkowalność na mierzalnym ograniczonym zbiorze. |
| 883–911 | P | D | E⊂R², dodatnia ćwiartka (0,∞)^2, mapa (x,y)→(u,v) i jej odwrotność, wyznacznik dodatni 2v, u∈(1,4),v∈(1,9), log naturalny i miara λ_2. |
| 912–932 | D | D | W rachunku ilorazu pól Q=[u−h,u+h]×[1/2−h,1/2+h] brak jawnego h>0: bez tego λ_2(Q)=4h² może być zerem. Ustalić u,h∈R, h>0 oraz Q w dziedzinie dyfeomorfizmu u>0 (w przykładzie U), zmienna s∈[u−h,u+h]; rozróżnić środek i współrzędną całkowania. |
| 933–987 | P | D | Opis parametrów interakcji należy powiązać z dopuszczalnymi komórkami Q i wartościami h>0; listing 933–986 nieuruchamiany, brak odbioru technicznego. |
| 988–1020 | P | D | Φ:(0,∞)×(0,2π)→R²\{(x_1,0):x_1≥0}, r,θ w podanych przedziałach (kąty w radianach), DΦ(r,θ)∈M_2(R), f:R²→[0,∞] lub całkowalna rzeczywista, wyjątki całek przekrojowych p.w., λ_2 wyciętej półosi zero. |
| 1021–1050 | P | D | r,h,k>0, θ∈(0,2π), θ+k<2π, S⊂R², s,η zmienne całkowania w odpowiednich przedziałach; λ_2(S)/(hk), granica h↓0 dla dopuszczalnych k, długości łuków w radianach. |
| 1051–1088 | P | D | Podpis: komórki S⊂R², r,h,k z poprzedniego ustalenia; dane TikZ 1052–1076 pominięte. Dla mierzalnego E⊂R² i f na E, przeciwobraz w dziedzinie Φ i zerowe przedłużenie. |
| 1089–1103 | P | D | I∈(0,∞), t∈R, f(x)=e^{−\|\|x\|\|²} na R², x=(x_1,x_2), r∈(0,∞), u=r²∈(0,∞); jawne uzasadnienie całkowalności na [-1,1] i ogonach przez majorantę, bez powtarzania rachunku. |
| 1104–1128 | P | D | Ψ:(0,∞)×(0,2π)×R→R³\{(x_1,0,x_3):x_1≥0}, r,θ,z w tych przedziałach, det DΨ=r, f:R³→[0,∞] albo całkowalna rzeczywista; λ_3 wyciętej półpłaszczyzny zero i wyjątki p.w. |
| 1129–1177 | P | D | r,h,k,θ jak dla komórki biegunowej, z∈R, ℓ>0, komórka walcowa w R³, objętość hkℓ>0 w parametrach; granica h↓0, podpis wskazuje pole podstawy λ_2 i wysokość. Dane TikZ 1144–1170 bez renderowania. |
| 1178–1192 | P | D | R>0, E⊂R³, r∈[0,R], z∈[0,R²−r²], θ∈(0,2π), przy r=0 użyto jedynie domkniętej granicy całkowania, nie punktu dziedziny dyfeomorfizmu; λ_3(E). |
| 1193–1232 | P | D | Podpis: E⊂R³ przy R=1, górna powierzchnia z=1−x_1²−x_2² nad dyskiem, odcinek z∈[0,1−r²], r∈[0,1]. Dane TikZ 1194–1224 bez renderowania. |
| 1233–1249 | P | D | E⊂R³, r≥0, θ∈(0,2π), z∈[r,2−r²], niepusty przekrój dokładnie dla r∈[0,1], zanik wysokości przy r=1, λ_3(E); zerowe wycięcie jak wcześniej. |
| 1250–1270 | P | D | Ξ:(0,∞)×(0,π)×(0,2π)→R³\{(x_1,0,x_3):x_1≥0}, kolejność (ρ,φ,θ), x∈obrazie, ρ=\|\|x\|\|_2, argument w płaszczyźnie x_1,x_2, φ=arccos(x_3/ρ)∈(0,π). |
| 1271–1292 | P | D | DΞ(ρ,φ,θ)∈M_3(R), kolumny w R³, iloczyn skalarny i norma euklidesowa; \|det DΞ\|>0 na dziedzinie, wycięta półpłaszczyzna λ_3-zerowa. |
| 1293–1308 | P | D | f:R³→[0,∞] mierzalna lub f:R³→R całkowalna; całkowanie na dziedzinie parametrów z wyjątkami p.w., końce przedziałów kątowych są zerowe, dla podzbiorów E mierzalnych stosować przeciwobraz lub zerowe przedłużenie. |
| 1309–1324 | P | D | ρ,φ,θ jak wyżej, h,k,ℓ>0 jako przyrosty parametrów z komórką w dziedzinie, normy kolumn, kierunki południkowy i azymutalny, liniowe przybliżenie objętości. |
| 1325–1351 | P | D | Q w przestrzeni parametrów R³, h,k,ℓ>0, Ξ(Q)⊂R³, λ_3(Q)=hkℓ, granica przy (h,k,ℓ)→0 w dodatniej ćwiartce z warunkiem zawierania Q; zanik jakobianu na brzegu dotyczy ciągłego przedłużenia wzoru, nie wnętrza. |
| 1352–1411 | P | D | Podpis: ρ>0, φ,φ+k∈(0,π), θ,θ+ℓ∈(0,2π), k,ℓ>0, fragment sfery w R³, łuki o wskazanych długościach; dane TikZ 1353–1401 bez renderowania. |
| 1412–1433 | P | D | R>0, B(0,R) otwarta kula euklidesowa w R³, 0∈R³, v_3=λ_3(B(0,1)), p∈R,p>−3, f na kuli bez zera; zachować rozróżnienie wartości funkcji w zerze i całkowalności. |
| 1434–1455 | P | D | R>0, α∈(0,π/2), E=E_α⊂R³, ρ∈(0,R), φ∈(0,α], θ∈(0,2π) poza wycięciem, λ_3; przy α↑π/2 suma rosnących zbiorów różni się od półkuli najwyżej o zbiór zerowy (płaszczyzna). |
| 1456–1547 | P | D | δ z dyskretnego zbioru {0,05;0,075;0,1;0,15;0,2;0,3;0,4} zgodnie z odczytanym parametrem ds listingu, komórki w dziedzinach Ψ,Ξ, objętości w R³ i ilorazy przez δ³. Granica δ↓0 dotyczy wzoru, nie skończonej listy wartości. Listing 1474–1546 nieuruchamiany. |
| 1548–1570 | P | D | R>0, r∈(0,R), θ∈(0,4π), mapa biegunowa na rozszerzonej dziedzinie nieiniektywna, oba przedziały otwarte długości 2π z pominiętymi zerowymi zbiorami parametrów, pole λ_2 dysku i rozróżnienie krotności od jakobianu. |
| 1571–1580 | P | P | Podsumowanie zakresu twierdzeń z zachowaniem ich hipotez, zapowiedź wzoru radialnego i dalszych zastosowań. |

## Liczniki

AM2-30: 60 jednostek zakresowych, 57 tylko S3, 1 R3+S3, 58 zgłoszeń. Partia 8/10 dotąd: 92 jednostek, 88 zgłoszeń (86 tylko S3, 2 R3+S3).

Kampania łącznie: 972 jednostek, 899 zgłoszeń (887 tylko S3, 12 R3+S3); diagnostyka 30/40, naprawy 0/899, rewalidacja 0/899. Partia 8/10 otwarta w zakresie AM2-31–32. Bez zmian TeX, nowych przykładów, nowych statusów audytowych, CI/PDF/WebGL.
