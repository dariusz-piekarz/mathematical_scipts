# DA-17 — pierwsza stabilizacja: odbiór lokalny i sekcje 4–6 (09.12.2026)

DA-owner. Wejście 4d35b1c246f464f8df360101062ef095727c8b3b; aktualny blob 2f5434630541e34afff457c39617b2fc523f4ca7 (commit 9ac8775c876f5467896f634928bb3925ddb3488d). AGENTS i standardy pobrane, 7/7 zależności zgodnych. Pierwsza próba zapisu 409 z powodu przesunięcia gałęzi; po ponownym odczycie źródła i planu (niezmienionych) zapis udany.

## Odbiór lokalny sekcji 1–3
| Grupa z part-01 | R3 | S3 | Wynik |
|---|---|---|---|
| 4. Ciało uniwersalne | PASS | PASS | κ>max(|K|,aleph_0), typ generatorów nad K realizowalny przez QE i zwartość, nasycenie daje realizację, jednakowe jądra ewaluacji, izomorfizm ciał ułamków; moc F pozwala zastosować silną jednorodność. Istnienie i QE cytowane. |
| 7. Liniowa rozłączność | PASS | PASS | T_{g,d} liniowe, dwuliniowość w g,d sprawdzana na generatorach, T:V→End(V), mnożenie T(w)(v), jedynka i multiplikatywność μ, minimalna relacja oraz funkcjonały współrzędnych. |
| 15. Przedłużanie zanurzeń | PASS | PASS | r,q,u,v∈R, q,v≠0, zachowanie działań, niezerowy mianownik, niezależność reprezentanta i odwrotność, komutowanie z D. |

Zachowano 14 poprzednich czystych odczytów, sekcje 1–3: 17/17; nie powtarzano ich audytu. Sekcje 1–3 bajtowo niezmienione po zapisie.

## Sekcje 4–6 — grupy z repair-audit-02
Oceny wejścia; zmienione grupy nie otrzymują czystego odczytu, nawet jeśli korekta jest redakcyjna.
| Grupa | R3 | S3 | Wynik |
|---|---|---|---|
| 1. Punkty grupy | PASS | PASS | Czysta: funktor na algebrach i iniekcja na punktach przez wspólną kartę. |
| 2. Kolchin i realizacja | PASS | defekt → naprawiono | Jawna identyfikacja Gal_{LB}(L/K) z Aut_D(LB/KB) w źródle; tw. 3.21 dotyczy pośredniego LB, nie zmiany bazowego L/K. Spójność realizacji jako klasyczny wynik cytowany, nadal do sceptycznego odbioru. |
| 3. Niezmienniki | defekt → naprawiono | defekt → naprawiono | Definicja zamkniętej podgrupy przed użyciem, podgrupy stabilizatora i przeciwobrazu jawnie uzasadnione. |
| 4. Własności niezmienników | PASS | PASS | Czysta: podciało, D, równoważność kwantyfikatorów. |
| 5. Odpowiedniość | PASS | defekt → naprawiono | Iloraz fppf określony jako usnopowienie funktora grup ilorazowych; tw. 3.23 i Kumbhakar–Srinivasan s.7–8. |
| 6. Ograniczenie automorfizmów | PASS | PASS | Czysta: normalność stabilizatora, obie inkluzje F, jądro; surjektywność cytowana. |
| 7. Ciała skrajne i wymiar | defekt → naprawiono | defekt → naprawiono | Jawnie F podciało różniczkowe; rozłączność baz S,T oraz ich skończoność. |
| 8. PV implikuje SN | PASS | PASS | Czysta: D(Y^{-1}), DM=0, obie inkluzje, stałe. |
| 9. Afiniczność i PV | PASS | defekt → naprawiono | GL_{n,C} i odsyłacz do ALG-20 przed pierwszym użyciem w twierdzeniu. |
| 10. Przeszkoda abelowa | PASS | PASS | Czysta: właściwa całkowita odmiana z globalnymi funkcjami stałymi nie jest afiniczna w dodatnim wymiarze. |
| 11. Pochodna logarytmiczna | PASS | defekt → naprawiono | Odsyłacz do definicji przestrzeni stycznej przed użyciem; identyfikacja po zmianie bazy i homomorfizm liczb dualnych poprawne. |
| 12. Dg, translacja, Ad | defekt → naprawiono | defekt → naprawiono | Jawne g∈H(F), ewaluacja e_g, dziedzina i reguła Leibniza dla δ_g względem ewaluacji. |
| 13. Reguła iloczynu i jądro | PASS | PASS | Czysta: rachunek w grupie punktów, sprzężenie, redukcja, współrzędne w C_F. |
| 14. Rozwiązania logarytmiczne | PASS | PASS | Czysta: prawa warstwa, odwracalność Ad. |
| 15. GL_n | PASS | PASS (korekta składu) | Wydzielono długie równanie; dla ostrożności grupa do lokalnego odczytu. |
| 16. K(g) | PASS | PASS | Czysta: niezależność karty przez otwarty podschemat główny, generatory, zstępowanie punktu. |
| 17. Rozszerzenie logarytmiczne | PASS | PASS | Czysta: funktorialność, stałe, σ(g)=gc, inkluzje i domknięcie różniczkowe. |
| 18. Torsory | PASS | PASS | Czysta: kontekst przestrzeni jednorodnej głównej, brak wniosku o trywialności. |
| 19. Geometria Weierstrassa | defekt → naprawiono | defekt → naprawiono | Parametr lokalny x−a w Q=(a,b), dla b=0 parametr y, jawne r,T. Algebraiczność prawa grupowego doprecyzowana do Silverman III.3.6, wyd.2 s.64–65 (lokalizacja potwierdzona w wynikach wyszukiwania i wykładzie Elkiesa; pełna strona PDF niedostępna). Rachunek w O: tw=4s³, w jednostka, ω=−2ds+s dw/w, niezerowość. |
| 20. Rozszerzenia Weierstrassa | PASS | defekt → naprawiono | Jawne rozliczenie Du=0: P(u)=0, C algebraicznie domknięte, u∈C, K⟨u⟩=K. Nie twierdzimy, że grupa zawsze E. |

## Rozliczenie
10/20 grup sekcji 4–6 czystych, 10 zmienionych (2,3,5,7,9,11,12,15,19,20). Łącznie pierwsza stabilizacja 27/37, wszystkie 37 odczytane. 16 zamian tekstowych; 1436 wierszy, 24 etykiety zachowane, 13 bloków proof, kontrola zagnieżdżenia środowisk PASS. 
Źródła odczytane w tej rundzie: Brouette–Point arXiv:1512.05998v2, obraz s.13; Kumbhakar–Srinivasan arXiv:2507.16435v1, obrazy s.7–8; Blázquez-Sanz–Morales-Ruiz arXiv:0901.4480v1, obraz s.15. Silverman III.3.6 potwierdzenie lokalizacji z indeksowanych wyników i https://people.math.harvard.edu/~elkies/M223.24/index.html; pełny PDF z ENS niedostępny, nie deklarujemy pełnego odczytu. Oryginał Kolchina nieodczytany. 
Następnie lokalny odczyt 10 zmienionych grup, bez ponawiania 27 czystych odczytów, potem druga stabilizacja. R3/S3 formalne, E3/DG-01, pełny grep archiwów, resolver, CI/PDF otwarte. Bez aktywacji i nowych przykładów; DA-16 odbiór techniczny odrębny.
