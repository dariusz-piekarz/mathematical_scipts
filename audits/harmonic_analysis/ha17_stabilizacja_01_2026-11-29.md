# HA-17 — stabilizacja 01 i kontrola matematyczna

- Źródło: drafts/pl/harmonic_analysis/17-potencjaly-riesza-i-hls.tex.
- Blob: 470bd424433b17c8f04dd8f4f000569393a395e9.
- Commit workflow: 9cf07047585899db7cf61104c9a1637ae98daf54.
- CI: https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46281957642 — job 141405928840, success.
- Artefakt 15318801206, harmonic-analysis-ha17-draft-audit, pobrany i sprawdzony.

## Kontrola matematyczna bez zmiany źródła

Ponownie sprawdzono normalizację c_{d,alpha}: podstawienie u=|z|²/(4t) daje 2^{-alpha} pi^{-d/2} Gamma((d-alpha)/2)/Gamma(alpha/2); transformata jądra cieplnego w normalizacji unitarnej zawiera czynnik (2pi)^{-d/2}, który znosi się w twierdzeniu o splocie. Obie zamiany kolejności całkowania są dopuszczalne dzięki lokalnej całkowalności odpowiednio |z|^{alpha-d} i |xi|^{-alpha} oraz szybkiemu zanikaniu testów.

Skalowanie: wykładnik d/p-alpha-d/q musi być równy zero. W oszacowaniu Hedberga część bliska ma czynnik r^alpha i szereg sumowalny dla alpha>0, a daleka dla p>1 wymaga (d-alpha)p'>d, równoważnie p<d/alpha. Dla p=1 wystarcza oszacowanie supremum jądra. Dobór promienia daje oba składniki o wykładnikach alpha p/d i 1-alpha p/d.

HLS: q(1-alpha p/d)=p i alpha p/d+p/q=1. Postać dwuliniowa: q'=r, przy założeniu 1/p+1/r=1+alpha/d. Słaby typ: 1+alpha q0/d=q0. Kontrprzykład p=1: wykładnik radialny -1 w nieskończoności. Drugi kontrprzykład: beta p>1, beta<1, stąd norma L^p skończona i dolne oszacowanie potencjału rozbieżne na przebitych kulach. Dowód Sobolewa: uśrednienie całki po półprostych daje jądro |x-y|^{1-d}, dopuszczalne alpha=1 przy d>=2, 1<p<d.

Nie stwierdzono nowych istotnych luk ani błędów w ponownej kontroli tych dowodów. Nie jest to recenzja przez niezależnego zewnętrznego recenzenta.

## CI oraz PDF

Wszystkie etapy joba draft mają conclusion success, w tym przygotowanie rzeczywistego mastera, kompilacje AF/DT/HA, kontrola TOC i końcowej diagnostyki LaTeX oraz zapis artefaktu.

PDF ma 166 stron; HA17 zaczyna się na stronie 102 i kończy na 106, gdzie zaczyna się HA18. Wyrenderowano i obejrzano wszystkie pięć stron 102–106 (115 dpi, Poppler). Sprawdzono rozmieszczenie nagłówków, wzory wielowierszowe, przypadki, końce dowodów i przejście do HA18. Nie zaobserwowano nachodzenia elementów, obcięcia wzorów ani błędów układu. Twierdzenia 17.1–17.11, z etykietą sekcji 17; spis treści potwierdza wstawienie rozdziału w odpowiednim miejscu. Pozostałe strony książki nie były objęte kontrolą wizualną w tym przebiegu.

Status: pierwsza czysta stabilizacja merytoryczna i kompilacyjna wersji kandydującej, kontrola wizualna HA17 zaliczona. Aktywny katalog, master i manifest pozostają bez zmian. Pełne testy regresji Atlasu po aktywacji i dalszy audyt kontrolny pozostają otwarte.