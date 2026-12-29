# RP2 — globalny audyt spójności przed odbiorem produkcyjnym
29 XII 2026. Źródła audytowane indywidualnie, 20 rozdziałów i wprowadzenie. Poniższe dokładne bloby były podstawą dowodów i kontroli jednostkowych.

## Wyniki
- 692 jednostki formalne, 381 dowodów, 142 przykłady i kontrprzykłady. 277 etykiet Reader.
- 530/530 odsyłaczy Reader (462 wewnętrzne, 68 zewnętrzne), 491/491 fizycznych odsyłaczy LaTeX (30 XR); 39 zewnętrznych właścicieli. Unikalne etykiety, brak nierozwiązanych celów.
- Kolejność mastera i katalogu: P2-00–20. Manifest 21 źródeł, bez pustych rozdziałów.
- Przyszłe odwołania do P2-02/06/12/13/14 dotyczą zapowiedzi i rozwinięć. Jedyny ścisły odsyłacz do późniejszego dowodu to P2-11 do tw. o ograniczonym próbkowaniu opcjonalnym w P2-12, dla podmartyngału. Dowód w P2-12 używa tw. o próbkowaniu martyngałów P2-03, dyskretnego próbkowania P1 i lematu o odwrotnych podmartyngałach, nie tw. o zatrzymywaniu P2-11. Brak cyklu dowodowego; wzmianka zwrotna P2-12 jest uwagą o zastosowaniu.
- Kolejność nowych rozdziałów: P2-15 (Skorochod) → P2-16 (Donsker i proces empiryczny); P2-17 (ergodyczność) → P2-18 (Harris) → P2-19 (Feller). P2-20 rozwija P2-03/11–14 i FA-14–16, bez założenia ogólnej całki stochastycznej z RP3.
- DG-01/E3/S3/R3 z przeprowadzonych audytów jednostkowych, zgodność terminologii, integralne hipotezy i lokalizacje, całki z dziedzinami i miarami/całkownikami. Nie powtarzano dowodów niezmienionych; zweryfikowano zgodność blobów wszystkich 21 raportów.
- Przegrupowanie katalogu i mastera nie zmienia źródeł rozdziałów ani ich numeracji. Odbiór produkcyjny CI/PDF jest oddzielnym etapem, nie wnioskiem z powyższych kontroli.

## Źródła rozdziałów
| ID | Blob | Dowody | Przykłady |
|---|---|---:|---:|
| P2-00 | `d60cad278fcf4390565d2b26e5d07671b4e5059c` | 0 | 0 |
| P2-01 | `2997ce49c040ed9dcfbb10fd0603e3285061c8c2` | 12 | 11 |
| P2-02 | `3a246c8a346560457345d1fb3b8ce6c8c5587f43` | 7 | 6 |
| P2-03 | `a28e0ed2d0063efc1b39ca5393562ea2a0984488` | 21 | 6 |
| P2-04 | `af5eef12e78621a6fe25f2aed302a93fa02f6bf2` | 22 | 7 |
| P2-05 | `9abbfcfe0f86d41760390c30d27ee02135b8a618` | 22 | 15 |
| P2-06 | `f622c457da888cc8feb6ee8ea2ef3a5c10019178` | 17 | 9 |
| P2-07 | `b2c6ba7284bce16f471c18babe8eaf200064082b` | 24 | 10 |
| P2-08 | `43f107d1488b6a5092b2106a1705fad7b8294ac9` | 20 | 9 |
| P2-09 | `7b53146482f89dd2e598dc67fb2b07a3731b543d` | 24 | 9 |
| P2-10 | `524053b980e81bacba8cb2ef922b7f11e0bf0c53` | 29 | 9 |
| P2-11 | `83f9a2ca2b58bd9f8cc3aefee25c3c789be92b48` | 20 | 8 |
| P2-12 | `2f4d6447fffe6dec6011c128374de8a9710862b9` | 22 | 6 |
| P2-13 | `50b68b6d7d8afd6ef7c0bf2f44699a4f864218b6` | 25 | 4 |
| P2-14 | `6710c9e48d30e31eb7485acbc8247c08ebb88b6f` | 28 | 8 |
| P2-15 | `9522824329632b8bcdca29f6de7f53087af0f47c` | 17 | 7 |
| P2-16 | `58f52dfb4d331f66ba4e74036e41a304022cd4ee` | 14 | 3 |
| P2-17 | `bae4c4592a031499388e548b59d5e6bd6d26a45c` | 18 | 6 |
| P2-18 | `45005fbbbbf25aaadd5e6f5c299a42f12038bda0` | 15 | 3 |
| P2-19 | `84d32eb498e4912b0a9a385c414763c331576f68` | 12 | 4 |
| P2-20 | `fdd08d9f5d001b93105a64e1254e2c019e7bc8c6` | 12 | 2 |

