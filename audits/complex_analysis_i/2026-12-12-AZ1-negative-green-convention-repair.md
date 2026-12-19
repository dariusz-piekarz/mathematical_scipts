# AZ I — ujednolicenie funkcji Greena i notacji

12.12.2026. Decyzja użytkownika: w AZ I stosujemy ujemną konwencję funkcji Greena, z biegunem −∞ i laplasjanem 2πδ_w. RRC zachowuje dotychczasową konwencję −ΔG=δ_w. Jawny związek G_AZ=−2πG_RRC. Funkcje charakterystyczne oznaczamy χ_A, a przeciwdziedzinę funkcji subharmonicznych zapisujemy R∪{−∞}. Wejście 9f5bacbec2a3a375cb6133d4db232c099888e26c.

## Zakres zmian

- AZ1-12: 2 wystąpienia 1_K zastąpiono χ_K, określono zerowe przedłużenie iloczynu.
- AZ1-21: 20 równoważnych zapisów przeciwdziedziny/zakresu wartości.
- AZ1-22: ujemna konwencja, wzór dysku log(r|z−w|/|r²−bar(w−a)(z−a)|), rozkład log|z−w|−q_w i subharmoniczność, dystrybucja ΔG=2πδ_w, wartość na przekątnej −∞. Poisson–Green: całka brzegowa + całka G dμ_u; ta druga jest niedodatnia i może wynosić −∞. Przy zewnętrznej normalnej ∂_n G=p_V/r, dω=(2π)^{-1}∂_nG dℓ. Nie zmieniono normalizacji jądra Poissona ani miary Riesza.
- AZ1-23: χ_X dla funkcji stałej 1 na jej dziedzinie, definicja i konstrukcja ujemnej funkcji Greena, dowód znaku przez F=−G, subharmoniczność z logarytmu i harmonicznej poprawki, zakres [−∞,0]. Pozostawiono równanie −Δu=f, z czynnikiem −1/(2π) przed całką Greena; równoważna wersja Δu=f ma czynnik 1/(2π). Rozwiązanie fundamentalne Φ dla −Δ pozostaje pomocnicze. RRC nie zmieniono.

## Bloby

- chapters/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex: b36432428a832c79b121b0cf027ebef1f5b462b7 → 0314ce1b83e8da637d03b5a1a3e156e997270e6b
- chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex: 989ee77f4feaa99b345173c047a2871ef1a37d2b → 7def7627e7a79fdd258e4a1ad5fe892fb37046a1
- chapters/pl/complex_analysis_i/22-teoria-potencjalu-plaskiego.tex: 8fd491133c4462f3b0939d95c2fedd8037502c88 → 8a849fff11c18af19a7ff5006a190be130d9ea8e
- chapters/pl/complex_analysis_i/23-ogolny-problem-dirichleta.tex: 79c5163c512465e841a72e1fbdaa3bdf4dc3724f → c841b0302a4be5e7ee69ce05ae7d395309fb6c70

Zachowano wszystkie etykiety, historyczne dowody odbiorów i nieaktywne historyczne szkice. Zaktualizowano lokalne wiersze rejestrów i kontrakty testów odsyłaczy AZ1-22/23 zgodnie z rzeczywistymi wystąpieniami w źródłach. Nowa konwencja nie jest naprawą błędu poprzedniej normalizacji, lecz zmianą oznaczenia, znaku i skali; konieczna jest celowana rewalidacja matematyczna dotkniętych jednostek i styków (w tym odsyłaczy przychodzących), a nie powtarzanie pełnych audytów. Przebiegi CI/PDF z poprzednich blobów pozostają dowodami historycznymi. Nie wykonano jeszcze nowego CI/PDF ani pełnej kontroli zewnętrznych importerów. Formalne rejestry centralne i ITER6 bez zmian. AZ1-24 pozostaje otwarty; przy przyszłej energii logarytmicznej jawnie odróżnić jądro log(1/|z−w|) od log|z−w| w AZ1-22.
