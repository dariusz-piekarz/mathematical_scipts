# AZ1-04 — pierwsza stabilizacja, partia 1/3 (sekcje 1–2)

10.12.2026. Wejście 58b96dec13206fbe1db5dd8736423d06adbfb46d; aktualny blob 059e3ade09bfe6f1c89a98e166491d271a61fd65, bez zmian TeX. AGENTS 618c1b2f9e100ef6d42383c81d6e18c3a866d656, dokumenty §1, plan, rejestry ponownie pobrano i porównano z poprzednim punktem wznowienia. Przydział właściciela AZ I — szkic AZ1-04, plan i raporty. Odrębny od audytu naprawczego odczyt wierszy 1–562, 14 grup, 7 dowodów. Zależności: AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85; AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0; AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2; AA-25 ebe32d859d5edbd97fec65bb2d9ab9623740fba6. AZ1-03 pozostaje zależnością dalszej sekcji, nie ponawiano ZTA; sprawdzono bezpośrednio hipotezy i treść użytych wyników AZ1-01/02 oraz AA-25.

| Jednostka (wiersze aktualnego źródła) | R3 | S3 | Dowód kontroli |
|---|---|---|---|
| 1–24 cel, kontekst | PASS | PASS | Sfera, metryka, grupa GL2, znaczenie ∞; rozróżnienie celu i późniejszej klasyfikacji biholomorfizmów. |
| 26–56 definicja, biegun | PASS | PASS | Cztery rozłączne przypadki; c=0 daje ad≠0, c≠0 daje licznik −Δ/c w biegunie, nie ma 0/0. |
| 58–101 grupa, reprezentacja | PASS | PASS | Działanie na prostych, niezależność reprezentanta, Av≠0, kolejność AB; wierność PGL2 z AA-25, nie utożsamiano macierzy z klasą. |
| 103–118 odwrotność | PASS | PASS | Iloczyn A z macierzą dołączoną daje Δ razy identyczność; wzór dla a−cw≠0, pozostałe wartości przez definicję. |
| 120–186 generatory i homeomorfizmy | PASS | PASS | Dziedziny T,L,I, c=0 i c≠0, rozkład −Δ/c², obrazy bieguna i ∞, kryterium ciągu z wyrazami ∞, ciągłość odwrotności i izometria inwersji. |
| 188–204 mapy współrzędnych | PASS | PASS | Otwarte V0,V∞, homeomorfizmy na C, przecięcie C bez zera, przejście inwersją. |
| 206–289 pochodna lokalna | PASS | PASS | D_A oraz W otwarte, wszystkie cztery kanoniczne przypadki; pochodne Δ/(cz+d)^2, −Δ/(az+b)^2, −Δ/(c+dw)^2, Δ/(a+bw)^2. Niezerowość mianowników w odpowiednich punktach; inne wybory map przez regułę złożenia i pochodną −1/w², argument punktowy na całym W. |
| 291–312 reprezentanci, wyznacznik | PASS | PASS | Niezerowość wektorów, przypadki u2=0 i u2≠0, równoważność det=0 i wspólnej prostej. |
| 314–339 definicja dwustosunku | PASS | PASS | Ostatnie trzy parami różne, z dowolny; reguła współrzędnych i konwencja 1,0,∞. |
| 341–396 normalizacja | PASS | PASS | Brak jednoczesnego zerowania współrzędnych, wspólny niezerowy skalar; det B=st det(v2,v3), wartości w trzech punktach i bijekcja. |
| 398–417 wzory skończone i ∞ | PASS | PASS | Mianowniki niezerowe z założeń, reprezentant (1,0) dla ∞, oddzielono z=∞. |
| 419–445 niezmienniczość | PASS | PASS | Bijektywność zapewnia różność obrazów, det(Au,Aw)=det A det(u,w), wspólny czynnik (det A)^2 także przy zerowej drugiej współrzędnej. |
| 447–485 trzy obrazy | PASS | PASS | Dwie normalizacje, właściwa kolejność złożenia i odwrotności, jednoznaczność z niezmienniczości i bijektywności. |
| 487–562 permutacje | PASS | PASS | Czwórka różnych punktów zapewnia λ≠0,1,∞; zamiany sąsiednie S,T,S; sprawdzono znak w przypadku ∞, domknięcie sześciu wyrażeń względem S,T i realizację wszystkich przez złożenia, także przy powtarzających się wartościach. |

Pierwsza czysta stabilizacja tej partii: 14/14 grup i 7/7 dowodów; zero nowych defektów R3, S3 i DG-01 wymagających zmian. Statyka całego aktualnego szkicu: 35 unikatowych etykiet, 52/52 lokalnych i 13/13 kwalifikowanych wystąpień (9 celów), poprawne zagnieżdżenie środowisk. Kontrola odsyłaczy tekstowa, nie wykonawczy resolver. Pokrycie pierwszej stabilizacji narastająco 14/37 grup, 7/20 dowodów, 2/5 sekcji, 562/1641 wierszy; pełne rundy 0/2. Bez zmian źródła, przykładów, aktywacji, formalnych awansów, CI/PDF i ITER6. Pełne archiwa, resolver i rejestry centralne otwarte. Następnie pierwsza stabilizacja sekcji 3 (7 grup, 5 dowodów).
