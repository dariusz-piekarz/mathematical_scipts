# Kontrola PDF po fizycznym podziale DT/HA

Źródło: commit 98fca13d7b976e073aeba90e52c9de77d4e9d855, przebieg AF/DT/HA 46279549613, artefakt 15317427605. Kompilacje wszystkich trzech książek i końcowa diagnostyka zakończyły się sukcesem, mimo błędu historycznego testu integralności. Poprawkę testu oraz brakującej preambuły generatora HA zapisano w 5a5fb247e0601fa041e145bfdcb8e0bdff0ccd6d; nowe przebiegi regresji wymagają potwierdzenia.

- DT: 150 stron, rozdziały 1–21.
- HA: 160 stron, rozdziały 1, 3, 4, 9–16, 18, 20, 21, 25 (zachowano miejsca na planowane rozdziały).
- Spisy treści odczytano z rzeczywistych plików .toc i PDF.
- W logach DT i HA nie znaleziono niezdefiniowanych odsyłaczy, powielonych etykiet, brakujących znaków, overfull hbox, undefined control sequence ani Missing DT reference.
- W PDF HA znaleziono 78 zewnętrznych adnotacji prowadzących do distribution_theory.pdf; wszystkie nazwane cele istnieją w PDF DT. Analogicznie 8/8 adnotacji DT prowadzi do istniejących nazwanych celów functional_analysis.pdf. Sprawdzenie wykonano programowo z rzeczywistych PDF przez PyMuPDF.
- Wizualnie sprawdzono strony DT 1–4, 9, 38, 97, 150 oraz HA 1–4, 30, 79, 114, 160 (renderowane arkusze 2x2). Nie zauważono uciętych wzorów, kolizji tekstu ani przekroczeń marginesów. Jest to kontrola próbki 16 stron, a nie pełny przegląd 310 stron.
- Do wspólnego archiwum PDF należy zachować nazwy distribution_theory.pdf, harmonic_analysis.pdf i functional_analysis.pdf, ponieważ są zapisane w adnotacjach odsyłaczy.

Pozostało: potwierdzenie regresji aplikacji i książek po 5a5fb24, sprawdzenie grafu oraz generatora HA w aktualnym CI. Nie zmieniano treści matematycznej w ramach tej kontroli.
