# AZ I — globalny S 50, etap 4: nowy zakres AZ1-40–46

26.12.2026. **Przegląd merytoryczno-spójnościowy nowego zakresu wykonany; formalny globalny S jeszcze otwarty do aktualizacji rejestru.** Kontynuacja `2026-12-26-AZ1-global-consistency-50-part3.md` oraz commitu `30374176ded34c91d4f44ca10537f96a5275aec1`. Kandydat `c6cf79b9a36ad40d0b54d2f0a40fd6e0330926f7`: od poprzedniego zapisu tylko HA-25 poza właścicielami AZ, raport i plan HA oraz dwa rejestry (odpowiednie rekordy AZ identyczne).

## Źródła, kolejność i zakres

7/7 źródeł na blobach zgodnych ze świadectwami formalnymi E3, DG-01, R, CI/PDF. Zachowano wcześniejszy techniczny odbiór i graf z etapu I: nowy zakres 136 etykiet, 114 lokalnych odsyłaczy oraz 245 kwalifikowanych, 48 różnych właścicieli, 86 przypisań właścicieli do rozdziałów. Zbiory przypisań R i właścicieli rzeczywiście wskazanych przez odsyłacze pokrywają się **7/7**. Porównanie przypisań R z aktualnymi wejściami:

| Rozdział | Odsyłacze kwalifikowane | Przypisania | Identyczne bloby | Zmienione bloby |
|---|---:|---:|---:|---:|
| AZ1-40 | 17 | 6 | 6 | 0 |
| AZ1-41 | 27 | 8 | 8 | 0 |
| AZ1-42 | 45 | 16 | 8 | 8 |
| AZ1-43 | 51 | 18 | 10 | 8 |
| AZ1-44 | 37 | 14 | 9 | 5 |
| AZ1-45 | 36 | 12 | 12 | 0 |
| AZ1-46 | 32 | 12 | 12 | 0 |
| Łącznie | 245 | 86 | 65 | 21 |

65 przypisań zachowano bez ponawiania R/E3/DG-01. Wszystkie 21 zmienionych przypisań (11 właścicieli) rozliczono poniżej. 33 odrębne etykiety, 54 wystąpienia; z nich 9 etykiet wykorzystuje wcześniejsze porównanie dokładnie tych samych blobów w etapie II (sprawdzono nowe użycia), 24 etykiety dodatkowo porównano. Nie ponawiano globalnego resolvera; poprzedni CI kandydata 90/90 i resolver bez braków pozostają świadectwem technicznym. Poniższe porównanie dotyczy zmian kontraktów, nie pełnej powtórki wszystkich dowodów.

## Rozdzielenie zakresu i nakładania się z wcześniejszym materiałem

