# AM2-17–20 — lokalna rewalidacja DK-01, część 4 (12.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Plan wejściowy 386e5e79435aa69bf37bcafaa7c279671b7b0b4d; AGENTS.md c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1. Raport diagnostyczny AM2-20 49a203b3d1598cbe70981b9f0c9afb46260d3731. Historyczny odbiór: AM2-17-20-uzgodnienie-jednostek-i-zaleznosci-2026-12-04.md (13/13 dowodów, 6/6 przykładów). Blob diagnostyczny fc5e8de55ae8e72efedf147d38cd1b0910c34988, wejściowy naprawczy 5a099ad7e75c8f845a55ca9519480994f6c54e95, końcowy 143531a9e67d455726f1647c4b9876e46f5cc620, commit 11f933a3ebd5be06f1f965766a618cf058d7f605. Odczytano aktualne źródło 1–980 i po zapisie zmienione fragmenty, bez ponawiania historycznego E3/DG-01 i rachunków. 20 lokalnych operacji. Numeracja tabeli według raportu diagnostycznego.

| Zakres | R3 | S3 | Kontrola |
|---|---|---|---|
| 20–31 | PASS | PASS | r>0, kula i kwantyfikacja ścisłości; globalne ekstrema |
| 32–42 | PASS | PASS | typ zera i oddzielny warunek istnienia drugiej pochodnej także dla maksimum |
| 43–57 | PASS | PASS | przekrój γ dla h≠0, jednostronne ilorazy i h=0 |
| 58–73 | PASS | PASS | Peano dla przyrostu th, reszta skalarna, zastosowanie do −f |
| 74–87 | PASS | PASS | B, q, określoność i przypadek przestrzeni zerowej |
| 88–105 | PASS | PASS | c, κ,r oraz jawne typy pochodnych; oba znaki i odwrotność |
| 106–138 | PASS | PASS | reszta na U−p, kula, h=0, stałe c/4 i 2κ |
| 139–147 | PASS | PASS | q i otoczenie V, definicja punktu siodłowego |
| 148–163 | PASS | PASS | u,v niezerowe, t i granice o przeciwnych znakach |
| 164–187 | PASS | PASS | wymiar dodatni, sfera, minimum c i jednorodność |
| 188–214 | PASS | PASS | H=ℓ², e_n, dodatnia niejednostajna określoność i ciąg x^(n) |
| 215–232 | PASS | PASS | n przed E, norma euklidesowa, macierz Hessego i forma |
| 233–246 | PASS | PASS | a,b,c, Δ oraz punkt stacjonarny |
| 247–267 | PASS | PASS | uzupełnienie kwadratu tylko dla a≠0, przypadek a=0, b≠0 |
| 268–303 | PASS | PASS | jedyny suwak wybierający 289 par zgodnie z listingiem; klasyfikacja i degeneracja |
| 304–325 | PASS | PASS | typy f_+,f_−,f_0 oraz grad i H, ścisłość minimum |
| 326–358 | PASS | PASS | podpis dwóch wykresów i obszar; bez wykonania grafiki |
| 359–381 | PASS | PASS | m, symetria, niezerowy składnik Taylora, warunki obu znaków |
| 382–393 | PASS | PASS | R:U−p→R, oszacowanie Peana, h=0 |
| 394–405 | PASS | PASS | u,v i t>0, granice ilorazów |
| 405–425 | PASS | PASS | polaryzacja, nieparzystość, zwartość sfery i minimum c |
| 426–466 | PASS | PASS | dziedziny f i γ, kierunek, krzywa i zależność promienia |
| 467–535 | PASS | PASS | jawne dziedziny krzywych R³, obszary i skale; listing bez zmian |
| 551–558 | PASS | PASS | przekrój [0,1]→R i równoważność |
| 559–568 | PASS | PASS | minimum lokalne w topologii względnej, zbiór minimizatorów |
| 569–584 | PASS | PASS | z_t∈C, granica, wspólne minimum i ścisłość |
| 585–598 | PASS | PASS | Df:U→L(E,R), warunki dla wszystkich par |
| 599–636 | PASS | PASS | I otwarty przedział, φ, pochodna i ścisła monotoniczność |
| 637–654 | PASS | PASS | p∈U, zerowy funkcjonał i minimalność globalna |
| 655–667 | PASS | PASS | typ D²f i nierówności dla x,h |
| 668–688 | PASS | PASS | przekrój i dwie pochodne, h=0, odcinek [0,1] |
| 689–703 | PASS | PASS | q(s)=s⁴ i ściśle rosnąca pochodna, typ H |
| 719–732 | PASS | PASS | Hilbert i tożsamość kwadratu normy, bez użycia w ogólnym Banachu |
| 733–751 | PASS | PASS | Df i D²f, μ i warunki dla par |
| 752–759 | PASS | PASS | v=y−x, iloraz i granica jednostronna |
| 760–784 | PASS | PASS | I,φ,ψ, parametry i przypadek x=y |
| 785–813 | PASS | PASS | iterowana pochodna w normie operatorowej, AM1-26 i ψ'' |
| 825–836 | PASS | PASS | dolne oszacowanie kwadratowe, skończoność infimum |
| 836–862 | PASS | PASS | ciąg minimalizujący, μ/8, Cauchy, granica w E |
| 863–875 | PASS | PASS | f:(0,1)→R i nieosiągnięty kres dolny |
| 876–895 | PASS | PASS | C domknięty w normie, U, Df(p), nierówność wariacyjna |
| 896–923 | PASS | PASS | m≤f(x₀), zupełność i domkniętość, ciągłość w p |
| 924–939 | PASS | PASS | iloraz jednostronny i wystarczalność z nierówności stycznej |
| 940–953 | PASS | PASS | f:R→R, p=0, Df(0)h=2h |
| 954–964 | PASS | PASS | H z iloczynem skalarnym, A samosprzężony, b i μ |
| 964–994 | PASS | PASS | jawny operator H→L(H,R), druga pochodna i Ap=b |

Zachowano sekwencje label/ref/eqref/atlasref, begin/end, bloki TikZ i listingów. 41/41 lokalnych ref/eqref (22 różne cele) i 8/8 atlasref (7 różnych celów) istnieją w aktualnych źródłach. Odczytano sformułowania AM2-17/18, AM1-26, FSG-04 i RTPC-18, zgodność hipotez zachowana. Bloby: AM2-01 d59f49a4be995e49ad0414898c1f0ba57d5d4f52, AM2-15 50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac, AM2-16 8616b2a5f08b3069255c4002af7d06c8ef7041bf, AM2-17 a3438196ae2da3c2fdefa338a5742c3b6cfb962f, AM2-18 2b379ccb347a4134b74dba32e96bb8d3051a77ab, AM1-26 f4be2e21d3aecda1f3c0564a80a91ed0d1fa39fd, RTPC-18 44acc2d775ceb867b197cd140b1cb2be25278cc7, FSG-04 c5e35c3b37605a7eb8867629b222ecd0e278f408. Nie jest to produkcyjny resolver. Kompilacji i kodu nie wykonywano.

Partia: 39+20+92+46=197/197 zgłoszeń lokalnie potwierdzonych. Kampania: 542/1377 naprawy i lokalna rewalidacja, diagnostyka 40/40, CI/PDF 16/40 na wcześniejszych wejściach. Rejestry M/E i aktualne CI/PDF wymagają uzgodnienia, formalne statusy bez awansu.
