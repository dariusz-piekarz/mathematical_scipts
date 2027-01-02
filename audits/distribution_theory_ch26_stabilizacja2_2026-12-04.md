# DT-26 — druga czysta stabilizacja, 04.12.2026

Kontrola założeń i zakresu stosowalności wszystkich 16 wyników, z ponownym szczegółowym odczytem dowodów granicy brzegowej, splotu i odwracania dystrybucyjnego. Źródło c513879a9b61d8a9eb6d26fa4452ace9394cfcbf niezmienione względem pierwszej stabilizacji distribution_theory_ch26_stabilizacja1_2026-12-04.md.

## Kontrola matematyczna
- Klasa dystrybucji wymaga nośnika ograniczonego z lewej oraz niepustego zbioru tłumień do definicji transformaty. Monotoniczność zbioru tłumień pozwala wybrać a < Re s, również przy sigma=-infty. Nie utożsamia się dopuszczalnego brzegu z dziedziną holomorficzności.
- Odcięcia są gładkie, stałe na obu dostatecznie odległych półprostych; różnica odcięć ma zwarty nośnik. Mnożniki zapewniają należenie do S, a zgodność działania na D przenosi się na S przez gęstość. Normalizacja dla zwartego nośnika daje sqrt(2*pi) razy Fourier(-is).
- Holomorficzność i wzrost: dodatni margines tłumienia uzasadnia oszacowania seminorm; wzrost wielomianowy jednostajny na podpasach o skończonych krańcach. Mnożenie przez wielomian nie zwiększa odciętej. Związek z Fouriera wykorzystuje liniowe parowanie bez sprzężenia.
- Granica na brzegu: wyraźnie wymaga sigma skończonego i dopuszczalnego. Mnożnik q_epsilon i jego pochodne są jednostajnie ograniczone, lokalnie zbiegają do zera. Rozbicie na zwarty przedział i ogon z czynnikiem 1/(1+M) daje zbieżność jednostajną na każdym ograniczonym zbiorze S. Silna ciągłość Fouriera zapewnia tezę, bez nieuprawnionej granicy punktowej.
- Rachunek operacyjny: liniowość na wspólnej półpłaszczyźnie, poprawne znaki pochodnych, przesunięcia i modulacji; zachowane ograniczenia nośników.
- Splot: właściwość dodawania zachodzi także dla pustego zwartego zbioru. Iterowane parowanie jest ciągłe w S(R²) przez oszacowania seminorm obu czynników. Ograniczenia x>=c-2, y>=d-2 gwarantują oszacowanie 1+|x|+|y| przez C(1+|x+y|), konieczne dla ciągłości J. Dla testów J ma zwarty nośnik. Zgodność z definicją splotu oraz tożsamość tłumienia wynikają z użycia odcięć równych jeden na właściwym otoczeniu. Usunięcie dodatkowego odcięcia jest uzasadnione aproksymacją w S(R²), nie samym formalnym argumentem o nośniku. Inkluzja zbiorów tłumień nie została zamieniona w równość.
- Zgodność z transformatą całkową tylko na wspólnej dziedzinie. Odwracanie: obcięcie widma jest w L¹, a wszystkie jego momenty są całkowalne; oszacowanie 2CM_B/(1+R) wynika z wzrostu wielomianowego i ograniczoności B. Poprawny czynnik 1/sqrt(2*pi) przy odwrotnej transformacie. Silna zbieżność w D' wynika z ciągłego mnożenia przez e^(bt) na D i ciągłego zanurzenia w S.
- Rozwiązanie fundamentalne i równanie niejednorodne: jednoznaczność dotyczy klasy z nośnikiem ograniczonym z lewej i wzrostem wykładniczym. Dokładna odcięta dla niestałego P wynika z równania P(s)LE(s)=1 i pierwiastka o największej części rzeczywistej; stały P rozpatrzono osobno.
- Wcześniejszy bezpośredni odbiór wszystkich 10 przykładów pozostaje ważny na niezmienionym źródle i zależnościach. Nie powtarzano osobnego E3.

## Integralność
16 twierdzeń, stwierdzeń, lematów i wniosków z bezpośrednio następującymi dowodami; 29 unikatowych etykiet, 35 ref, 11 atlasref z poprawnymi celami w przypisanych rozdziałach, brak lokalnych odsyłaczy w przód. Wszystkie 29 wystąpień int ze wskazanym obszarem. Środowiska poprawnie zagnieżdżone. Kontrola zakazanych wariantów terminologicznych bez trafień. Diagram odebrany źródłowo; nie oceniano ponownie PDF.

Zależności bez zmian:
- DT-06 e3b0e34782710d3ab3c32b024c2680459382dbc4
- DT-07 3a7c49fb086bc2ff9da2e3e8923991fc1e294087
- DT-10 c404a71c4f029968538eab07a92fd5a4ef14516e
- DT-16 d165f9fbe2b766891a19e01333d1a4c114ea65b1
- DT-21 5d39bbe3529280fb82e31d8d0b96ff75170074bc
- DT-24 4ca5266db90c42893873bc17bd14dc7890e701c5

**Stabilizacja ogólna 2/2 PASS.** Bez zmian TeX. Pozostaje audyt kontrolny +1, weryfikacja CI, globalnych bramek i finalnego PDF. Nie uruchomiono CI ręcznie.