- **AZ1-40**: rozwija wzór Poissona–Jensena/Jensena z AZ1-38 do charakterystyki funkcji meromorficznych na płaszczyźnie, pierwszego i drugiego twierdzenia głównego oraz defektów. Łączy z Picardem z AZ1-39 przez odsyłacze, nie odtwarza całej teorii rozkładu wartości. Od klasy Nevanlinny na dysku (AZ1-43) odróżnia go dziedzina i cel.
- **AZ1-41**: specjalizacja ogólnej topologii zwarto-otwartej GT-18 i seminorm/Frécheta FA-05 do O(U); korzysta z AZ1-11 i AZ1-27 dla Weierstrassa/Montela, a opis ciągłości różniczkowania, składania, ewaluacji i całki daje specyficzną treść analityczną. Ustawiony przed przestrzeniami Hardy'ego.
- **AZ1-42**: jawnie korzysta z HA-12 (H² dysku), ale rozwija pełen zakres p>0, granice niestyczne, twierdzenie Fatou, charakterystykę Fouriera, Privalova oraz F. i M. Riesza. HA-20 zajmuje się inną teorią Hardy'ego na Rᵈ (atomy i maksymalne funkcje), nie jest drugim dowodem tej samej teorii dysku. Normalizacja m(T)=1 zgodna z AZ1-20 i HA-12.
- **AZ1-43**: kanoniczna faktoryzacja na dysku, miary osobliwe, klasa Smirnowa. Odsyła do AZ1-30 dla skończonych iloczynów Blaschkego i AZ1-36 dla produktów holomorficznych; rozwija warunek na nieskończone zera i rozkład wewnętrzny/zewnętrzny. Zachowuje definicje i quasi-normy AZ1-42 oraz miarę m, obszary dochodzenia niestycznego.
- **AZ1-44**: jasno odróżnia całki po obszarze Aᵖ od średnich Hᵖ; teoria abstrakcyjnych RKHS pozostaje w OP-25. Wzory dla dysku są przypomniane z jawnym odsyłaczem (dA=dλ₂/π, zgodne z OP-25), nowe wyniki obejmują holomorficzność, ewaluacje, aproksymację radialną, rzuty oraz transformację przy biholomorfizmach; korzysta z AZ1-42 i HA-12 dla Szegő.
- **AZ1-45**: wprost rozdziela interpolację operatorową OP-21 (dowód przez podnoszenie komutantu) i analityczny dowód tego samego kryterium przez rekurencję Schura i eliminację bloku. Dodatkowa parametryzacja, dokładny stopień Blaschkego w przypadku osobliwym, norma minimalna, dane z krotnościami, Carathéodory–Fejér. Ogólna minimalna norma RKHS w OP-25; w wersji macierzowej korzysta z kryterium mnożników OP-25 i interpolacji OP-27 przy d=1, nie powtarza teorii polidysku. Wyjaśnia zgodność orientacji iloczynu skalarnego, norm i macierzy bloków; przykład osobliwy odróżnia skalarną jednoznaczność od macierzowej. Jest zamierzone powtórzenie tezy NP z OP-21 z inną metodą i dodatkowymi wnioskami, nie zbędne powielenie dowodu.
- **AZ1-46**: następuje po Hᵖ, faktoryzacji, jądrach i skończonej interpolacji; przechodzi do miar Carlesona, ciągów interpolacyjnych i korony z wykorzystaniem wcześniejszych twierdzeń oraz AZ1-12 dla równania d-bar. Wykorzystuje skończone kryterium NP, nie powtarza dowodu AZ1-45; nowe są kryteria nieskończone, geometryczna separacja i problem Bézouta. Zgodność z miarą m i iloczynem skalarnym jak w AZ1-44.

Kwerenda dotyczyła tych kandydatów do nakładania się (AZ1-30/36/38/39, GT-18, FA-05, HA-12/20, OP-21/25/27), bez twierdzenia, że wyczerpano każde niejawne powtórzenie we wszystkich gałęziach i skryptach. Nie wykryto konieczności przeniesienia lub usunięcia materiału. Terminologia „granice niestyczne” zachowana; wcześniejszy przegląd 50 źródeł nie wykazał „nietangencjalna”. Nagłówkowe komentarze o formalizacji w toku są historyczne, niewidoczne w składzie; status wynika z rejestrów i zgodnych blobów, nie zmieniano ich.

## Rozliczenie 21 zmienionych przypisań

### HA-12 — AZ1-42, AZ1-44

`ff9c0e93d56aaa70b3604f38ebf1938aca05177b` → `2e3675736b0a43a09ead1e5bf03098790b8253ab`.

Wszystkie trzy użyte środowiska i bezpośrednie dowody identyczne; cała delta właściciela to zmiana odsyłacza do przykładu HA-13, którego etykietę i symbol sprawdzono. Definicja H², brzegowa reprezentacja H² oraz rzuty okresowe pozostają niezmienione.

- `thm:dt-hardy2-disk-boundary`: AZ1-42: 12, 655; AZ1-44: 748.
- `def:dt-hardy2-disk`: AZ1-42: 97.
- `cor:dt-hilbert-periodic-riesz-projections`: AZ1-44: 766.

### HA-09 — AZ1-42

`3a512c37ff793c7773f9a18733521964ec11a80c` → `071b2dfc846354d1cd5675363f63e7813e63cf0f`.

Dwa użyte środowiska oraz dowody identyczne. Dwie różnice w całym właścicielu: jawny obszar całkowania jądra i językowe wyjaśnienie łańcucha kostek. AZ1-42 stosuje operator maksymalny z ustalonym środkiem dla d=1,p=2.

- `def:dt-HL-max`: AZ1-42: 390.
- `thm:dt-HL-strong`: AZ1-42: 392.

### ME-14 — AZ1-42, AZ1-43, AZ1-44

`c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5` → `352c6ee2ac2642cc234614baeca3f0ff19c360ff`.

