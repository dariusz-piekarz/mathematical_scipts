# DG-01 — odczyt naprawczy, partia 5 (28.12.2026)

Zakres: pozostała część sekcji 9 (twierdzenie o rzędzie stałym i jego następstwa) oraz cała sekcja 10 (podrozmaitości) kandydata DG-01.
Odczyt: `b9ad15fdd9f94285fbffd2b160fe83e439128099`; baza zapisu: `b3242c540ab5b210a37b96a3ca2d70cea5e0883c`.
Blob przed: `e20e1cb70c4e0eb3e1022276fc1020ceea4ed538`; po: `678badbe19388833de4aaee47f05a91931795a27`.
18 jednostek w środowiskach (sekcja 9: 5, sekcja 10: 13), 11 wyodrębnionych dowodów, 4 istniejące przykłady w środowiskach. 64 grup napraw, bez nowych przykładów.

| Zakres | Wiersze przed | Wiersze po |
| --- | --- | --- |
| 9. Twierdzenie o rzędzie stałym, immersja i submersja | 4335–4713 | 4335–4784 |
| 10. Podrozmaitości | 4714–5065 | 4785–5269 |

## Grupy napraw

1. hipoteza półciągłości
2. dowód lokalny półciągłości
3. jawne hipotezy maksymalnego rzędu
4. typ różniczki
5. przypadek submersji
6. hipoteza bez brzegu i zakres rzędu
7. ograniczenie otoczenia twierdzenia
8. typy i zachowanie rzędu
9. wypukła dziedzina dla rzędu zero
10. maksymalny rząd i bloki puste
11. definicja bloków jakobianu
12. hipotezy twierdzenia o funkcji odwrotnej
13. dziedzina G
14. blok pochodnych
15. produkt wypukłych dziedzin
16. dziedzina całkowania
17. gładkość funkcji zredukowanych
18. dziedzina i przeciwdziedzina ścinania
19. obie odwrotności ścinania
20. dziedzina postaci normalnej
21. jawny argument postaci normalnej
22. wybór dziedzin nowych map
23. hipotezy i lokalny zapis immersji
24. hipotezy i lokalny zapis submersji
25. jednoznaczna dziedzina lokalnego dyfeomorfizmu
26. spójna dziedzina G
27. spójność wyboru produktu
28. zakres podrozmaitości bez brzegu
29. definicja wymiaru podrozmaitości
30. definicja rzutu i ciągłość mapy
31. bijektywność i ciągłość mapy na podrozmaitości
32. zgodność map i atlas maksymalny
33. terminologia identyczności
34. gładkość krzywych w okręgu
35. reguła inkluzji
36. hipoteza twierdzenia o obrazie
37. dopasowanie dziedzin obrazu
38. gładkość obrazu i odwrotności
39. definicja wartości regularnej
40. pusty przeciwobraz
41. hipotezy twierdzenia o przeciwobrazie
42. kanoniczne utożsamienie przestrzeni stycznej
43. dziedzina lokalnego rzutu
44. różniczka mapy stałej
45. hipotezy twierdzenia o poziomicy
46. punkty i utożsamienie w poziomicy
47. wymiar przestrzeni stycznej i normalnej
48. definicja gradientu i przestrzeni normalnej
49. surjektywność różniczki układu
50. dowód bazy normalnej
51. rachunek regularności sfery
52. zgodność struktur sfery
53. dziedzina i gładkość odwzorowania macierzowego
54. spójna notacja macierzy
55. rozwinięcie różniczki i oznaczenie I
56. wymiar macierzy antysymetrycznych
57. gładkość działań grupowych i zakres algebry Liego
58. dziedzina i niepustość poziomicy torusa
59. identyfikacja torusa poziomicowego z torusem ilorazowym
60. definicje gradientu i dopełnienia przed wzorem
61. element neutralny i odwrotność O(n)
62. ujednolicenie transpozycji w przykładzie O(n)
63. oznaczenie klasy torusa
64. oznaczenie w lokalnym zapisie torusa

## Kontrola delty i stan całego odczytu naprawczego

- Sekcje 1–8, wstęp, pierwsza część sekcji 9 oraz bibliografia niezmienione znak w znak. 59/59 historycznych etykiet w tej samej kolejności, 37/37 środowisk proof, 15/15 przykładów, 13/13 bloków TikZ identyczne; cała sekwencja begin/end zachowana, brak błędów stosu.
- Jedyny nowy unikalny odsyłacz lokalny: tw:rozniczka-odwzorowania-wspolrzedne, cel sprawdzony w sekcji 9. Powtórzono istniejący w sekcji 3 kwalifikowany cel AM2-21::ma2:thm:inverse-function; brak nowych różnych kwalifikowanych celów. Globalny resolver nadal otwarty.
- 185 pomocniczych porównań/warunków numerycznych: postać normalna rzędu stałego i pochodne przykładowego modelu (test wewnętrzny, nie nowy przykład skryptu), surjektywność różniczki dla macierzy ortogonalnych, różniczka normy kwadratowej, poziomica torusa, wzory odwrotne oraz równania jądra różniczki na prędkościach parametryzacji. Maksymalna różnica 9.024e-10, tolerancja 1e-5. Nie zastępują dowodów.
- Uzupełniono hipotezę rozmaitości bez brzegu dla klasycznego twierdzenia o rzędzie stałym, postaci lokalnych i twierdzeń o podrozmaitościach. Rozdzielono przestrzeń styczną od jej kanonicznie utożsamianego obrazu różniczki inkluzji. Zachowano uzgodnioną terminologię.
- Pięć raportów naprawczych rozlicza 10/10 sekcji: 41+45+55+38+64=243 grupy napraw. Zakres statycznie pokryty; nie oznacza formalnego odbioru E3/DG-01. Zależności i rozdzielenie DG-01/DG-17, lokalnych/globalnych tematów TD, oraz dwa zewnętrzne historyczne odsyłacze wymagają rozliczenia przed aktywacją. DG-02/DG-03 pozostają następne.
- Źródło nieaktywne. Nie uruchomiono CI/PDF, kompilacji, synchronizacji stylu listings ani resolvera (konektor GitHub bez checkoutu). Formalne E3/DG-01, S3/R3 z DK-01 i odbiór techniczny pozostają otwarte. Bez zmian w DG4/TD4.

## Następny krok

Jeden wspólny merytoryczny odczyt E3/DG-01 aktualnego bloba DG-01 według AGENTS.md; rozliczyć oddzielnie wszystkie przykłady i bloki rachunków oraz pokrycie teorii i dowodów. Następnie jeden S3/R3 z DK-01 i odbiór techniczny po uzgodnieniu aktywacji. Nie ponawiać audytu naprawczego bez rzeczywistych zmian lub defektów.
