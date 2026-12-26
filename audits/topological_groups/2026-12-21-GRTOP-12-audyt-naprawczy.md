# GRTOP-12 — audyt naprawczy, 21.12.2026

Badane źródło: `drafts/pl/topological_groups/12-struktura-grup-lokalnie-zwartych.tex`, blob `cf5752d5ae7b98c40c8e7f20eebbedcbd706ed3c`, commit `6308020d0a6a4f502ef9be965add4783874199bc`. Plan `bf7e813fb95b76a0bd0b10e21f9d33b1bda0f6c7`, AGENTS `b647f146624ff4ee1249735e27ee5bee174649d7`. Rozdział pozostaje szkicem na osobnej gałęzi.

## Zakres i właściciele

GRTOP-03 `4e23f9bdb3d54cdc9faf96a3e7ab1a1bf0ac8fd4`: otwartość odwzorowania ilorazowego. GRTOP-04 `66a826e0626036ef94ae1ddc703dbf2f51a4c6c1`: lokalna zwartość domkniętych podgrup i przestrzeni warstw, zwartość z warstw, składowa jedynki i całkowita niespójność ilorazu. GRTOP-06 `b4661b57b54d2a2c0a6b2256271f671b38bab422`: van Dantzig i opis przecięcia otwartych podgrup. GRTOP-08 `7c16f92e098530e2d74fdddf030309d66e916c64`: rozszczepienie i iloczyny półproste. GRTOP-10 `c563307546a80c8da4c70f8b2af9d8892fda526b`: krótkie wprowadzenie do generowania zwartego w przypadku abelowym oraz twierdzenie o otwartej podgrupie postaci R^n×C. Własny zakres 12: skierowana unia i przeliczalny rosnący ciąg otwartych podgrup generowanych przez zwarte zbiory, kryterium dla rozszerzeń, redukcja w przypadku ogólnym i świadectwo braku rozszczepienia. Nie powtarzać wyników 04 i 06 jako nowych.

## Przegląd jednostek

- Definicja generowania, w. 13–24: generowanie algebraiczne, a nie gęstość. Symetryzacja i dodanie jedynki zachowują zwartość, także przy pustym początkowym zbiorze w grupie trywialnej. Zbiory potęg zawierają się kolejno.
- Stwierdzenie o otwartych podgrupach, w. 26–49: podgrupa zawierająca otwarte otoczenie jest otwartą unią przesunięć; domkniętość wynika z dopełnienia przez warstwy. Skierowanie wynika z połączenia dwóch zwartych zbiorów generatorów. Nie użyto przemienności. Dla grupy spójnej podgrupa otwarta zawiera jedynkę, więc jest całą grupą.
- Wniosek o σ-zwartości, w. 54–71: pokrycie zwarte rekurencyjnie włącza się w rosnące podgrupy. W drugą stronę obrazy zwartych skończonych produktów przez mnożenie są zwarte, a przeliczalna unia przeliczalnych unii jest przeliczalna. Zgodne również dla grupy zwartej i trywialnej.
- Przykład D, w. 73–86: ograniczenie nośnika do pierwszych n współrzędnych daje skończoną podgrupę. Skończenie wiele generatorów ma łącznie skończony nośnik, więc nie daje kolejnej współrzędnej. Lokalna zwartość wynika wprost z topologii dyskretnej; warto oznajmić ją przy konkluzji przykładu.
- Rozszerzenia, w. 90–121: konstrukcja zwartego B podnoszącego K_Q przez skończone podpokrycie nie zakłada istnienia ciągłej sekcji. Jeżeli q(H)=Q i N⊆H, to h⁻¹g∈N⊆H daje g∈H. Wystarcza domknięta normalność; zwartość jądra nie jest używana w tym twierdzeniu.
- Redukcja, w. 125–164: wszystkie trzy implikacje poprawne. Spójność G° daje jego generowanie przez zbiór zwarty. Przeciwobrazy zwartych otwartych U są otwarte, a ograniczenie q pozostaje otwarte (przy otwartej dziedzinie) i ma jądro G°. Zwartość przeciwobrazu wymaga dodatkowo zwartości G°. W drugą stronę użyto domkniętości i spójności, nie błędnej implikacji „zwarty iloraz ⇒ zwarta grupa”.
- Przykład macierzowy, w. 173–201: G zawiera jednostkę; T zachowuje się przez sprzężenie J, a J²=−I₂. Rozłączne warstwy zwarte są otwarte i domknięte w G. Spójne T jest dokładnie składową jedynki, a iloraz mający dwie otwarte warstwy jest dyskretny. Obliczenie kwadratu Jt poprawne; brak nawet algebraicznej sekcji homomorficznej. Ostatnie porównanie z teorią Liego nie stawia nowej tezy strukturalnej wymagającej dowodu.

## Do poprawy

1. **Odsyłacze i rozliczenie wcześniejszego materiału.** Przy redukcji wskazać osobno GRTOP-04 `grtop:thm:zwartosc-warstwy` (lokalna zwartość obu grup) i `grtop:cor:iloraz-skladowa` (całkowita niespójność ilorazu). Przy podnoszeniu zbioru K_Q powołać `grtop:thm:grupa-ilorazowa` (otwartość q). Nazwać definicję i pierwszy krok przypomnieniem przypadku użytego w 10, a opis przecięcia z 06 wykorzystać jako odsyłacz lub wskazać wprost, że tu zawężamy do przeciwobrazów zwartych otwartych podgrup Q.
2. **Jawne warunki i typy.** W rozszerzeniu zastrzec topologię podprzestrzeni na N oraz jawną równoważność izomorfizmu topologicznego q⁻¹(U)/G°→U; w przykładzie macierzowym nazwać otwarte warstwy i dyskretną topologię C₂ oraz krótko wskazać, że odwrotność Jt wraca do JT na mocy J⁻¹=−J. Stosować nazwę „sekcja homomorficzna”, zgodnie z GRTOP-08.
3. **Granica twierdzenia.** Usunąć gołą uwagę o niedziedziczeniu generowania przez domknięte podgrupy albo zapisać tylko, czego twierdzenie nie orzeka o N. Nie dodawać osobnego kontrprzykładu bez potrzeby. W przykładzie D podkreślić, że rozróżnienie występuje już w lokalnie zwartej grupie dyskretnej.

Brak nowej błędnej tezy lub brakującej istotnej hipotezy. Trzy grupy doprecyzowań przed wspólnym E3/DG-01. TeX, master, manifesty i ITER6 bez zmian; nie nadano statusów formalnych.