Definicja Lᵖ doprecyzowuje relację równoważności i niezależność całki od reprezentanta; Hölder i Minkowski mają pełne tytuły oraz rozwinięcie zapisu/argumentu dla p=1; Riesz–Fischer doprecyzowuje wybór podciągu Cauchy'ego i iloczyn skalarny. W dowodzie Jensena dopisano istnienie nachylenia podpierającego i warunki całkowalności, a odsyłacze AWY-04/08 istnieją i mają właściwe hipotezy. AZ1-42/44 używają tych norm i zupełności dla p≥1 (p<1 rozwijają odrębnie), AZ1-43 używa Höldera i Jensena dla wykładniczej na przestrzeni probabilistycznej.

- `def:lp-14`: AZ1-42: 67; AZ1-44: 27.
- `thm:holder-14`: AZ1-42: 72, 241; AZ1-43: 1000; AZ1-44: 124.
- `thm:minkowski-14`: AZ1-42: 189; AZ1-44: 99.
- `thm:riesz-fischer-14`: AZ1-42: 578.
- `thm:jensen-14`: AZ1-43: 1025.

### ME-08 — AZ1-42, AZ1-43, AZ1-44

`f3b6b0a687891c507585dabd9738ef8acad83c7b` → `98bb6fac30fac913fe86c6f7f9a803ff56a1adff`.

DCT, Fatou, MCT — porównanie właściciela już rozliczone w etapie II, nowe użycia mają istniejące hipotezy. Kryterium jednostajnej całkowalności doprecyzowuje mierzalny zbiór, ε/2 i supremum; Vitali doprecyzowuje równość prawie wszędzie, całkę oraz oszacowanie na zbiorze wyjątkowym. AZ1-43 używa obu na okręgu z m(T)=1, w tym zbieżności w mierze i jednostajnej całkowalności.

- `thm:dct`: AZ1-42: 365, 726; AZ1-43: 928; AZ1-44: 235 (porównanie właściciela z etapu II zachowane).
- `thm:fatou`: AZ1-42: 696; AZ1-43: 475; AZ1-44: 187 (porównanie właściciela z etapu II zachowane).
- `thm:mct`: AZ1-43: 141 (porównanie właściciela z etapu II zachowane).
- `thm:ui-two-criteria-8`: AZ1-43: 818, 861.
- `thm:vitali-l1`: AZ1-43: 893.

### ME-16 — AZ1-42, AZ1-43

`9a5db7b53a74cc9ce4844f95cceba3ae81db3cc8` → `9dcf0faae0f8ca8543f836886b0ba9bc9f2f3821`.

Doprecyzowano mierzalność zbiorów, zbieżność bezwzględną przy addytywności, definicję wariacji i całki przez cztery części Jordana, skończoność miar oraz aproksymację prostą. Rozkład Jordana poprawnie określa niedodatniość i mierzalne podzbiory; definicja osobliwości niezmieniona. Kontrakty AZ1-42 dotyczą skończonej zespolonej miary i wariacji, AZ1-43 skończonych miar ze znakiem i normy wariacji.

- `def:complex-measure-16`: AZ1-42: 908.
- `thm:complex-variation-16`: AZ1-42: 923.
- `thm:bounded-integral-complex-16`: AZ1-42: 937.
- `thm:density-variation-16`: AZ1-42: 965.
- `def:singular-16`: AZ1-43: 52.
- `thm:jordan-16`: AZ1-43: 57, 728.
- `def:variation-signed-16`: AZ1-43: 322.

### ME-12 — AZ1-42, AZ1-43, AZ1-44

`f19810777ce1c0780a1ccb53636b76199a9ffa0f` → `936b0af4f84192cf46584ecc78cd2e3daaf3da88`.

Tonelli, Fubini już rozliczone w etapie II; w AZ1-42 i AZ1-44 funkcje podcałkowe dla Tonellego są nieujemne i produktowo mierzalne względem skończonych miar; w AZ1-43 Fubini stosowany do części Jordana i ciągłego ograniczonego jądra.

- `thm:tonelli-12`: AZ1-42: 946; AZ1-44: 578 (porównanie właściciela z etapu II zachowane).
- `thm:fubini-12`: AZ1-43: 428 (porównanie właściciela z etapu II zachowane).

### ME-20 — AZ1-42, AZ1-43

`72a7b0cd58580c2b23bfeb020cca0fb2004cd96c` → `d99c0a234b78c65477587b9043a67a012b19db11`.

