# RTPC — zakres rachunku w przestrzeniach Banacha i przejęcie odebranego materiału AM2 (13.12.2026)

Decyzja użytkownika: pozostawić i rozszerzyć jedynie konieczny rachunek w przestrzeniach Banacha, jeśli miejsce jest właściwe; dokładnie przejąć zazębiający się odebrany materiał AM2 zamiast powtarzać audyty. Podstawa odczytu ITER6 ca49300abdca951ead7bdc7dc33be7331478dd28. AGENTS.md §§2–3, 5–7 i DG-01 pkt 8 pozostają wiążące. Nie zmieniano AM1/AM2 ani FSG.

## Stan źródeł i dowodów

AM1 i AM2 są na ITER6. Inwentarz oraz kanoniczne CI/PDF odpowiadają 77/77 aktualnych blobów. AM1: 37/37 DG-01/E3 historycznie verified/E3, przyrostowe rewalidacje 770 S3 i 11 R3, CI/PDF/S 37/37, plan zamknięty. Pola reviewed_blob M/E AM1 są historyczne (nie zastępować ich bieżącymi blobami bez uzgodnienia z polami formalnej rewalidacji); bieżąca formalizacja wg raportu 2026-12-13-AM1-final-registry-closure.md. AM2: 40/40 DG-01 i E3 na aktualnych reviewed_blob, CI/PDF 40/40, 1377/1377 napraw R3/S3, 44/44 interaktywne ilustracje PASS, 82/82 TikZ, plan końcowy 13.12.2026. Kanoniczne S AM2 nadal unknown 40/40, nie utożsamiać z lokalnym odbiorem technicznym ani blokować ponownie matematyki. Globalne bramki poza zakresem pozostają odrębne.

## Właściciele tematyki

- AM2: podstawy przestrzeni unormowanych i rachunek różniczkowy, także nieskończenie wymiarowy; nie przenosić ponownie całych rozdziałów AM2 ani nie usuwać ich z książki.
- RTPC: rachunek na otwartych podzbiorach przestrzeni Banacha/Hilberta w zakresie potrzebnym dla pochodnych uogólnionych, całek wektorowych oraz różniczkowania całek; zachować istniejące pełne dowody, funkcje pierwotne i zastosowania. RTPC-17/18/19 stanowią już osobną część książki. RTPC-20/21/22/28/29 dostarczają kontekstu całkowego.
- FSG: rozmaitości Banacha, przestrzenie styczne, rozszczepione zanurzenia i submersje, wiązki, potoki, rachunek wariacyjny. Aktywne FSG-03 b058df6721ce9f6f6e1c0f9e8fe557e75ab5bd4e i FSG-04 c5e35c3b37605a7eb8867629b222ecd0e278f408. Nie dublować tej teorii w RTPC.
- AF: podstawy funkcjonalno-analityczne, teoria operatorów i geometria przestrzeni Banacha; ME: miary wektorowe i RNP, RTPC stosuje RNP do różniczkowania i całek. Nie przenosić całych działów AF/ME.

## Mapa pierwszego porównania

| Cel | Odebrane źródło AM2 | Zakres i dyspozycja |
|---|---|---|
| RTPC-17, sekcje 1–3 | AM2-14,15 | Pochodne kierunkowe i Gâteaux: AM2-14 ma dziedzinę euklidesową, nie zastępuje ogólnej definicji RTPC. AM2-15 ma ogólną pochodną Frécheta, implikację i kryterium jednostajności; przejąć kompletne fragmenty po porównaniu hipotez. Zachować szczególne kontrprzykłady RTPC. |
| RTPC-17, sekcje 5–6 | AM2-15,16 | Reguła łańcuchowa, dwuliniowa, liniowość, C1, oszacowania, FTC, ciągłość pochodnej Gâteaux. Przejmować wyłącznie zgodne ogólne jednostki; AM2-16 obejmuje m.in. ciągłość w jednym punkcie i przypadki bez zupełności. |
| RTPC-18, sekcje 1–3 | AM2-17,18,20 | Wieloliniowość i normy, symetria, wyższe pochodne, polaryzacja, Taylor/Peano i reszta całkowa, ekstrema; nie utracić właściwych nieskończonemu wymiarowi hipotez jednostajnej dodatniości i kontrprzykładów. |
| RTPC-18, sekcje 4 i 7 | AM2-07 | Szereg Neumanna, odwracalność, zaburzenia, szeregi potęgowe; sprawdzić różniczkowanie odwrotności i eksponenty nieprzemiennej, zachować materiał bez odpowiednika. |
| RTPC-18, sekcje 5–6 | AM2-21,22 | Kierunek zależności odwrotny: AM2-21 jawnie odsyła do RTPC-18::thm:inverse15 i cor:inverse-ck15, AM2-22 do RTPC-18::thm:implicit15. Pełne dowody są w RTPC. Nie zastępować ich tekstem AM2 odsyłającym z powrotem do RTPC. Można przejąć doprecyzowane sformułowania i niezależne pomocnicze oszacowania, po mapowaniu zależności. |
| RTPC-19 | AM2-10,16,19 | AM2-10 pozostał skalarny po migracji; zachować wersję wektorową i warunki zupełności w RTPC. Przejmować tylko wspólną treść, np. oszacowania przyrostu, nie zastępować twierdzeń wektorowych skalarami. |
| RTPC-20/21/28 | AM2-16,32 | Newton–Leibniz, zależność od parametru, reguła Leibniza i różniczkowanie pod całką. Rozróżnić przypadek skalarny, Banacha i lokalnie wypukły; zachować własne wyniki RTPC i zależności ME. |

