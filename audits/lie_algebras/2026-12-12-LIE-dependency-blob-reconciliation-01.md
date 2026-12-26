# LIE — uzgodnienie historycznych i aktualnych blobów zależności (12.12.2026)

LIE-owner; przypięta migawka 611fdcb1a147d96119df4680b10a4fc3899671e0, gałąź lie-current-base-integration-2026-12-12. Odczyt AGENTS, standardów, planu, czterech rejestrów i aktualnych list Git katalogów zależności. Porównano rzeczywiste SHA, nie samo pole blob z inwentaryzacji (dla części zewnętrznych rozdziałów jest historyczne).

## Główne wpisy M/E — 19 par

Odtworzono 120 rozbieżnych wpisów najwyższego poziomu dependency_blobs (60 par rozdział–ścieżka, 21 rozdziałów LIE, 19 par SHA, zero brakujących ścieżek). Odczytano oba obiekty każdej pary i wykonano porównanie wierszy; dla zewnętrznych zależności odczytano sformułowania celów atlasref i konteksty w aktualnych rozdziałach 02–05. Dla wcześniejszych napraw LIE-01–08 odczytano osiem raportów R3/S3 z 09 XII (audits/lie_algebras/2026-12-09-LIE-XX-r3-s3-revalidation.md) i uzgodniono dokładne SHA. Dla czterech ostatnich korekt wykorzystano audits/lie_algebras/2026-12-12-LIE-global-consistency-03.md. Poniżej udokumentowane przejścia dla głównych wpisów, nie nowy audyt każdego dowodu.

