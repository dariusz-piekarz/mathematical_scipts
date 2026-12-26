# RTPC-27 — DK-01 sekcja 9 partia 1 (14.12.2026)

Przydział RTPC-DK01-27-2026-12-14; poprzedni raport c0637fcd3467d15457aa04a3658112f9d83b03ec. Podstawa ITER6 c0637fcd3467d15457aa04a3658112f9d83b03ec, wejściowy blob 540218e2a883115b6021386ddf535bf322e6016e, commit źródła 19d1be40a1beb6b2911c4aed04254ce54749fec2, wynik 6be8406d2a5fa1261f123a628ce744cd164aa29a. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, standardy, plan globalny, rejestry i punkt wznowienia odczytane. Zakres: początek sekcji 9 i trzy twierdzenia Fubiniego, bez uwagi o wersji jednostronnej i dalszych jednostek.

| Jednostka | R3 | S3 | Rozliczenie |
|---|---|---|---|
| thm:gelfand-fubini15b | PASS naprawczy | PASS naprawczy | Jawna przestrzeń z uzupełnioną miarą produktową i dwa wspólne zbiory wyjątkowe; typy przekrojów i funkcji całek, definicje przedziałami przypadków z zerem na zbiorach wyjątkowych. Skalarne Fubini/Tonelli w uzupełnieniu przywołane z ME-12; uzasadniono mierzalność przez zupełność, całkowalność modułów ewaluacji i obie równości na wszystkich y. Nie wymagamy wspólnego zbioru zerowego dla skalaryzacji, skoro wektorowe przekroje są już całkowalne poza ustalonymi zbiorami. |
| thm:dunford-fubini15b | PASS naprawczy | PASS naprawczy | Jawne znaczenie D_C, typy X'', X', J_X i obu funkcji przekrojowych; sprawdzono przesłanki całkowalności Gelfanda po zanurzeniu na produkcie i w obu rodzajach przekrojów. Równości w X'' na wszystkich x'; nie przypisano całkowalności Dunforda funkcjom z wartościami w X''. |
| thm:pettis-fubini15b | PASS naprawczy | PASS naprawczy | Jawne funkcje F_B i L_A, miary, zera i zgodność przez zanurzenie kanoniczne również na zbiorach wyjątkowych; słaba mierzalność i całkowalność skalarna; reprezentacja na każdym mierzalnym podzbiorze obu przestrzeni, nie wyłącznie na całej przestrzeni; różnowartościowość J_X daje obie równości. |

Tekst ciągły: R3/S3 PASS naprawczy, zdefiniowano przekroje, uzupełnienie miary produktowej i wyjaśniono wspólny zbiór wyjątkowy dla silnej mierzalności oraz brak takiego automatycznego wniosku dla nieprzeliczalnej rodziny skalaryzacji. Odwołanie do kanonicznego twierdzenia ME-12 zamiast powtarzania dowodu uzupełnionego Fubiniego. Zachowano wszystkie trzy tezy.

Zależności: RTPC-24 46d373f8d6d110f224173456cf8a666173ca177d, RTPC-25 88cbd3ebd86ad248036ba46e53c5c93a6ec53868, RTPC-26 e1ffa1d80de8b2ad35a55ed10821a7b672377bc7, ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f, lokalne twierdzenia. 7/7 różnych jawnych celów odsyłaczy rozpoznano źródłowo; zachowano 60/60 etykiet w kolejności, stos środowisk zbilansowany; sekcje 1–8 i pozostała część sekcji 9 bajtowo identyczne. 3 dowody w partii. Brak wykonawczego resolvera i nowej kompilacji/PDF. Bez formalizacji E3/DG-01.

Audyt naprawczy 53/60 jednostek (44/49 teorii), 35/39 dowodów, 9/11 przykładów. Sekcja 9: 3/10 jednostek, 3/7 dowodów. Stabilizacja 2+1 teorii i 1+1 przykładów pozostaje otwarta.

**RTPC-27 — Następnie:** sekcja 9 partia 2 — jednostronne twierdzenie Fubiniego, całka Birkhoffa przy ośrodkowości oraz warunki na przekroje dla słabych całek w ośrodkowych przestrzeniach. Trzy jednostki i dwa dowody. Bez ponawiania sekcji 1–8 i partii 1.
