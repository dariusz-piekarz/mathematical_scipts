# LIE-06 — przegląd materiałowy i audyt naprawczy (08.12.2026)

Odczyt 2ffd3efa457580540623fd5a37a689ad08fb87ab, wejściowy blob 9a3c6da0713be0cad3f5a0b2f4ac2997c261c6fb. Odczytano sześć raportów AA-61 I–VI. Bezpośrednie porównanie z odebranym blobem 76c35df11718f562aa5a6cf121c7e0d4fdb9dcc0: identyczne źródło poza komentarzem, 7/7 dowodów i 1/1 przykładów. Raporty III–IV potwierdzają 2/2; V zmiany składu, VI CI 132/132, historyczny PDF obejrzany. Dwa historyczne zestawy regresji: modele A,C oraz niezależny model G2; nie ponawiano rachunków.

Zakres bez rozszerzenia: baza prostych korzeni, wysokości, rozkład trójkątny, generatory, konieczne relacje Serre'a, składowe proste i przykład sl3. Nie utożsamia się warunków koniecznych z prezentacją.

Audyt naprawczy:
- Dowód 1: całkowity wyznacznik i przeniesienie równości do K poprawne; zastąpiono AA-60 rzeczywistym odsyłaczem, wskazano niezdegenerowanie formy na h.
- Dowód 2: dodatni iloczyn w modelu rzeczywistym, znak b=p-q, n_i>0 i redukowanie wykluczają proporcjonalność. Bez zmian.
- Dowód 3: filtracja wysokości i szereg pochodny poprawne; dodano odsyłacze do reguły wagowej, rozkładu i rozpinania h*. 
- Dowód 4: indukcja wysokości i niezerowość nawiasu poprawne; doprecyzowano zmianę bazy na -Delta. Przed twierdzeniem wskazano jednowymiarowość dla jednoznaczności f_i.
- Dowód 5: p=0, q=-a_ij; przypadek a_ij=0 oznacza zerowanie pierwszej potęgi i niezerowy generator. Zamieniono historyczne odwołanie AA-56 na aktualne twierdzenie i podano regułę wagową.
- Dowód 6: element rozdziela wszystkie wagi (skończona suma mnogościowa hiperpłaszczyzn), projekcje zachowują ideał; doprecyzowano przypadek g=0 i wagi zero.
- Dowód 7: sprawdzono dowód twierdzenia root-cartan w LIE-01 (korzenie w pojedynczej składowej dzięki odbiciom prostym), wzór nawiasu przeciwnych korzeni i niezdegenerowane parowanie w LIE-04. Dodano jawne odsyłacze do rozpinania h*, parowania i kryterium spójności. Zejście i propagacja nie wychodzą poza składową.
- Przykład: zachowany identycznie; zgodność z normalizacją sl3 z LIE-04, bez powtórzenia historycznych testów.

Wprowadzono 14 lokalnych zmian, w tym aktualizację wprowadzenia; żadna teza niezmieniona. Blob ee6d0d9bab3a6159adfc713b98807fda5e1731a3. Identyczne dowody względem wejścia: 2; zmienione: 1, 3, 4, 5, 6, 7; przykład zachowany. 10/10 etykiet zachowanych, 20/20 różnych celów LaTeX jednoznacznych w LIE-01–06; środowiska zrównoważone. Zależności: LIE-01 b7c0d58b4fd43c8f4153a76b6f66a038e907389a; LIE-02 fcf00aa41c4eb011088e651b45d6ccfa54215125; LIE-03 334c2d2d6a020b6157a8b7b0a584ccf5becfe49e; LIE-04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; LIE-05 7316c39e9fb5d1f93f24a03157fad02509676d0c.

LIE-04 manifest CI 48086933183 PASS; kompilacja 48087185292 i bramka 48087184951 queued. LIE-05 manifest 48090153287 i bramka 48090153294 queued; brak odebranego PDF obu rozdziałów. Nie zlecano dodatkowych przebiegów ręcznie. Przydział 04 formalnie otwarty. Manifest LIE-06 otwarty, stabilizacja 0/2+1 zmienionych dowodów, uzgodnienie zachowanego dowodu i przykładu otwarte. Formalne E3/DG-01 nie nadawane.
