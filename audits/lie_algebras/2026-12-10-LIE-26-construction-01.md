# LIE-26 — tworzenie grupy 1 (10.12.2026)

Właściciel: LIE-owner. Migawka przed zapisem: `b470a887c563b88b29006725fa57e7ce4e85fa0d`. Źródło: `drafts/pl/lie_algebras/26-algebry-afiniczne-petli-witta-virasoro.tex`, blob `63b73f6ca46202baa90f4b2399fa2297e59225c1`. Grupa 1 z 5, 274 wiersze, 3 dowody, 6 etykiet, zero nowych przykładów. Zakres zgodny z przeglądem materiałowym `2026-12-10-LIE-26-material-and-integration-preflight.md`; pełne archiwa nadal otwarte. Nie aktywowano rozdziału.

## R3/S3 podczas tworzenia (nie odrębny audyt stabilizacyjny)

| Jednostka / zakres | R3 | S3 | Uzasadnienie |
|---|---|---|---|
| Wstęp i kontekst | PASS lokalny | PASS lokalny | C, skończenie wymiarowa prosta nieabelowa algebra s, nawias i zakres rozdziału |
| Wprowadzenie R | PASS lokalny | PASS lokalny | Skończony nośnik, równość współczynników, działania, skończoność iloczynu, jedynka, baza |
| lie:def:loop-algebra | PASS lokalny | PASS lokalny | Algebraiczny tensor nad C, dziedzina i reguła nawiasu, bez dopełnienia |
| lie:prop:loop-bracket i dowód | PASS lokalny | PASS lokalny | Istnienie rozkładu, jednoznaczność przez P_j, niezależność nawiasu od reprezentacji, dwuliniowość, alternowanie, Jacobi na generatorach i rozszerzenie trójliniowe; zero objęte |
| lie:prop:loop-grading i dowód | PASS lokalny | PASS lokalny | Podprzestrzenie, suma prosta, wszystkie stopnie całkowite, izomorfizm stopnia 0 |
| Wprowadzenie formalnego różniczkowania | PASS lokalny | PASS lokalny | Mapa R do R, liniowość, skończony nośnik, stopnie ujemne i stałe, mnożenie przez t |
| lie:prop:loop-degree-derivation i dowód | PASS lokalny | PASS lokalny | Dobrze określony operator L do L, tożsamość derywacji na tensorach i rozszerzenie dwuliniowe, przestrzenie własne oraz jądro; charakterystyka 0 i niezerowość s |
| Forma B i konwencja skalowania | PASS lokalny | PASS lokalny | Niezerowa wielokrotność formy Killinga; weryfikacja hipotez kryterium Cartana, symetrii i niezmienniczości, normalizacja odroczona do grupy 3; operator d_0 nie jest elementem L |

Oceny powyżej dotyczą przygotowanej partii i autokontroli przy pisaniu. Nie są formalnym DK-01 ani dowodami czystej stabilizacji. Audyt naprawczy, stabilizacje 0/2 i sceptyczny odbiór otwarte.

## Zależności i kontrola statyczna

- LIE-02: 185d0df723aa0fea74bfe9782bbe824f105e7e2c — nawias, derywacja.
- LIE-03: 62c47b460862349d6fae32fa07697839883cb791 — prostota, forma Killinga, kryterium Cartana.
- LA-10: 4914539f93225e5a5af56eb6e6d122787408a420 — własność uniwersalna i istnienie iloczynu tensorowego.
- LIE-24: 3734c30e487ae00a694d1b50faf1248debc34ab4 — gradacja przez monoid.
- LIE-25: ea3399199936356d087948cc7cd398e89395a12d — kontekst Kaca–Moody'ego.

5/5 blobów zgodnych przy zapisie. 10/10 różnych celów ref oraz 2/2 kwalifikowanych atlasref znalezionych w kontrolowanych źródłach, 6 unikatowych etykiet bez kolizji z tymi zależnościami, stos środowisk i bilans klamer poprawne. Nie jest to pełny resolver ani globalny skan etykiet. Brak wykonawczego checkoutu; nie wykonano narzędzi pilotażu, kontroli archiwów w pełnym zakresie, CI i PDF. Nie zmieniono rejestrów produkcyjnych, statusów E3/DG-01/DK-01, manifestów ani entry point.

Następnie grupa 2 — kocykl algebry pętli, nietrywialność klasy, rozszerzenie centralne, centrum i przedłużenie derywacji stopnia. Zachować konwencję znaku CE w LIE-19/20. Integracja LIE-18–25 odrębnie.