Bloby AM2 potwierdzone z E3 i DG-01: 07 13e140daaaa524211beae9b4283cf534bfff0951; 10 4cf7afad74fe86e2e1f73027804d0535611920ad; 14 13da0e04fb9a148758690b6e3c945d0b5a865e47; 15 50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac; 16 8616b2a5f08b3069255c4002af7d06c8ef7041bf; 17 3340f8e0ef9d7b7dc83ae4425fbc0eafa6fb34e0; 18 2b379ccb347a4134b74dba32e96bb8d3051a77ab; 19 c016a7c4af92e562c6342eb07da4f1d85dc66d78 (źródło sprawdzone, osobno zweryfikować rekord M/E przy wykorzystaniu); 20 143531a9e67d455726f1647c4b9876e46f5cc620; 21 38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4; 22 890b2949ba6395aca7c68f1b2f55249ee5c568b5; 32 c0920251dda43c7e5eab1a01a9dbfe200ed2c1b7. RTPC-17 362f9e14b0db11604f1ef2d3dc4850141d5eb89b, RTPC-18 44acc2d775ceb867b197cd140b1cb2be25278cc7, RTPC-19 51341770d4d6620f1c60dfcf1fdd1163994032d6.

## Przejęcie dowodów odbioru

Przykład pilotażowy: AM2-15 ma2:ex:frechet-counterexample i RTPC-17 ex:continuous-gateaux-not-frechet14 dotyczą tej samej funkcji x^3 y/(x^4+y^2), obu tych samych granic i zerowej pochodnej Gâteaux. AM2 zawiera doprecyzowane typy i jawne odesłanie ma2:thm:frechet-gateaux. Mapa pierwszej grupy: ma2:def:frechet ↔ def:frechet14, ma2:thm:frechet-gateaux ↔ thm:frechet-implies-gateaux14, ma2:prop:frechet-uniform ↔ prop:uniform-directions14, ma2:ex:frechet-counterexample ↔ ex:continuous-gateaux-not-frechet14; ma2:thm:frechet-bilinear ↔ thm:bilinear14, ma2:def:c1 ↔ def:c1-14, ma2:lem:ftc-banach ↔ lem:ftc-banach14, ma2:thm:integral-increment ↔ thm:mean-value14, ma2:thm:continuous-gateaux ↔ thm:continuous-gateaux14, ma2:cor:pointwise-gateaux ↔ rtpc:thm:gateaux-point-continuity. To mapa semantyczna, nie dowód równości tekstu ani automatycznego przeniesienia statusu.

Przed zapisem jednostki: potwierdzić przydział i aktualne bloby; porównać hipotezy i cały dowód (także definicje poprzedzające), w razie pełnej zgodności skopiować zatwierdzone brzmienie i rachunek bez przeredagowywania, udokumentować pochodzenie jednostki oraz obie etykiety, rozwiązać kolizje przez kwalifikowane cele/aliasy zgodnie z DG-01 pkt 8. Zachować historyczne etykiety RTPC i ich działające odsyłacze oraz źródłowe etykiety AM2. Nie kopiować odsyłacza AM2 do RTPC do dowodu tego samego wyniku. Nie nadawać PASS całemu RTPC na podstawie E3 AM2. Identyczny materiał i zgodny kontekst dziedziczą merytoryczne dowody odbioru, bez powtarzania audytów; nowy kontekst i delty sprawdzić lokalnie, nową matematykę osobno. CI/PDF/resolver na aktualnych wejściach.

## Minimalne rozszerzenia

RTPC już obejmuje Bastiani, pochodne słabe i słabe-*, gradient Hilberta, wyższe rzędy, lokalną odwracalność, uwikłanie, granice i różniczkowanie całek wektorowych, RNP oraz czasowe przestrzenie Sobolewa. Nie proponować kolejnego pełnego kursu analizy nieliniowej. Dopuszczone przez użytkownika wyłącznie konieczne uzupełnienia: sprawdzić, czy brak jest jawnego kryterium ciągłych pochodnych częściowych na skończonym iloczynie przestrzeni Banacha (AM2-15), oszacowań lokalnych potrzebnych w FSG-03 (AM2-16/21), pochodnych wyższych rzędów pod znakiem całki i warunków jednostajności w RTPC-28. Jeżeli istniejące wyniki wystarczają, nie dopisywać ich drugi raz. Hadamard, dalsze twierdzenia globalnej odwracalności, pełna teoria operatorów superpozycji, osobne rozdziały wariacyjne — bez stwierdzonej konieczności nie rozszerzać.

Stan: inwentaryzacja tematyczna i pierwsza mapa 10 par z RTPC-17, decyzja o metodzie zapisana. Nie skopiowano jeszcze źródła, nie zmieniono etykiet/rejestrów i nie uruchomiono CI. Przydział RTPC-01 pozostaje aktywny; RTPC-17–19 wymagają osobnego ograniczonego przydziału przy rozpoczęciu przejmowania. Następny krok: rozliczyć drugą stabilizację RTPC-01; przy RTPC-17 zacząć od grupy AM2-15 (definicja, implikacja, kryterium i kontrprzykład), pełna mapa zależności i etykiet przed zapisem. Nie ponawiać odebranej matematyki AM1/AM2.