| Zależność | Historyczny SHA | Aktualny SHA | Korzystające LIE | Liczba M/E | Uzasadnienie |
|---|---|---|---|---:|---|
| LIE-01 (a) | b7c0d58b4fd43c8f4153a76b6f66a038e907389a | 67d72215e00f3b20eb84e56bc9b530651f6e9a57 | 02–08 | 14 | Łańcuch R3/S3 09 XII do 00d7ba9, następnie korekta sumy zbiorów; definicja Cartana, korzenie i konwencja macierzy zachowane. |
| AL-24 | 3a3b3bbe1087228d1bc098a14f8d6689047b4fb2 | 762b0d0d9a6971bb06dd5390654e25878cd33c47 | 02 | 2 | def:lin21-commutant: powiązanie tematyczne w LIE-02:17; ST=TS i grupa odwracalnych bez zmiany. |
| AL-20 | 5c175e72b264b00124b370fb703c6626f6e80abf | 08423a0cff7acb0c97969b704f5000c235640d44 | 02–05 | 8 | thm:lin17-jordan i thm:lin17-nilpotent-jordan: skończony wymiar, rozkład wielomianu minimalnego na czynniki liniowe, konkluzja blokowa zachowane; LIE-03/04/05 używają uogólnionych przestrzeni własnych w skończonym wymiarze, nad ciałem algebraicznie domkniętym; LIE-02 odsyłacz tematyczny. |
| AL-19 | f69eea630279c7d78d4b85dea9e5fe9293f66d22 | 528cc640884dd7e95a0b68fe115e07f1f452dcf8 | 02,04,05 | 6 | def:lin16-invariant: T(W) zawarte w W, nie równość; ograniczenie na W. LIE-02:717 odsyłacz tematyczny; zgodne z użyciem ograniczeń do niezmienniczych przestrzeni w 04/05. |
| AA-09 | ee2571b14268c5b02146afc91da7cea83eb03fa7 | 8942c64cfaeb7bff5570e19f5d1052242afff12d | 03 | 2 | aa:tw:crt-ring: hipoteza parami względnie pierwszych ideałów, surjekcja i jądro bez zmiany; LIE-03:367 stosuje do potęg różnych czynników liniowych. |
| AA-10 | 5fa370873608b7ff6220eb9c90ebb7d2fa6a21bc | e7a13ad6524df53e714e6a92c4d5f7c3aa6e8690 | 03 | 2 | aa:tw:pid-bezout: sformułowanie identyczne; LIE-03:364 stosuje do wielomianów w K[t]. |
| LIE-02 | fcf00aa41c4eb011088e651b45d6ccfa54215125 | 185d0df723aa0fea74bfe9782bbe824f105e7e2c | 03–09 | 14 | Raport 09 XII: definicje, reprezentacje, szeregi, Engel/Lie, doprecyzowania typów i założeń; wcześniejsze odbiory zachowane. |
| AL-10 | ef8d33f7f0434ce0daa74d8d07c01a9da19b6a9f | 4914539f93225e5a5af56eb6e6d122787408a420 | 03 | 2 | def:lin10-tensorowy: wspólne ciało, własność uniwersalna i jednoznaczność identyczne; LIE-03:788 stosuje do dwuliniowego odwzorowania. |
| LIE-03 | 334c2d2d6a020b6157a8b7b0a584ccf5becfe49e | 62c47b460862349d6fae32fa07697839883cb791 | 04–09 | 12 | Raport 09 XII: radykał, forma Killinga, kryteria Cartana i rozkład półprosty; bez zmiany konkluzji używanych wyników. |
| LIE-04 | 3e2a5f60f2b4a3abffeff8e221013125df8563a9 | 60631c157127233a44827c472ed5f17fa94b1344 | 05–09 | 10 | Raport 09 XII: rozkład Jordana, toralność, wagi, korzenie, normalizacja trójek sl2; te same hipotezy i konkluzje. |
| AL-12 | 171edf2ced4448e5c4c00f9c111edaaa930e51bc | b54051914767b60af4d130374d73bcf0132fc5c7 | 05 | 2 | ch:lin12-euklidesowe-unitarne: odsyłacz tematyczny LIE-05:136; K=R lub C, konwencja formy i kontekst zachowane. |
| LIE-05 | 7316c39e9fb5d1f93f24a03157fad02509676d0c | b5b68e3ded6467214fa4012decc77bc2fb960f02 | 06–08 | 6 | Raport 09 XII: R3 bez defektu, 13 uzupełnień S3; reprezentacje sl2, ciągi korzeniowe i realizacja bez zmiany tezy. |
| LIE-06 | ee6d0d9bab3a6159adfc713b98807fda5e1731a3 | 503dadfefe755b62e34237a834c4329ce44ce1f1 | 07–08 | 4 | Raport 09 XII: baza, wysokość, rozkład trójkątny, generatory, konieczne relacje Serre'a; konwencja macierzy i stopni zachowana. |
| LIE-07 | a8dbca79570b44f821b61bdb22aeb4be0500eb20 | 43dbbf00fe7400f236690ebd5f09f913117a61dd | 08 | 2 | Raport 09 XII: prezentacja Serre'a, realizacja rzeczywista, skończony typ i klasyfikacja; zachowane surjektywność i wymiar. |
| LIE-08 | c99722dfcdc570c0ab5cd510a81f5022ef14cf40 | 374bf68e02057b1321b87316cf4a984f684ec71d | 09 | 2 | Raport 09 XII: topologia Zariskiego, sprzężoność podalgebr toralnych i klasyfikacja; kompletność bez zmiany używanych tez. |
| LIE-01 (b) | 00d7ba943406312085218c36b25ec1664bbd7e42 | 67d72215e00f3b20eb84e56bc9b530651f6e9a57 | 10,14,16,25–27 | 12 | Dokładna zmiana dwóch wierszy: suma zbiorów hiperpłaszczyzn; bez wpływu matematycznego. |
| LIE-11 | ab1b8c40a567909761e6b49e047a42855256b172 | d857b0f34f2259558fa5a276860abfcf42b1d6c9 | 12,13,15,19,20,27 | 12 | Wstawiono wyłącznie 16 wierszy wyjaśnienia C=8 C_kappa; definicja i pozostałe twierdzenia bez zmian. Partia 3 globalnego audytu. |
| LIE-18 | 47ff1fb6b1085edadd1e1f0cb5ef1ef5d5632cc0 | fe366bde780acb9b448878e23cdd3d9ea81e81a4 | 21,24,27 | 6 | Jeden wiersz: algebry z gradacją i jedynką, ta sama teza PBW. |
| LIE-25 | 45206999fc0467563a087f220a2477f1e446fbfc | 58218f1317b6a8fbbb79b113be6a83e4b5675c12 | 26 | 2 | Partia 3: odwracalne przemianowanie Delta na Phi_A i symboli pochodnych; LIE-26 nie stosuje starego oznaczenia w tym sensie. |

