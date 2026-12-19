# LIE-27 — końcowe partie grup 4–5: domknięcie odczytu naprawczego (11.12.2026)

LIE-owner; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex. Blob wejściowy a9722bfa1acf06efffe43bb4338bf4825c5a20be; po pierwszym zapisie 0cc68815352e8f4396046c0f5d613fa783b7d24f (commit 41c2e615fe6e2ebc40b062425138314fe886e60f), po doprecyzowaniu eb4eec192637b71d21129426d8bf198735915fb4 (commit a1b746e59ac226b8961e05cf3dfb9d8465034ec0). Wznowienie raportu repair-04d-05-partial. Zakres wejściowy 4138–5473, końcowy 4138–5565 (1428 wierszy wraz z końcowym pustym). 16 dowodów, w tym 15 z grupy 4 i jeden z grupy 5. Wcześniejszy zakres przed wierszem 4138 bez zmian. 50 lokalnych zastąpień i 10 doprecyzowań w drugim zapisie; liczba zastąpień nie jest liczbą niezależnych defektów. Odczytano poprzednie sześć korekt na aktualnym wejściu: podiloraz, ciąg wag, wektor filtracji, surjekcja, gradacja ideału, reprezentowalność i korekta językowa; nie zmieniono ich strategii matematycznej.

## Pokrycie jednostek

R3 i S3 rozliczono oddzielnie. PASS poniżej oznacza brak nowego defektu w tym odczycie naprawczym, nie odbiór stabilizacyjny ani formalny DG-01.

| Wiersze końcowe | Jednostka | R3 | S3 / korekta |
|---|---|---|---|
| 4138–4152 | Podkategoria ograniczona | PASS | jawny typ morfizmów |
| 4153–4197 | Powiązanie wag całkowitych | PASS | rewalidacja wcześniejszego doprecyzowania indeksów, podilorazu i wag |
| 4199–4263 | Filtracja Verma i składniki | uzupełniono zastosowanie własności uniwersalnej do cyklicznego podmodułu i izomorfizm ilorazu | typ filtracji i rozkładu, indeksy |
| 4265–4435 | Ograniczony moduł projektywny | uzupełniono dobre określenie działań, przynależność prostego modułu do podkategorii | kwantyfikatory podnoszenia, typ Hom, krotność w szeregu składu, działania na ilorazie, reprezentowalność; wcześniejsze korekty zachowane |
| 4437–4477 | Sprzężony moduł i morfizm | uzupełniono domknięcie na działanie i funktorialność morfizmów | jawne dziedziny, przeciwdziedziny, wzór prekompozycji |
| 4478–4554 | Sprzężenie i prostota | uzupełniono naturalność ewaluacji | kwantyfikator X, typ izomorfizmu |
| 4556–4614 | Hom i rozszerzenia | uzupełniono odwrotność konstrukcji z najwyższego wektora oraz zastosowanie własności uniwersalnej do Ux | przestrzeń najwyższej wagi, typ sekcji |
| 4616–4673 | Wzajemność ograniczona | uzupełniono uzasadnienie, że relacja w konstrukcji ilorazu jest podmodułem | ustalenie zeta, typ Hom i strzałek ciągu |
| 4675–4779 | Rozszczepienie w ustalonej długości Weyla | uzupełniono argument krotności jeden przez dokładność przestrzeni wagowych | k, w, rodzina u_j oraz indeksy ilorazów |
| 4781–4853 | Dokładna rezolucja | PASS | zakres C_k, typ strzałek, konwencja zerowej różniczki brzegowej |
| 4855–4885 | Przejście do porządku Bruhata, pokrycia i przedziały | PASS | PASS: relacje i zbiór przedziału jawne |
| 4886–4960 | Zgodność z odbiciem prostym | uzupełniono znak drugiego elementu pary korzeni | indeks prostego odbicia, typ x,y |
| 4962–5056 | Gradacja i cienkość | PASS | jawny typ x,y |
| 5058–5070 | Nasycenie i zamiana w przedziale | PASS | PASS: długości i zamiana w określonym przedziale |
| 5071–5117 | Spójność grafu i łańcuchów | PASS | zbiór wierzchołków, krawędź nieskierowana, kwantyfikacja z |
| 5119–5156 | Normalizacja zanurzeń i współczynników | PASS | ustalenie lambda i rezolucji, typy indeksów i składowych |
| 5157–5181 | Równanie w przedziale | PASS | typ a,w |
| 5183–5210 | Niezerowość krawędzi | PASS | jawny zakres par |
| 5212–5287 | Zgodne znaki BGG | PASS | typ rodzin, indeksy sumy prostej, automorfizm diagonalny i jego zakres |
| 5289–5323 | Niezależność znaków | PASS | ustalenie lambda, zanurzeń i typów obu rodzin oraz b_w |
| 5325–5346 | Kontekst konsekwencji BGG | PASS | PASS: N, lambda, grupa charakterów i stopnie |
| 5347–5403 | Charakterystyka Eulera | PASS | jawne oznaczenie augmentacji |
| 5405–5516 | Działanie pierścienia grupowego, funkcja tworząca i Weyl | uzupełniono domknięcie nośnika i aksjomaty działania | typ funkcji, argumenty F,G i skończony S |
| 5517–5564 | Kostant i związek z CE | PASS | PASS: utrzymano zakres wag i rozróżnienie dokładności od d²=0 |

Kontrola lokalna sformułowań 33 celów odsyłaczy oraz 12 zewnętrznych (patrz raport częściowy). Ponownie potwierdzono zgodność blobów wszystkich siedmiu właścicieli LIE-12,13,14,15,17,18,19 z zapisanym odczytem; nie ponawiano ich dowodów. Zachowano wszystkie wystąpienia label/ref/eqref/atlasref w tej samej kolejności, 56/56 unikatowych etykiet, 50/50 środowisk proof, stos środowisk poprawny, bilans klamer 0 (minimum 0). Nie dodano twierdzeń ani przykładów, nie zmieniono strategii dowodów.

## Stan

Odczyt naprawczy grup 4–5 domknięty w zakresie lokalnej teorii i sformułowań; wraz z repair-01–04c grupy 5/5 i dowody 50/50. Naprawy nie są czystą stabilizacją. Pierwsza i druga stabilizacja 0/2, sceptyczny odbiór 0. Formalne DK-01/DG-01 i E3 nieawansowane. Nie aktywowano szkicu ani nie zmieniono rejestrów produkcyjnych. Pełny resolver, przeszukanie archiwów, CLI, P2, CI/PDF pozostają otwarte. Następnie pierwsza stabilizacja grupy 1/5 według standardu 2+1 na aktualnym blobie, z oddzielną kontrolą R3/S3.
