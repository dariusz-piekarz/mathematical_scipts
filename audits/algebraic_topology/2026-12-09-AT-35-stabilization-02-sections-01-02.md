# AT-35 — czysty odczyt U62 i druga stabilizacja sekcji 1–2

Data 09.12.2026. Baza 8e88e97ba34f38cb01906c1947412fb9924e5862, blob źródła 22a1e4bb8a69f6e11be085de1e03bc4b8a212e8f, wejście i wyjście identyczne. Sekcje 1–2 identyczne bajtowo z blobem pierwszej stabilizacji 9d48f6d5e3823d55f57eace1e173072b88434b9b. Nie powtarzano rachunków przykładów ani odczytów poza zakresem.

## Domknięcie pierwszej stabilizacji

U62 — R3 PASS, S3 PASS. Odczytano cały poprawiony dowód. Dla j(v) zmiana indeksu k=hg daje ekwiwariantność; ortonormalność e_g i ortogonalność działania dają zachowanie normy, również V=0. Rozkład regularnej reprezentacji na nieprzywiedlne składniki kończy się przez malejący wymiar, dopełnienia są niezmiennicze. Dla niezerowej reprezentacji nieprzywiedlnej L izometryczne zanurzenie w skończonej sumie kopii regularnej ma co najmniej jedną niezerową składową w ustalonym rozkładzie na nieprzywiedlne. Rzut komutuje z G, jądro jest zerowe przez nieprzywiedlność L, obraz jest całym nieprzywiedlnym składnikiem. Zatem wszystkie typy występują w pojedynczej kopii regularnej, a w przeliczalnej sumie mają nieskończoną krotność. Zgodność z definicją uniwersum i TR-01 potwierdzona. Brak nowej poprawki. Pierwsza stabilizacja 64/64.

## Druga stabilizacja teorii sekcji 1–2

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| U01 | PASS | PASS | Skończone dyskretne G, globalne konwencje Hausdorffa i wyjątek jawnie wskazany w sekcji 4; dopuszczona pusta przestrzeń. |
| U02 | PASS | PASS | Dwa aksjomaty działania, ciągłość iloczynowa, typ Map_G jako zbioru; nie zakłada topologii przestrzeni odwzorowań. |
| U03 | PASS | PASS | T_g i T_{g^{-1}} ciągłe i wzajemnie odwrotne; przeciwobraz przez działanie jako suma otwartych prostokątów. |
| U04 | PASS | PASS | Stabilizatory, warunek H<=G_x, swoboda i trywialność, topologia ilorazowa także dla X pustego. |
| U05 | PASS | PASS | Domknięta przekątna i przecięcia; sprzężenie przez g i g^{-1}; skończoność G potrzebna dla domkniętości saturacji i rozdzielenia orbit. U,V rozłączne, ich skończone przecięcia translatów są niezmiennicze i zawierają odpowiednie orbity; obrazy rozłączne przez nasycenie. |
| U06 | PASS | PASS | f(H) jest H-stały, f_x(gH)=gx niezależne od reprezentanta, dwie odwrotności, naturalność przez ewaluację złożenia. |
| U07 | PASS | PASS | Jawne typy i końce homotopii, działanie trywialne na I i obustronna odwrotność do homotopii. |
| U08 | PASS | PASS | f^H trafia w punkty stałe, mapa orbit schodzi przez iloraz; zachowanie złożeń i identyczności; q_X razy id_I otwarta surjekcja, więc homotopia orbit ciągła. |
| U10 | PASS | PASS | Indeks n>=0, brzeg D^0 pusty, działanie trywialne na dyskach. |
| U11 | PASS | PASS | Szkielety, zbiory indeksów, typ przyklejenia, topologia ilorazowa i słaba, warunek skończoności domknięć. |
| U12 | PASS | PASS | Po zapomnieniu działania dyski rozłączne po warstwach; indukcja kryterium domkniętości; wnętrza rozłączne i H-stałość równoważna stałości warstwy; cały obraz dysku wtedy H-stały, daje podkompleks. Iloraz dwóch identyfikacji i złożenia ilorazów, domknięty rzut na szkielety, słaba topologia; domknięcie obrazu komórki równe obrazowi domknięcia przez ciągłość i domkniętość q. |
| U13 | PASS | PASS | Stałość gK dla wszystkich h równoważna g^{-1}Hg<=K, zmiana reprezentanta przez k sprzęga wewnątrz K. |
| U14 | PASS | PASS | Każde H, każdy punkt bazowy i wszystkie dodatnie stopnie, osobny warunek pi_0 wykrywa również puste punkty stałe. |
| U15 | PASS | PASS | Zakres G-CW, przybliżenie i ekwiwariantny Whitehead; konieczność z U08, przypadek pusty z pi_0. Zachowano dowód źródłowy May 1982 s.210 (1)-(2) i May 1996 I.3.4–3.5 z pierwszego odczytu, bez deklarowania nowego pobrania PDF. |

14/14 jednostek, 5/5 dowodów, bez zmian. U09/U16/U17 pozostają w osobnej ścieżce przykładów 1+1. Druga stabilizacja teorii 14/64 (21,875%).

Zależności: porównanie aktualnego drzewa z raportem pierwszej stabilizacji potwierdziło identyczne bloby AA-03 11b4178f0c6a9959a97d7f23799c1a45c0f58a95, AT-04 c121a2d27a0a95276f4cfdc0dbe512fd38261c2f, AT-06 e4e8fee73a5edffeaa50fbe308e8e6fb59e60416, AT-13 aab968a4e677ea29594378a4d57261ac50772fcf (zależność przykładu) i TR-01 031002259955bbe840587aacf0f72c8e103183a7 (U62). Zachowano uprzednio sprawdzone cele odsyłaczy i dowody źródłowe. Kontrola statyczna: 7 sekcji, 64 unikalne etykiety, brak nierozwiązanych lokalnych ref/eqref, zrównoważone środowiska. Pełny odczyt May I.4 i globalny skan archiwów pozostają otwarte. Bez checkoutu, wykonawczego P2, CI/PDF, aktywacji i formalnych awansów. Następnie druga stabilizacja sekcji 3–4.