19/19 par zidentyfikowanych i porównanych; 12 par wewnętrznych z przypiętymi raportami lokalnej rewalidacji, 7 zewnętrznych z porównaniem wskazanych celów i kontekstów. Nie stwierdzono zmiany wymagającej ponownego pełnego E3/DG-01 w tym zakresie. Nie jest to dowód kompletności wszystkich niejawnych zastosowań; nie przepisano historycznych dependency_blobs ani statusów.

## Nowa kolejka: zagnieżdżone dowody

Rekurencyjny odczyt wszystkich pól dependency_blobs, również w clean_audit_evidence i innych podstrukturach, ujawnił 526 rozbieżnych wpisów zagnieżdżonych; 396 odnosi się do już powyżej ujętych par, 130 do 17 dodatkowych par. Razem z głównymi polami 646 wpisów i 36 unikatowych par. Zero brakujących ścieżek. Dodatkowe pary do uzgodnienia (pełne SHA):
 
| Zależność | Historyczny | Aktualny |
|---|---|---|
| LIE-10 | 6acaf291bdbf941ce699c1afdfc920d43e271e8f | ba24aacd34a301ce76f45326ed11d919de9ccfc0 |
| LIE-11 | 3a92b587b657eb784db0c6d2c47bf63244fa4994 | d857b0f34f2259558fa5a276860abfcf42b1d6c9 |
| LIE-12 | 9bc75d67cb910f72920df49aa20a638275be8075 | a24b2346d4fae23fcdaf43fe482e648879d18fd8 |
| LIE-13 | dec2c032ad114e5119a1e1f56224bc9791876515 | 653bbfe44bf94eef0b3b7ee58966299bd65cd550 |
| LIE-15 | d6d882df0d94dba70ce6d55a0580a25b9aef8e10 | d555ac2fb37960dbf59f6f3cfd44ea06c16199e4 |
| LIE-16 | 9793ceb246e39d2fc84d3871cc2bfc6ab328acb6 | 3fa7ed4af9e4bc3971cb9cb6cd8e4f3e7ffde9c1 |
| LIE-17 | e568b6d885c1c6ec65603f7f79d3b70ffd549618 | c4788f99200d8445c94e7643fc3a7dea81081744 |
| AL-10 | f85a9195b0ac27177a3a4b3bb1a003cd969b7b8d | 4914539f93225e5a5af56eb6e6d122787408a420 |
| AT-03 | 4fe69a4bc445672fa8591f1b0e5fe16f7b1 | 0d9e32a21c87f5f4e3d8f76cef84a17d073f427b |
| LIE-24 (historyczny szkic) | 3734c30e487ae00a694d1b50faf1248debc34ab4 | 63d15689a17d55614612679eaccabff6ec6083e2 |
| LIE-02 | 98ad29e456a50565615d318245de4735151ca760 | 185d0df723aa0fea74bfe9782bbe824f105e7e2c |
| LIE-05 | b65d87c07483a37724a0d43bec925a797496cb0f | b5b68e3ded6467214fa4012decc77bc2fb960f02 |
| LIE-06 | 9a3c6da0713be0cad3f5a0b2f4ac2997c261c6fb | 503dadfefe755b62e34237a834c4329ce44ce1f1 |
| LIE-12 | c9685c4eb2db414904ff47174ca616fe0172ea20 | a24b2346d4fae23fcdaf43fe482e648879d18fd8 |
| LIE-17 | 02c558c6f468eb4b15291f7868cfd64b7b8b5bed | c4788f99200d8445c94e7643fc3a7dea81081744 |
| AL-11 | ff1ca39cbd4b715c610635abe9ed8768206656d4 | 569958d13750da3a2c9b71d2fb2a898e44127988 |
| AA-18 | be03b5ffdaef6e8833da46e147799df82b0c322c | e7569717f17b0b5c40307406b5f783a444989aa4 |

Należy zachować historyczne wpisy clean_audit_evidence i rozliczyć te dodatkowe przejścia, w szczególności nie utożsamiać historycznej ścieżki szkicu z aktywnym rozdziałem bez dowodu migracji. Następnie uzgodnić aktualne wskazania dowodów w istniejących rejestrach z zachowaniem historii, dedykowany CI/PDF LIE, resolver produkcyjny i centralne blokady. Nie zmieniono TeX, M/E, rejestru kanonicznego, ITER6 ani formalnych odbiorów. Nie ponawiano E3, DG-01 ani stabilizacji. Globalny PASS otwarty.
