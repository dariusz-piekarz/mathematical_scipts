# Odbiór przyrostowy korekty terminologii ANI1–4

Zakres: 195 rozdziałów i cztery wprowadzenia, 101 zmienionych
plików kanonicznych wraz z odpowiadającymi szkicami. Raport
kontekstowy i wykaz zmian: [korekta nazwisk maskujących pojęcia](2027-01-01-ANI1-4-nazwiska-maskujace.md).
Zmiana wyłącznie redakcyjno-terminologiczna; porównano wzory,
etykiety, odsyłacze i środowiska. Zachowano wcześniejsze
odbiorowe raporty DG-01, E3, S3 i R3; nie deklaruje się
powtórzenia pełnego audytu matematycznego niezmienionych dowodów.
Dodatkowo ANI4 uwzględnia wcześniejszą korektę „obszar”/„dziedzina”.

## Weryfikacja

Źródło: 9d4236fd140961b207f506231abf3a4025edf3f2.
Manifesty: 0c724fa9d23fb3607036130e64a3165843dd8096.
Korekta składu nagłówka tabeli w ANI4-56: e039fbf9f740cb75e17d319964a47e9e9fb34dff.
Po aktualizacji manifestów trzy tomy przeszły dedykowane CI, a
ANI4 wymagał jedynie złamania dłuższego nagłówka tabeli.
Komplet 8/8 bramek ostatniego commitu SUCCESS, w tym Canonical
53198749131. ANI1–3 mają identyczne źródła w obu ostatnich kandydatach.
Globalne testy lokalne 8/8, integracyjne 12/12; dodatkowo
po złamaniu nagłówka sprawdzono 2/2 ANI4 i 2/2 ANI1.

| Tom | CI dedykowane | Artefakt | Strony | Odsyłacze wewnętrzne / URI | Zmian stron treści |
|---|---:|---:|---:|---:|---:|
| ANI1 | 53198174907 | 18423938792 | 371 | 1456 / 4 | 17 |
| ANI2 | 53198174882 | 18425365925 | 310 | 1101 / 0 | 48 |
| ANI3 | 53198174925 | 18425546762 | 354 | 1650 / 77 | 91 |
| ANI4 | 53198749129 | 18425502751 | 420 | 1440 / 145 | 189 |

Wszystkie zmienione strony (345) sprawdzono wizualnie; pozostałe
porównano przez ekstrakcję tekstu i raster obszaru treści.
Liczby stron i liczby rozdziałów pozostają takie same.
Brak linków poza zakresem stron. 47/44/51/57 zakładek poziomu
rozdziałowego (wraz z wprowadzeniem). Sumy SHA256 artefaktów:
06bcdbd6687f6c271f0ff4bf6ca8f1aae231ab54b392c000b886cdf68c925a83  nonarchimedean_analysis_i.pdf
3bf990a6f707f01ccaad744430bdd1395c9b6f3552d082a51064de71d2d76757  nonarchimedean_analysis_ii.pdf
e4c971d99ae9cfab7978b7bcd34a66bfae5bad02eddc365af401d0472541aee6  nonarchimedean_analysis_iii.pdf
d47c95bda071c2c3ea7343262679eaa0fbeb7ca8d5f20163dfc2cc11b858e5a0  nonarchimedean_analysis_iv.pdf

Cztery pliki dostarczone użytkownikowi. Wersje pobrane
z Biblioteki mają identyczny tekst, raster każdej strony,
liczbę zakładek i odsyłaczy co artefakty CI; różnica binarna
wynika z przetwarzania PDF przy zapisie w Bibliotece.
