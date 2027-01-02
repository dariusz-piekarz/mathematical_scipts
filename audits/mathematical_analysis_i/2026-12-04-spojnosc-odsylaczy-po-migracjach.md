# AM1 — przekrojowa kontrola odsyłaczy po migracjach (04.12.2026)

Zakres: odczyt AM1-19–36 na migawce 1c55de4f59e75045d1473d8b31f5ad6d85840fc3 i AM1-01–36 na migawce 78443f9f32ddc7787f97f4e2a328ddbc4927ee13. Przeszukano źródła pod kątem odsyłaczy do przeniesionej teorii całek i pochodnych, ręcznych numerów rozdziałów oraz atlasref. Nie jest to pełny ponowny audyt dowodów.

## Poprawki
- AM1-22: bezpośrednie odwołanie do twierdzenia rtpc:thm:ac-lebesgue w RTPC-03 zamiast pośredniej etykiety w RTPC-05 (11fb04c7bd9bd0387a609b91614b1997a0360a12).
- AM1-35: GMT-02::thm:FTC-lebesgue-25 zamiast ME-25 oraz bezpośredni odsyłacz do rtpc:thm:ac-lebesgue (da93b7c19d5a44bf2af40fc4f3494ff4f189da7e).
- Preambuła AM1: selektywny import kanonicznej etykiety RTPC przez xr-hyper (9807aa0e9ca69041889eac4efb312f1d78df1446).
- AM1-35: AM2-29::ma2:ch:lebesgue-euclidean zamiast AM2-26; historyczny alias pozostaje zachowany. Sprawdzono rzeczywistą deklarację w AM2-29 i mapę ALIASY_PO_SCALENIACH.json (758ad817356e5859c97aa088eda0b3c0c82e4ce7).

## Kontrola
W AM1-01–18 nie wykryto odsyłaczy do usuniętej teorii całek. Odsyłacze ręczne AM1-03 i AM1-30 do AA-10, AA-11, AA-19 odpowiadają aktualnym tematom katalogowym.
W AM1-22, 29, 35 znaleziono 21 wywołań atlasref (z powtórzeniami). Sprawdzono deklaracje ich etykiet w PDE-09, PDE-16, AM2-19, AM2-29, ME-04, ME-06, ME-08, ME-13, ME-14 i GMT-02. Dwa nieaktualne identyfikatory docelowe poprawiono jak wyżej. W RTPC-03 potwierdzono ponadto etykiety ma1:thm:bv-banach i ma1:thm:ac-banach-separable. Nie zmieniano treści dowodów ani deklaracji etykiet.

Otwarte: ponowny odczyt końcowych zmian, niezależna weryfikacja wszystkich zwykłych ref/eqref na jednym końcowym SHA, semantyka pozostałych ręcznych odsyłaczy, rejestry audytowe, kompilacja, CI i PDF. Nie przyznano nowych statusów DG-01 ani E3. Kolejny zakres AM2.
