# AT-36 — pierwsza stabilizacja: rewalidacja 1–2, odczyt 3–4 (09.12.2026)

Baza 42c3b964df8f78fbb7a1e88502a4bf6dca27153d; blob 3476c0cadcc557cc72852b927dd8074a4ed1cfe9. Porównano z blobem cbff88559f08b892dd2d671a8ba96a87d24221e9 sprzed poprzedniego odczytu. Sekcje 3–7 były znakowo niezmienione po poprzednim odczycie. W obecnej partii sekcje 1–2 i 5–7 pozostają znakowo niezmienione. 8 celowanych napraw w sekcjach 3–4; 54/54 etykiety, 27/27 środowisk proof; statyczna kontrola domknięcia środowisk PASS. Bez CLI, CI, PDF i formalnych awansów.

## Lokalny czysty odczyt napraw 1–2
- def:at-mu-normal: R3 PASS, S3 PASS. Gładkie homotopie i transport dają gładką strukturę na rodzinie normalnych wiązek, reparametryzacja stała przy końcach daje kołnierze.
- def:at-mu-bordism i prop:at-mu-monoid: R3 PASS, S3 PASS. Pochodna afinicznej zmiany czasu jest odwracalna, indukuje izomorfizm normalnych ilorazowych, a na poziomej normalnej w kołnierzu działa identycznie. Sklejanie jest zatem zgodne ze strukturą zespoloną; nie utożsamiamy izomorfizmu normalnych z izometrią całego otoczenia.
- Kontekst BU i klasyfikacja: R3 PASS, S3 PASS. Odczytano Cnossena, §9.2, tw. 9.2.4 i jego szkic dowodu, bezpośrednio w HTML: https://bastiaancnossen.com/notes/stable-homotopy-higher-algebra/section/complex-k-theory/classifying-vector-bundles/index.html . Hipoteza parazwartej przestrzeni Hausdorffa wystarcza, nasze dodatkowe założenie typu CW jest bezpieczne. n=0 poprawnie odrębnie.
- prop:at-mu-mult: R3 PASS i S3 PASS w lokalnym odczycie usuniętego powtórzenia i jego kontekstu; koherencja pozostaje przywołanym wynikiem zewnętrznym z wcześniejszym świadectwem w repair-01.
- fact:at-mu-pt: R3 PASS, S3 PASS w lokalnym odczycie naprawy. Zwartość bazy daje jednolity promień dysków hermitowskich, zgodność map na brzegu i w punkcie nieskończoności; n=0 i pusta rozmaitość nie stanowią przeszkody. Przestawienie bloku 2 przez blok m+2n jest orientacyjnie dodatnie. Operacja sumy jest w grupie homotopii MU(n), nie sfery. Oryginalny wynik PT nadal zewnętrzny; nie powtarzano transwersalizacji.
- cor:at-mu-ring: R3 PASS, S3 PASS. Wymiary sfer w iloczynie odpowiadają wymiarom otoczeń a+2n i b+2l; zgodność dysków produktowych z metryką hermitowską wynika z poprzedniego radialnego homeomorfizmu. Jednorodne stopnie a,b w pierścieniu stabilnym są wymiarami rozmaitości.
- Zachowano odczyt niezmienionych jednostek z stabilization-01a. Po połączeniu świadectw sekcje 1–2 mają pierwszy czysty odczyt (1/2), nie końcowy odbiór.

