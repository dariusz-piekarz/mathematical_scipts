# LIE-10 — sceptyczne domknięcie merytoryczne (08.12.2026)

Odczyt przypięty do 9bfd853d179158a5b21a49e9ed46e3df0d7333a8; źródło chapters/pl/lie_algebras/10-reprezentacje-wagi-najwyzsze.tex, blob 6acaf291bdbf941ce699c1afdfc920d43e271e8f, bez zmian. Aktywny przydział LIE-owner potwierdzony. Standardy i rejestry odczytane. Różnica względem ostatniego zapisu: centralny raport AA-05–08, bez wpływu na LIE.

## Odrębny sceptyczny odbiór dowodu 2

aa:tw:lie-weight-reflection — PASS 2+1.

- Sprawdzono ryzyko nieuprawnionego utożsamienia K z R. Wszystkie operatory na V i funkcjonały na h są nad K; model rzeczywisty służy wyłącznie identyfikacji permutacji korzeni. LIE-05 zapewnia zgodność współczynników odbić i zachowanie zbioru korzeni, LIE-01 generowanie grupy przez odbicia proste, LIE-06 rozpinanie h* przez korzenie proste. Żaden etap nie wymaga porządku na K ani zanurzenia K w R.
- Próba znalezienia ukrytej potrzeby pełnej redukowalności g: W_eta jest niezmiennicza względem trójki, ponieważ komutatory z t w ker(alpha_i) są zerowe. Ograniczenie do trójki jest reprezentacją sl2 na skończenie wymiarowej przestrzeni nad algebraicznie domkniętym K charakterystyki zero. Stosuje się wyłącznie wcześniejsze twierdzenie o pełnej redukowalności sl2, bez odwołania do późniejszej teorii reprezentacji g. Nie zakłada się, że W_eta jest g-podmodułem.
- Sprawdzono przypadek dowolnego lambda, także niebędącego wagą. W_eta=0 daje oba wymiary zerowe. Gdy W_eta niezerowe, każda krotność a i -a jest równa na każdym L(m), również dla wartości spoza widma i a=0. Rozkład h=Kh_i⊕ker(alpha_i) pozwala odtworzyć funkcjonał z jego dwóch składowych, dlatego właściwe przestrzenie własne h_i to dokładnie V_lambda i V_(s_i lambda). Nie ma założenia, że obie przestrzenie są niezerowe. Przypadek V=0 objęty.
- Sprawdzono ryzyko, że zgodność generatorów na korzeniach nie wystarczy do identyfikacji grup. s_i są K-liniowymi inwolucjami; ich odwrotności nie wymagają dodatkowych generatorów. Działania obu grup na odpowiadających sobie skończonych zbiorach korzeni są wierne, gdyż korzenie rozpinają właściwe przestrzenie. Homomorfizmy do grup permutacji mają po identyfikacji zbiorów dokładnie te same obrazy, generowane przez odpowiadające sobie permutacje. To uzasadnia izomorfizm grup, bez dodatkowego założenia o relacjach Coxetera. Iteracja równości wymiarów daje niezmienniczość wag i ich krotności.
- R3 PASS: wszystkie hipotezy stosowanych wyników, konstrukcja ograniczenia, inwolucje, przypadki zerowe i konkluzje kompletne. S3 PASS: jawne struktury, dziedzina i przeciwdziedzina s_i, zakres i, lambda, eta, W_eta i a, rozróżnienie modeli. Terminologia i odsyłacze poprawne. Nie wykryto koniecznej poprawki.

## Pokrycie rozdziału

Dowody 1–4 po 2+1, 5 zachowany historycznie i sceptycznie uzgodniony (raport 02). Przykład wraz z diagramem po 1+1 (raport 03), bez ponawiania rachunków. R3/S3 wszystkie jednostki pokryte w raporcie 03, na niezmienionym blobie, z potwierdzeniem dowodu 2 w raportach 04–05 i niniejszym. Nie powtarzano odebranych jednostek ani regresji.

Zależności zgodne: LIE-01 b7c0d58b4fd43c8f4153a76b6f66a038e907389a; LIE-02 fcf00aa41c4eb011088e651b45d6ccfa54215125; LIE-04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; LIE-05 7316c39e9fb5d1f93f24a03157fad02509676d0c; LIE-06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3.
20/20 różnych celów ref jednoznacznych w odczytanych źródłach, 10 etykiet, środowiska zrównoważone.

## Manifest

Sprawdzono 17 wpisów catalog/lie_algebras_manifest.json, przeliczając SHA-256 i długość UTF-8 wszystkich źródeł na przypiętej rewizji (odtworzony algorytm generatora, implementacja JS sprawdzona na wektorze abc). Jedyna różnica: wpis 10, 16796 → 24271 bajtów, SHA-256 bde9061517042843a1f5e5d7afec1c3e3a2e94f6b41ae54befc3b2214e26ed0a → d43fd9bfcac0c615eb30c833bff9f2a184f0a6a6424ef896c97a0b4d34781ce0. Pozostałe 16 wpisów identyczne. Przygotowany blob manifestu 7805bcb0033c2514953d7b4c997a526843074f59. Nie wykonano lokalnego generatora ani jego bramki CI.

Odbiór merytoryczny zakończony. Brak lokalnego checkoutu wykonawczego: ręczny odczyt i statyczne sprawdzenie JS, bez pełnego skanera/coverage gate/P2. Brak porównywalnego pomiaru czasu. Formalne E3/DG-01 i odbiór techniczny CI/PDF pozostają otwarte. Nie zlecano dodatkowego CI w ramach tego odczytu.

Następnie: odbiór techniczny LIE-10 na aktualnym źródle i manifeście, z wykorzystaniem najmniejszego właściwego zakresu CI oraz wizualnym odbiorem PDF; dopiero potem formalne E3/DG-01. Bez ponawiania audytów matematycznych.