Regularność skończonej miary metrycznej rozliczona w etapie II. Twierdzenie dla lokalnie zwartej drugiej przeliczalności ma identyczną tezę; nowy dowód jawnie rozbija pokrycie na rozłączne borelowskie części i doprecyzowuje skończony przypadek. AZ1-42/43 stosują regularność na zwartym metrycznym okręgu.

- `thm:finite-metric-regular-20`: AZ1-42: 983 (porównanie właściciela z etapu II zachowane).
- `thm:lch-secondcountable-radon-20`: AZ1-43: 324.

### ME-21 — AZ1-42, AZ1-43

`87a497048f3ffde0bffb4898d00dfe6e92eb80be` → `9f219d4462f70a91f8f366b125c2c8ff21ea5954`.

Wersja zwarta dodatnia rozliczona w etapie II. Wersja rzeczywista i zespolona jawnie podaje K-liniowość i f∈C₀; w dowodzie doprecyzowano dodatnią część funkcjonału, reprezentację Jordana, skończoność miary zespolonej i całki. AZ1-42 korzysta z jednoznaczności na zwartym T, AZ1-43 z reprezentacji rzeczywistej oraz wersji dodatniej.

- `thm:riesz-complex-21`: AZ1-42: 990; AZ1-43: 406.
- `thm:compact-riesz-21`: AZ1-43: 410, 906 (porównanie właściciela z etapu II zachowane).

### ME-17 — AZ1-43

`055bac887817f29c183970646777a497e22271d9` → `a0542f4fc1c1ec427d0f2910bbb86e1094a413f9`.

Tezy obu środowisk identyczne; rozwinięto dowód rozkładu miary zespolonej na część bezwzględnie ciągłą i osobliwą oraz jednoznaczności przez mierzalny zbiór zerowy. W lemacie o osobliwości jawnie dodano mierzalność nośników. AZ1-43 używa rozkładów i sumy miar osobliwych na T.

- `cor:complex-lebesgue-decomp-17`: AZ1-43: 58, 537, 726.
- `lem:singularity-17`: AZ1-43: 646.

### ME-18 — AZ1-43

`e009b08a5d480c55402cbf29d717e9c74805d26a` → `1678c525e57949ee01d9e31acced014c3567fc34`.

Pełny tytuł twierdzenia Radona–Nikodyma i jawny argument funkcji, w dowodzie podano bezwzględną ciągłość części rzeczywistej i urojonej miary zespolonej. AZ1-43 stosuje do części absolutnie ciągłej względem m, sprawdza rzeczywistość gęstości.

- `thm:RN-complex-18`: AZ1-43: 538, 727.

### ME-13 — AZ1-44

`29a2ddd208d01b7a28d6fb8083b9cc0426d092c4` → `6b0e77b8ac1d839b145264d567d787fd24c26bc9`.

Zamiana zmiennych i wzór biegunowy już rozliczone w etapie II; w AZ1-44 zastosowania dotyczą w=rz, nieujemnej funkcji |f|ᵖ oraz dyfeomorfizmu biholomorficznego i mierzalności jego przeciwobrazów.

- `thm:change-variables-13`: AZ1-44: 227, 649 (porównanie właściciela z etapu II zachowane).
- `eq:polar-13`: AZ1-44: 266 (porównanie właściciela z etapu II zachowane).

## Wynik

Nowy zakres: 7/7 rozdziałów rozliczone w S; 86/86 przypisania (65 identycznych i 21 rewalidowanych). Wraz z etapami I–III: wszystkie 50 źródeł, 43 historyczne S, 34/34 zmiany historycznych zależności oraz pełny nowy zakres. Nie wprowadzono zmian do źródeł matematycznych; nie powtarzano CI/PDF, E3/DG-01. Następnie końcowa aktualizacja rejestru S: zachować historię, przypisać bieżące bloby mastera, źródeł i właścicieli, wskazać wszystkie cztery raporty oraz ograniczenia kwerendy. Do publikacji formalny S pozostaje otwarty.

Przy próbie zapisu gałąź przesunęła się na `56bcafa743b6fe740315759623d4aba8ca5ded4c` (kolejna partia HA-25; oba zmienione rejestry ponownie porównano: rekordy AZ identyczne). Zapisano punkt kontrolny na nowym rodzicu, bez zmian w wejściach AZ.
