# AM1 — globalna kontrola zależności po R3/S3 (11.12.2026)

Właściciel: AM1-DK01-R3S3-2026-12-09. Migawka odczytu ITER6 `84f95b9c6c19c2758e0497edf23a07a337b286f4`. Podstawa historyczna: [odbiór S z 05.12](2026-12-05-AM1-globalna-spojnosc-odbior.md), źródła porównawcze 065d950fb3296fc1f8dfaff88bbb247e9a12e174; [uzgodnienie raportów napraw](2026-12-11-AM1-R3-S3-reconciliation-01.md). Przed zapisem potwierdzono niezmienność 37 źródeł AM1 i planu na `a333b3d9ecda5365bfdf6f019215283594402883`. Bez ponawiania pełnych E3/DG-01.

## Kontrola struktury i jawnych odsyłaczy

37/37 blobów zgodnych z poprzednim raportem. Master i katalog zawierają 37 aktywnych rozdziałów; lista katalogowa AM1 identyczna z historycznym odbiorem. Odczyt wszystkich 37 aktualnych źródeł oraz ich historycznych odpowiedników. W skanie usunięto komentarze i środowiska listingów/verbatim; rozpoznano zwykłe makra ref, eqref, autoref, pageref, nameref, cref, Cref oraz atlasref. 800 etykiet, brak dodanych/usuniętych etykiet w porównaniu per rozdział z historycznym odbiorem bez kolizji; 1197 zwykłych wystąpień celów, 23 kwalifikowane, 452 środowiska proof. Porównanie sekwencji tokenów wykazało dodane odsyłacze oraz pojedyncze zmiany kolejności; nie przenoszono automatycznie starego wyniku grafu. Cele zwykłych odsyłaczy rozpoznano w obu partiach AM1 oraz selektywnych importach RTPC; kontrola skryptowa nie zastępuje produkcyjnego resolvera. 17 różnych bezpośrednich kwalifikowanych celów istnieje jednokrotnie w rzeczywistych plikach PDE-09/16, AM2-19/29, ME-04/06/08/13/14, GMT-02 i RTPC-03. Cztery jawne importy RTPC mają cele w RTPC-03 (3) i RTPC-05 (1).

## Zależności dowodowe i przypadki wyprzedzające

Odczyt 695 wystąpień odsyłaczy wewnątrz rozpoznanych środowisk proof (AM1-01–12: 176; AM1-13–24: 230; AM1-25–37: 289). Porównano kolejność wystąpień z właścicielami etykiet. W szczególności wykryto dwa przypadki odwołań wyprzedzających wewnątrz dowodów, oba rozstrzygnięte:
- AM1-23, ma1:thm:ck-initial-data-isomorphism -> AM1-30, ma1:thm:riemann-fundamental (oraz etykieta rozdziału). Rzeczywista zależność: iterowane całkowanie ciągłych funkcji, pochodne jednostronne na końcach. Dowód twierdzenia w AM1-30 korzysta z addytywności, liniowości, oszacowania całki i definicji pochodnej; nie korzysta z izomorfizmu danych początkowych ani przestrzeni C^k. Brak cyklu.
- AM1-35, ma1:thm:si-ci-asymptotics -> ma1:thm:ei-ci-euler-constant. Pierwszy dowód samodzielnie ustala istnienie c_0 i oszacowanie x^2/4, dopiero po zdaniu kończącym dowód zapowiada identyfikację. Późniejsze twierdzenie rzeczywiście używa pierwszego. Krawędź wyprzedzająca jest tematyczna, nie dowodowa. Brak cyklu.

Pozostałe rozpoznane odsyłacze w proof prowadzą do wcześniejszych etykiet lub wskazanych celów zewnętrznych. To kontrola kolejności i celowana analiza podejrzanych krawędzi, nie pełny nowy graf jednostek dowodowych ani dowód acykliczności niejawnych zależności całej biblioteki. Odsyłacze wyprzedzające poza proof zachowano (np. AM1-18 -> AM1-22/30). Zależności zewnętrzne GMT/RTPC/ME w AM1-36 pozostają specjalizacjami kanonicznych wyników; skontrolowano ich tezy i rozróżnienie miary zupełnej, funkcji punktowych i klas L^p. Dalsza pełna kontrola semantyczna zależności przechodnich oraz właścicieli i archiwów odrębna.

## Aliasy

588/588 wierszy kwalifikowanych związanych z AM1 identycznych z historyczną migawką; 383 do AM1 i 205 AM1 -> RTPC. Cele AM1 zachowane per rozdział. Ponadto odczytano rzeczywiste pliki wszystkich 10 rozdziałów docelowych RTPC: 205/205 aliasów ma dokładnie jedną etykietę docelową. Brak konfliktów kluczy i łańcuchów w tej grupie. Katalog i plik aliasów jako całość zmieniły bloby wskutek prac równoległych; zakres AM1 niezmieniony. AM2-19 odwołuje się historycznym AM1-22::ma1:sec:differentiable-function-classes, poprawny alias do AM1-23.

## dependency_blobs

Porównano wystąpienia w polach dependency_blobs w zakresie AM1 bez pól history, nie myląc wielokrotnych zapisów tej samej zależności z liczbą unikatowych ścieżek.

| Rejestr | Wystąpienia | Nieaktualny blob | Nieodczytane | Ścieżki |
|---|---:|---:|---:|---:|
| catalog/global_detail_audit.json | 18 | 18 | 0 | 4 |
| catalog/example_detail_audit.json | 298 | 296 | 0 | 23 |
| catalog/audit_registry.json | 111 | 74 | 0 | 3 |

Zewnętrzne zależności LST-25/28 niezmienione. AA-11 (62eb6a239ddcae2958c10b923b50a30dcb528ecc -> b8c48771938d580e89fa2ee156f26ee61efec402) oraz AA-19 (344b191306257f7a3c4ced24d0ef561cbcae1ac4 -> 42d81159d5736ca697d8263f63ca75084b683ef6): porównano wersje oznaczonych sformułowań. Konstrukcja wielomianu formalnego i ewaluacja, ograniczenie liczby pierwiastków nad dziedziną, ciało ułamków, osadzenie Z w Q oraz konstrukcja C nadal zgodne z AM1; doprecyzowano nośnik, typy i identyfikacje. Nie otwierano całych dowodów AA. Wewnętrzne bloby historyczne wymagają uzgodnienia z 65 raportami napraw, z zachowaniem historii; nie zastępowano ich bez rozliczenia kontekstu. Test regresji globalnej spójności ma niezmieniony blob, natomiast katalog i aliasy jako całość mają nowsze bloby.

## Odbiór

Kontrola źródłowa i identyfikacja jawnych celów zakończone w opisanym zakresie. Nie zmieniano TeX ani rejestrów i nie nadawano formalnego S/CI/PDF na nowych wejściach. Nie uruchomiono produkcyjnego resolvera, pełnego grafu jednostek, CLI i CI/PDF. Zachować historyczne E3/DG-01, 770/770 lokalnych napraw i 11/11 R3 według poprzednich raportów. Następnie kontrola właścicieli wyników, archiwów i rozliczenie rzeczywiście dotkniętych zależności niejawnych; uzgodnienie istniejących rejestrów i inwentarza/manifestów, bez nadawania technicznego PASS przed CI/PDF.
