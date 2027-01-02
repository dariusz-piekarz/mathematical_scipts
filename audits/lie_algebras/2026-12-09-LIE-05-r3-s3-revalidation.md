# LIE-05 — diagnostyka R3/S3, naprawy i jednokrotna rewalidacja (09.12.2026)

Źródło chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex. Poprzedni blob 7316c39e9fb5d1f93f24a03157fad02509676d0c, historyczny E3/DG-01 potwierdzony w obu rejestrach i inwentaryzacji: audits/lie_algebras/2026-12-08-LIE-05-09-technical-acceptance.md, CI 48105326553 PASS (3730 testów), PDF 98 stron, fizyczne 38–42, artefakt 16187804496. Reguła AGENTS §5.1. Pierwszą próbę zapisu przerwano bez zmian z powodu dwukrotnego wystąpienia wzorca; następnie 39 kontrolowanych zamian w baa91fd59fc0b99b3aa8f4e98cf76da8da0cb02f i 11 lokalnych doprecyzowań w e4d58289407c581c3962e53d4d58e91d59f94054. Aktualny blob b5b68e3ded6467214fa4012decc77bc2fb960f02.

Diagnostyka obejmowała cały rozdział. 11 grup z defektem S3 z poprzedniego odczytu rozpisano poniżej na 13 zmienionych jednostek (osobne wprowadzenia i twierdzenie o wymiarze). Dwa krótkie niezmienione akapity odnotowano osobno. Nie wykryto błędu wymagającego zmiany zasadniczej tezy. Jednokrotna rewalidacja dotyczy tylko zmienionych sformułowań i ich uzasadnień; bez nowych 2+1/1+1.

| Jednostka | R3 | S3 przed | S3 po | Uzasadnienie lokalnej rewalidacji |
|---|---|---|---|---|
| Wstęp rozdziału | PASS | defekt | PASS | Kanoniczne zanurzenie Q do K i osobny obraz w R; nie wymaga zanurzenia K do R. |
| Wstęp sekcji 1 | PASS | defekt | PASS | Macierzowa baza sl2(K), reprezentacja na V nad K, H,E,F jako endomorfizmy, I identyczność. Relacje bez zmiany. |
| aa:lem:sl2-commutation | PASS | defekt | PASS | V nad K, I=id_V, j dodatnie całkowite; indukcja na komutatorach działa również bez skończonego wymiaru. |
| aa:tw:sl2-simple-modules | PASS | defekt | PASS | Zakres 0≤j≤m, m całkowite, niezerowy v∈V, zakres iloczynu rzutów; różne wagi i pusty iloczyn dla m=0 zachowane. |
| Wielomiany jednorodne | PASS | defekt | PASS | V_m nad K, formalne zmienne i pochodne zachowujące stopień, m≥0, baza i zakres indeksów. Współczynniki bez zmiany; przeplatanie operatorów przenosi reprezentację. |
| aa:lem:sl2-casimir | PASS | defekt | PASS | C w End_K(V), osobno operator na L(m); komutatory i działanie na wyróżnionej bazie bez zmiany. |
| aa:tw:sl2-complete-reducibility | PASS | defekt | PASS | Skończenie wsparta rodzina krotności, V=0, U właściwy, typy d,x,r i lambda; argument z rozkładem uogólnionych przestrzeni i wzór różnicy krotności zachowane. |
| Wstęp sekcji 3 | PASS | defekt | PASS | h*, g_gamma i Phi określone, t_alpha przez formę Killinga, h_alpha,e_alpha,f_alpha z wcześniejszego twierdzenia; relacje trójki i normalizacja zgodne z LIE-04. |
| aa:tw:root-dim-reduced | PASS | defekt | PASS | Ustalenie alpha, typ ad i H,E,F, wymiar nad K, liczby całkowite w K; argument z rangą jeden i wykluczeniem wielokrotności zachowany. |
| aa:tw:lie-root-string | PASS | defekt | PASS | Jawny kontekst alpha,beta, W jako podmoduł w g, H,E,F jako ograniczenia ad; różne wagi i parzystość wymuszają jeden składnik. |
| aa:cor:lie-root-reflection | PASS | defekt | PASS | Jawne K,g,h,Phi bez warunku nieproporcjonalności; s_alpha:h*→h*, beta dowolna przed ograniczeniem do korzeni. Kwadrat to identyczność, przypadki proporcjonalne zachowane. |
| aa:tw:lie-root-realization | PASS | defekt | PASS | V dodatniego wymiaru, iloczyn skalarny i odwzorowanie, r>0, B nad K i następnie R, typy wektorów. Całkowity wyznacznik i wymierne współrzędne uzasadniają przeniesienie rachunku; aksjomaty bez zmiany. |
| Ciąg korzeniowy w sl3 | PASS | defekt | PASS | g,h, jednostki macierzowe, jawna trójka oraz przestrzeń W; te same komutatory i wagi; rysunek bez zmian. |
| Powiązanie tematyczne LA-12 | PASS | PASS | PASS | Odsyłacz niezmieniony. |
| Zakończenie rozdziału | PASS | PASS | PASS | Rozróżnienie klasyfikacji układów korzeni i algebr Liego zachowane. |

Zależności: 3/7 identyczne (LA-12 171edf2ced4448e5c4c00f9c111edaaa930e51bc, LA-19 f69eea630279c7d78d4b85dea9e5fe9293f66d22, LA-20 5c175e72b264b00124b370fb703c6626f6e80abf). LIE-01 00d7ba943406312085218c36b25ec1664bbd7e42: definicja zredukowanego krystalograficznego układu korzeni wymaga dodatniego wymiaru, zgodnego z niezerową g. LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c: definicja reprezentacji i podmodułu zachowana, typy operatorów zgodne. LIE-03 62c47b460862349d6fae32fa07697839883cb791: forma Killinga jako ślad reprezentacji dołączonej; zgodna z wyrażeniem B. LIE-04 60631c157127233a44827c472ed5f17fa94b1344: definicja korzenia, lemat wagowy, maksymalna toralna, parowanie i trójka korzeniowa oraz model sl3 z jawnymi jednostkami macierzowymi zachowują wykorzystywane założenia i normalizacje. Nie przypisujemy historycznym dependency_blobs nowych wersji; pełny resolver pozostaje otwarty.

Kontrola przyrostowa: 9/9 etykiet w identycznej kolejności, 19/19 różnych celów ref/atlasref zachowanych; środowiska zbilansowane. Manifest: 23768 bajtów, SHA-256 760c4fc0c183706ae9a8d2f4c30519913a57a5aafc5c955f936e60c4a197f6b6, commit cf8b618771a536cf429b360efab9faa76b4249d4. Stary hash i rozmiar potwierdzone przed zmianą. Zachować historyczne E3/DG-01, bez przypisywania historycznego CI/PDF do nowego bloba. DK-01 merytorycznie 15/15, w tym 13 jednostek zmienionych. P2, bieżące CI/PDF i resolver otwarte. Rejestry i plan do uzgodnienia.
