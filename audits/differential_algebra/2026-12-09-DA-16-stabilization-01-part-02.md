# DA-16 — pierwsza stabilizacja, partia 02

2026-12-09. Podstawa 1240eeeb506937e053592f99632be874b424e928; wejściowy blob 93bee39ee31b76a7fa9ada42eec54260be26e339. Sprawdzono zgodność AGENTS, standardów, planu, inwentaryzacji i rejestrów z poprzednim odczytem; 4/4 dotychczasowe zależności zgodne. Dodatkowo odczytano kanoniczne stwierdzenie da:st:differential-localization z DA-02, blob 7b5a9bef7ad0ae3dda5a2fecd7638ca2c7b6b539, i włączono tę zależność do zakresu DA-16. Nie powtarzano 5 odebranych czysto grup z partii 01 ani wcześniejszych audytów DA-01–15.

| Jednostka | R3 | S3 | Wynik odczytu |
|---|---|---|---|
| Tekst po definicji domknięcia | PASS | PASS | Czysty: iloczyn skończony w pierścieniu różniczkowym, kwantyfikacja punktu w rozszerzeniu, v=0. |
| da:def:ppv-extension | PASS | PASS | Czysty: generowanie różniczkowe, brak nowych D_0-stałych, automorfizm i jego odwrotność ustalają K i komutują z derywacjami. |
| Tekst sekcji 3, topologia i grupa | PASS | PASS | Czysty: przeniesienie przez bijekcję, sprzężenie i jego odwrotność są wielomianowe nad C_0, podstawienie różniczkowe uwzględnia pochodne współczynników; domknięcie niezależne od macierzy fundamentalnej. |
| da:thm:ppv-fundamental i uwaga źródłowa | PASS | PASS | Czysty: E^G=K z odpowiedniości dla F=K, pozostałe tezy i hipotezy zgodne z odczytem źródłowym z partii 01. |
| da:lem:ppv-algebraic-constants i dowód | PASS | PASS | Czysty: przedłużenie każdej derywacji na algebraiczne L, komutator jest derywacją zerową na C_0, jednoznaczność; domknięcie różniczkowe daje pierwiastek, rozdzielczość i h'(beta)≠0 dają stałość pierwiastka nad C. |
| da:thm:ppv-pv-comparison i dowód | PASS | PASS | Czysty: L stabilne przez D_0, brak nowych stałych, kryterium PV jawnie zewnętrzne, restrykcja r dobrze określona i różnowartościowa, domknięcie obrazu podgrupą (odrębna ciągłość mnożeń wystarcza), podgrupa przeciwobrazu zamknięta i L^{r(G)}=K, zastosowanie odpowiedniości PV i niezależność L od U. |
| Uwaga po porównaniu PV/PPV | PASS | PASS | Czysty: równania algebraiczne zachowane przez domknięcie; brak wniosku o surjekcji lub stabilności parametrycznej. |
| da:def:ppv-complete-integrability | PASS | PASS | Czysty: A_0=A, wszystkie uporządkowane pary 0..m, zgodność znaku. |
| da:st:ppv-compatibility i dowód | PASS | PASS | Czysty: dwa rozwinięcia D_iD_jV, komutowanie w F, mnożenie z prawej przez V^{-1}; równości w K. |
| da:thm:ppv-constant-groups i dowód | defekt szczegółowości → naprawiony | PASS | Rachunek D_0 B_i, sprzężenie operatorów, znak i komutatory na Q, rozwiązanie przez domknięcie C_0, V=UP, ciało stałych, odwrotna implikacja przez E^G=K i zejście współczynników do C poprawne. Skrótową weryfikację dobrej określoności przedłużenia derywacji na Q zastąpiono zastosowaniem odebranego stwierdzenia DA-02 z jawnym sprawdzeniem hipotez. Jednostka wymaga pierwszego czystego odczytu. |
| Uwaga źródłowa po charakterystyce | PASS | PASS | Czysty: odwołanie do stwierdzenia 3.9(1) według zweryfikowanego raportu szkicu; sprzężenie nie utożsamia dowolnej reprezentacji z grupą stałych. |
| da:cor:ppv-parameter-constant-coefficients i dowód | PASS | PASS | Czysty: zerowe A_i dla i≥1, wszystkie pary, hipotezy charakterystyki w kontekście rozdziału. |

Z bieżącej partii 11/12 grup czystych, wraz z 5/9 z partii 01: 16/17 pierwszego czystego odczytu. Nie zalicza się zmienionej jednostki do stabilizacji przed odrębnym odczytem. Zmieniono tylko lokalny fragment dowodu charakterystyki grup stałych. Wszystkie 13 etykiet zachowane; 32 wystąpień odsyłaczy, 17 unikatowych celów, odnalezione w szkicu lub 5 zależnościach; środowiska zbilansowane. Bez nowych przykładów, pełnego grep archiwów, formalnych awansów, aktywacji i zmian rejestrów aktywnej książki, CLI/CI/PDF. Następnie pierwszy czysty odczyt zmienionej jednostki, druga stabilizacja pozostałych grup sekcji 1–3.