## Pierwszy odczyt sekcji 3–4
- Kontekst i def:at-mu-complex-orientation: R3 PASS, S3 PASS; orientacja dodatnia i rozszczepienie redukcji. Lurie wykład 4, definicja 2.
- def:at-mu-c1: R3 PASS, S3 PASS przy zweryfikowanej klasyfikacji wiązek i określonym wyborze lambda; naturalność i zanik dla trywialnej.
- fact:at-mu-thom-projective: R3 defekt naprawiony (dokładny zewnętrzny wynik o naturalnych klasach Thoma i multiplikatywności, zgodność z klasą liniową, własny argument komórkowy dla twierdzenia o wiązce rzutowej bez kołowego odwołania do późniejszego obliczenia CP^n); S3 defekt naprawiony (typy par względnych, szkielety, rząd, stopnie). Lurie wykład 5, def. 2, uwaga 4, stw. 6 i własności (1)–(2); wykład 4 przykłady 8–9. Komórkowe rozumowanie wymaga lokalnego czystego odczytu po zapisie.
- prop:at-mu-canonical-orientation: R3/S3 defekt naprawiony (lokalne współrzędne homeomorfizmu i zgodność metryk skończonych etapów); znak, klasa zredukowana i przesunięcie przekroju zerowego sprawdzone. Odbiór po zmianie otwarty.
- prop:at-mu-finite-projective: R3 PASS w odczycie (zanik potęgi przez nigdzie nieznikający przekrój, indukcja i modułowa baza); S3 poprawiono terminologię jednoznaczności współczynników. Zależność od zmienionego fact:at-mu-thom-projective do lokalnego odczytu.
- lem:at-mu-milnor: R3 PASS, S3 PASS w odczycie, dokładność ciągu, surjektywność operatora różnicowego przez rekurencję. cor:at-mu-power-series: R3 PASS, S3 PASS co do wnioskowania z obcięć i gradacji, zależność od poprzedniego obliczenia pozostaje otwarta.
- Definicja pierścienia szeregów: R3 defekt naprawiony (jawny dowód, że szeregi stopnia >=N są w N-tej potędze ideału); S3 defekt naprawiony (obie rodziny współczynników i indeksy iloczynu). Lokalny odczyt po zmianie otwarty.
- lem:at-mu-substitution: R3 PASS, S3 PASS w odczycie, przejście przez obcięcia i jednoznaczność z gęstości; zależność od poprzedniego dowodu potęg ideału do uzgodnienia.
- def:at-mu-fgl: R3 PASS, S3 PASS w odczycie. lem:at-mu-fgl-inverse: R3 PASS, S3 PASS (rekurencja, bez dzielenia, obie strony).
- def:at-mu-fgl-morphism: R3 defekt naprawiony (domknięcie morfizmów na składanie), S3 PASS w odczycie. lem:at-mu-coordinate-inverse: R3 PASS, S3 PASS (dwustronność i zachowanie prawa); zależność od zmienionej definicji do uzgodnienia.
- thm:at-mu-orientation-fgl: R3 PASS, S3 PASS w odczycie; argument o aksjomatach z tensorowania wiązek, obcięcia, nilpotentność na skończonym CW i jednoznaczność. Zależności od zmienionych poprzednich jednostek do lokalnego odbioru.
- cor:at-mu-orientation-change: R3 PASS w odczycie (stała, współczynnik liniowy, odwracalność, gradacja); S3 defekt naprawiony (jawna mapa mu w dowodzie). Nie ma jeszcze czystego odbioru po zapisie.

Źródła odczytane: Cnossen §9.2 (HTML), Lurie wykł. 4 (tekst PDF i obrazy s. 1,3,4), wykł. 5 (tekst PDF i obrazy s. 1–3). Nie otworzył się PDF Brazela; nie opieramy na nim dowodu. Pełny skan pozostałych archiwów nadal otwarty. Bez nowych przykładów, nie zaliczamy formalnego DK-01, E3 ani DG-01.

Zmiany: źródło klas Thoma i niezależny argument komórkowy dla wiązki rzutowej; jawna zgodność metryk w granicy; jawne lokalne współrzędne homeomorfizmu; terminologia niezależności; kontekst mnożenia Cauchy'ego; dowód charakterystyki potęg ideału; domknięcie morfizmów na składanie; lokalny typ mu. Pierwszy odczyt 4/7 sekcji, czysta pierwsza stabilizacja 2/7 sekcji. Następnie lokalny czysty odczyt napraw 3–4 i pierwsza stabilizacja 5–6.
