# DG4-13 — przygotowanie, część 2 i domknięcie szkicu

Data: 20.12.2026. Przydział wyłączny: kontynuacja DG/TD, DG4-13.

- Baza odczytu: `3ed07b6cd789108b83791b9765982a459840a971`.
- Baza integracji: `f17497220085b69830c16c96dcdec20638717f0b` (25 plików w delcie: spoza DG/TD; dwa rejestry zmienione, sprawdzono zgodność wszystkich wpisów DG4-13/15 i wskazanych zależności).
- Blob części 1: `ebe5fe2b5e17ae97d951f0b4f2f689ffd9e77b2d`; zachowano poprzednią treść bajtowo jako prefiks.
- Blob całego szkicu: `bcce6461ded9f6df0408423871d505e411193fa5`.

## Zrealizowany zakres

1. Klasy podstawowe wymiaru zero, oczekiwany wymiar, rozróżnienie struktury Spin^c i wyznacznika przy torsji. Pełny niezmiennik i definicja typu prostego, odsyłacze do GW-28–30; nie odtwarzano konstrukcji analitycznych.
2. Komory b₂⁺=1, znak funkcji ściany zgodny z GW-29 i GW-32, warunki twierdzenia o zmianie komory, mała perturbacja przy dodatnim kwadracie. Kanoniczna struktura Taubesa ma wyznacznik −K; komora symplektyczna nie musi pokrywać się z komorą małej perturbacji.
3. Nierówność adjunkcji dla kwadratu nieujemnego (nietorsyjna klasa, b₂⁺>1, odrębnie sfery i powierzchnie dodatniego rodzaju). Ujemny kwadrat: dodatni rodzaj, typ prosty, b₂⁺>1; brak automatycznego przenoszenia do b₂⁺=1. Konsekwencja Taubesa dla klasy kanonicznej.
4. Minimalny rodzaj spójnego przedstawiciela, rozróżnienie od sumy χ₋ składowych, dolne ograniczenie dla dodatniego prawego członu. Pełne symplektyczne twierdzenie Thoma zewnętrzne, wskazany zakres prostszego argumentu. Zastosowania do istniejących modeli kwartykowej K3 i E(n), bez powtarzania ich rachunków i bez nowych opcjonalnych przykładów. Szczególne przypadki E(2), E(1). Przy zerowej prawej stronie nie wykluczono sfery samą zastosowaną wersją nierówności.

## Źródła zewnętrzne (sprawdzone sformułowania)

- D. Auroux, [Invariants de Seiberg–Witten en géométrie symplectique](https://www.cmls.polytechnique.fr/cmat/auroux/math/cours-sw.pdf), twierdzenie 3.2, wniosek 3.7(1). Rozróżnienie g=0/g≥1 i typu prostego.
- T. Perutz, [Smooth 4-manifolds and the Seiberg–Witten equations](https://web.ma.utexas.edu/users/perutz/GaugeTheory/FullCourse.pdf), twierdzenia 28.3–28.4, §28.1. χ₋ i nieujemne kwadraty składowych.
- P. Ozsváth, Z. Szabó, [The symplectic Thom conjecture](https://arxiv.org/abs/math/9811087v2), Ann. Math. 151 (2000), 93–124, Thm. 1.1, Cor. 1.7, Rem. 1.10, Thm. 3.1, s. 94–95 (pełny niezmiennik), koniec §3 (typ prosty). Głębokie twierdzenia oznaczono jako zewnętrzne, bez fikcyjnego dowodu.

## Kontrola przygotowania (nie audyt)

| Miara | Przed | Po |
|---|---:|---:|
| Wiersze | 343 | 773 |
| Jednostki | 6 | 17 |
| Dowody | 4 | 8 |
| Sekcje | 2 | 6 |
| Etykiety unikatowe | 7 | 18 |
| Lokalne wystąpienia odsyłaczy | 4 | 14 |
| Kwalifikowane wystąpienia odsyłaczy | 6 | 19 |

Sprawdzono zrównoważenie środowisk LaTeX, unikatowość etykiet, wszystkie 14/14 lokalnych i 19/19 kwalifikowanych wystąpień odsyłaczy na poziomie źródeł (w tym nieaktywne TD4-17 — aktywacja i resolver produkcyjny pozostają osobną bramką). 10/10 przypiętych źródeł bez zmian. Nie wykonano kompilacji, testu produkcyjnego resolvera, formalnych audytów ani zmian globalnych rejestrów. Rejestry historyczne zależności nie podlegają ponownej walidacji matematycznej.

**Następnie:** jeden audyt naprawczy całego DG4-13, potem jeden E3/DG-01, jeden S3/R3 i izolowany odbiór techniczny. DG4-15 po DG4-13.
