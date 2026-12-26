# RTPC-18 — inwentaryzacja i przejęcie AM2, partia 1 (13.12.2026)

Przydział: RTPC-18, sekcja 1; bez równoległego przejmowania innych rozdziałów. Odczyt AGENTS, standardów DG-01, DK-01, E3, CI, terminologii, pilotażu, planu globalnego i czterech rejestrów. Odrębny lokalny plan RTPC nieodnaleziony w poprzednim wznowieniu. RTPC-17 zakończony lokalnie; nie otwierać jego matematyki.

## Mapa pokrycia

RTPC-18 wejściowy blob 44acc2d775ceb867b197cd140b1cb2be25278cc7; 7 sekcji, 27 jawnych jednostek (21 teorii/uwag, 6 przykładów), 18 dowodów, 28 etykiet. AM2-17 (3340f8e0ef9d7b7dc83ae4425fbc0eafa6fb34e0): wieloliniowość, wyższe pochodne, symetria, druga pochodna złożenia, wielomiany i polaryzacja. AM2-18 (2b379ccb347a4134b74dba32e96bb8d3051a77ab): Taylor. AM2-20 (143531a9e67d455726f1647c4b9876e46f5cc620): minimum, dodatnia określoność, niekoercywność. AM2-21 (38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4): funkcja odwrotna, oszacowania i przykład Hilberta. AM2-22 (890b2949ba6395aca7c68f1b2f55249ee5c568b5): funkcja uwikłana i przykład operatorowy. Wszystkie wymienione źródła zgodne z rejestrami M verified, E3, CI/PDF/S pass. AM2-17 odsyła do RTPC-18 jako właściciela pełnych dowodów niektórych twierdzeń; nie wolno kopiować zwrotnych odsyłaczy jako dowodu. Nie utożsamiać odbioru z identycznością dowodów. Sekcje operatorowe RTPC-18 wymagają dalszego rozliczenia z FA i innymi źródłami; nie zatwierdzono żadnego rozszerzenia.

## Wykonanie

Na aktualnym blobie 9ce650df298b4ae40a70efd7315231af3c24b03f (commit 0b0125d6dc4948c598e26da66b93d583f221de2b) odczyt po zapisie potwierdził dosłowną zgodność treści czterech sformułowań AM2-17 z RTPC-18, z zachowaniem tytułów środowisk i lokalnych etykiet:
- ma2:def:multilinear → def:multilinear15: jawne m, ciało, norma maksimum na iloczynie, dziedziny supremum, grupa permutacji i kwantyfikatory.
- ma2:prop:multi-banach → prop:multi-banach15: kryterium ciągłości bez zupełności F, minimalność stałej normowej; pełny dowód RTPC zachowany, dopisano skalowanie niezerowych wektorów i przypadek zerowy.
- ma2:cor:symmetric-banach → rtpc:cor:symmetric-multilinear-banach: jawne m, E, F i wspólne ciało; zachowany pełny dowód RTPC.
- ma2:lem:multi-identification → lem:currying15: typ T i argumentów, dziedzina i przeciwdziedzina izometrii; zachowany pełny dowód RTPC.

Dodatkowo def:ck15: m∈N_+, zapis C^1(U,F), C-liniowość pierwszej pochodnej; dalsze ujednolicenie definicji punktowej i kontekstu wymaga odczytu. Przeniesiono sformułowania, nie przypisano automatycznie PASS ich dowodom. Zachowano wszystkie historyczne etykiety RTPC, etykiety AM2 pozostają w źródle AM2. Brak kopiowania odsyłaczy zwrotnych. Odczyt po zapisie: 4/4 zgodnych treści, 28/28 unikatowych etykiet, jeden chapter, 18 proof, stos begin/end pusty. Nie wykonano CLI/resolvera/CI/PDF. Przejściowa nieudana edycja 5ef00c2 została cofnięta wyłącznie w tym pliku przez 54c30e3, następnie poprawne przeniesienie 0b0125d; nie pozostawiono duplikatów.

## Następny krok

Sekcja 1: lokalny audyt 3 zachowanych dowodów (ograniczoność, zupełność, izometria i symetria), definicja C^m i jej kontekst dla K=C, wielomian niesymetryczny oraz polaryzacja znakowa (AM2-17 stosuje inny wzór). Sprawdzić m∈N_+ oraz identyfikację pierwszego argumentu jako kierunku ostatniej pochodnej; potem sekcja 2. Żadnego automatycznego awansu DG-01/E3; rejestry formalne dotąd pending/E0. Bez nowych przykładów i zbędnej rozbudowy.