## Właściciele zewnętrzni
| ID | Blob |
|---|---|
| AM2-19 | `c016a7c4af92e562c6342eb07da4f1d85dc66d78` |
| AZ1-08 | `364977f823fb630b0b4527625b960e003c1d8ba8` |
| FA-13 | `a7a7995128d8fe9a2d9af47ca2453f3545760a3d` |
| FA-14 | `a9e47ff83907b9972701ba759cdef430adc833b9` |
| FA-15 | `e6e04da4b49e56f40b5151ff2019d49178571a98` |
| FA-16 | `07a49f9ee16c395231552dfc15b07baafbfbf85c` |
| GT-10 | `72777a31b545c17a1307afd6edaf63b4c7b4f283` |
| GT-17 | `e635a6f9edb2ebc0030e5a65997474b425648d0f` |
| HA-03 | `fd2de268aee143ba1b40c85a2b55d0b57807f1f1` |
| HA-25 | `bfe8ef7f9b149f698770a18146f8c004ea652919` |
| ME-03 | `e48452e7145eaeb1b17745bb92e2ad590cfc657e` |
| ME-20 | `d99c0a234b78c65477587b9043a67a012b19db11` |
| ME-21 | `9f219d4462f70a91f8f366b125c2c8ff21ea5954` |
| ME-22 | `3c58cff0b475c68c09d68aa9ddae2329639a6d7e` |
| OP-06 | `58e3daebc5e72156b4c5dcaed0331ffeb5b1795d` |
| OP-14 | `74d3701503c238394121572c240ce714b62f8dad` |
| OP-17 | `d03ff5c2d7309785b9589914806f32ad59757f00` |
| P1-02 | `c9944675d157910b303ecfcd7b48077ca4413f31` |
| P1-05 | `1d8642ad50eb4f070c4c414e52ddd8b78040fb70` |
| P1-06 | `9bbe6c82672ad239c9fa75da4fc2f2d9efc8b1dc` |
| P1-07 | `cbb20fa4693b850523602ec808a320b29bb0bd09` |
| P1-09 | `c3b22b4b9acbb53b4cc8f2c2559cb32a31a470a2` |
| P1-12 | `c953802d5a1e8596bda68f7b4296b31aa3f86076` |
| P1-15 | `d5e8bf6b64481f6ea5e229518c02581f7f6766d3` |
| P1-16 | `6fd0bc139906b9b5caef018941adcc3cf5b7f223` |
| P1-18 | `56bcf77ae40e48c5fd349c24f2a53f865947fc10` |
| P1-19 | `2eae6d7bcd374412e6a8eb6dfbe9a313dde943a9` |
| P1-20 | `aa9757029ad8751bc1266289ebf19823a06a7ea6` |
| P3-01 | `65c52381cea90e24ec0d23ca79803f6ad13958b8` |
| P3-02 | `7630091d11d50ac27097945eaf7cd776f1b91963` |
| P3-03 | `6538109974231d2549acfdbcbdf4c811359f5941` |
| P3-11 | `f81cb8cab8b7dd8a5d57c9603fb96e2154f37d12` |
| P3-12 | `045517280050175a1fcc082055e21e9ae97ed25d` |
| P3-15 | `1d747185508e106058f4a2538f48076e64da87ab` |
| P4-14 | `b9f3888a9642db1c5355182cf5e785f656970120` |
| P4-16 | `a670a2896c6804f1608299254a4fb50e9e7cf28c` |
| P4-18 | `aadfd0828cafe9f0ece63df18fd74d0b5ca3bf95` |
| P4-23 | `fdacba438e77cca2f430cb1937a3d75a6690a621` |
| P4-24 | `e9fd639b185baab21c842793ccceb3bdceb13afe` |

Korekta składu RP2-08: rysunek i podpis połączone w minipage; identyczna treść i odsyłacze, nowy blob w tabeli.

Korekta standardów RP2-09: Termin „przypisanie punktu S_n do kolejnego przedziału” dokładnie określa konwencję prawostronnie ciągłych schodków, bez mylącego „włączenia”.

Korekta standardów RP2-15: W ostatnim przejściu granicznym jawnie dopisano S, zmienną x i miarę dρ(x), zgodnie z poprzednią nierównością dla tej samej całki.

Korekta standardów RP2-16: W trzech miejscach użyto „odwzorowanie inkluzji” zamiast „włożenie”; jest to kanoniczne C₁→D₁, ciągłe dzięki d₀(f,g)≤||f−g||∞.

Korekta standardów RP2-18: „Z uwzględnieniem ich długości” precyzyjniej opisuje niezależność pełnych cykli regeneracyjnych wraz z długościami.

Korekta składu RP2-01: Schemat losowego wyniku i trajektorii oraz podpis na następnej stronie (strony PDF 10–11) połączono we wspólnym minipage.

Korekta składu RP2-13: Dwa powiązane wykresy: trajektoria i suma kwadratów wraz ze wspólnym podpisem (strony PDF 197–198) połączono we wspólnym minipage.
