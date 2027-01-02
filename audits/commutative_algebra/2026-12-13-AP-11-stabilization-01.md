# AP-11 — pierwsza stabilizacja (partia 03, 13.12.2026)

AP-owner; przypięte źródło: commit 70d2a8e02f3fa86a7b0184653b5a2d139b442936, blob ea461bc46df2ee3918db1955a1c3111c77b18405, drafts/pl/commutative_algebra/11-bazy-groebnera-i-twierdzenie-buchbergera.tex. Odrębny od audytu naprawczego odczyt całego tekstu, bez poprawek. AGENTS.md 763afaeca98643e8f8aed77158cfb218cd010b2c; DK-01 i DG-01 stosowane równolegle. 

| Jednostka (prefiks ap:) | R3 | S3 | Dowód / sprawdzony zakres |
|---|---|---|---|
| def:monomial-order | PASS | PASS | 14–35: podzielność współrzędna, iloraz, ścisły porządek i zgodność z mnożeniem |
| lem:lex-order | PASS | PASS | 37–71: trzy przypadki przechodniości, minimum przez n kolejnych ograniczeń niepustej rodziny, zero i translacja |
| def:leading-data | PASS | PASS | 80–102: skończony niepusty nośnik, maksimum, typy LM/LC/LT, wyłączenie zera |
| lem:leading-product | PASS | PASS | 104–124: ścisłość przy co najmniej jednej nierówności, jedyny wkład do najwyższego jednomianu, ciało |
| def:initial-ideal | PASS | PASS | 127–141: generowanie skończonymi sumami, ideał zerowy |
| lem:monomial-membership | PASS | PASS | 143–161: oba kierunki, kasowanie nie tworzy jednomianów, puste U i f=0 |
| def:groebner-basis | PASS | PASS | 163–176: równość ideałów i kryterium podzielności, pusta baza |
| thm:groebner-existence | PASS | PASS | 178–196: Hilbert dla ciała, skończony wybór z przedstawień generatorów, oba zawierania |
| thm:multivariate-division | PASS | PASS | 199–264: niezmiennik, jednoznaczny wybór, usuwanie LT, brak nieskończonego spadku, granice LM, s=0 i f=0; nie deklaruje się jednoznaczności dowolnych ilorazów |
| thm:groebner-normal-form | PASS | PASS | 266–291: r w I, sprzeczność z nieredukowalnością, generowanie, różnica reszt, niezależność kolejności |
| def:s-polynomial | PASS | PASS | 294–313: NWW współrzędnie, niezerowe mianowniki, skasowanie LT |
| thm:buchberger-criterion | PASS | PASS | 315–417: oba kierunki, ścisłe ograniczenie LM przedstawień S, pary odwrócone, dobrze uporządkowany zbiór maksimów, kasowanie przez różnice H, także powtórzone indeksy; rozwinięcie współczynników zachowuje ścisłe ograniczenie, przypadek s=0 |
| thm:buchberger-algorithm | PASS | PASS | 420–488: zachowanie I, ścisły wzrost J, ACC, skończone badanie par, rozróżnienie efektywności działań i abstrakcyjnej skończoności, wejście puste |

Tekst ciągły 7–12 i 73–78: kontekst K,n,A, zmiana na dowolny porządek, brak nieskończonego ciągu ściśle malejącego. Odczyt 13/13 jednostek, 8/8 dowodów, R3/S3 13/13 na każdej osi; czysty odczyt nr 1. Nie ma przykładów ani osobnych rachunków o charakterze przykładów; nie dodano nowych.

Bezpośrednie zależności porównane z bieżącym ITER6: AA-11 b8c48771938d580e89fa2ee156f26ee61efec402 (aa:def:multi-polynomial, R przemienny z jedynką, n>=1); AP-03 fab27aff85f00ad8f51f064afce1b47192234ec9 (aa:wn:hilbert-finite-vars i aa:tw:noetherian-acc, hipotezy spełnione). 2/2 bloby zgodne, 3/3 cele fizyczne i semantyka. Kontrola statyczna wykonana na pobranym tekście: 14/14 unikalnych etykiet w tym rozdziałowa, 9/9 lokalnych ref, 8 proof, środowiska poprawnie zagnieżdżone. Nie wykonywano lokalnego CLI ani produkcyjnego resolvera. 

Następnie odrębna druga stabilizacja wszystkich 13 jednostek i 8 dowodów, potem sceptyczny odbiór. Bez aktywacji i zmian AA/ALG/DA, bez formalnego E3/DG-01 przed technicznym CI/PDF. Globalne rejestry pozostają bez zmian, szkic nieaktywny.
